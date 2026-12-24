"""Headless Chrome actual browser regression via DevTools; no package installation."""
import argparse, base64, json, os, socket, subprocess, sys, time
from pathlib import Path
import requests, websocket
ROOT=Path(__file__).resolve().parents[2]
CHROME=Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
class CDP:
    def __init__(self,url):
        self.ws=websocket.create_connection(url,timeout=10,suppress_origin=True)
        self.id=0; self.events=[]
    def call(self,method,**params):
        self.id+=1; ident=self.id
        self.ws.send(json.dumps({"id":ident,"method":method,"params":params}))
        while True:
            message=json.loads(self.ws.recv())
            if message.get("id")==ident:
                if "error" in message: raise RuntimeError(f"{method}: {message['error']}")
                return message.get("result",{})
            if "method" in message: self.events.append(message)
    def ev(self,expression):
        data=self.call("Runtime.evaluate",expression=expression,returnByValue=True,awaitPromise=True)
        if "exceptionDetails" in data: raise AssertionError(data["exceptionDetails"])
        return data["result"].get("value")
    def wait(self,expression,sec=12):
        until=time.monotonic()+sec
        while time.monotonic()<until:
            try:
                value=self.ev(expression)
                if value:return value
            except (AssertionError,RuntimeError):pass
            time.sleep(.08)
        raise AssertionError("timeout: "+expression)
    def visible(self,id):
        return self.ev(f'!document.getElementById("{id}").hidden && document.getElementById("{id}").getClientRects().length>0')
    def navigate(self,url):
        self.call("Page.navigate",url=url)
        self.wait(f'location.href === {json.dumps(url)} && document.readyState === "complete" && !!document.querySelector("#enter-city")')
        self.wait('document.querySelector("#start-year").options.length === 10')
    def coords(self,selector):
        return self.ev(f'(()=>{{const el=document.querySelector({json.dumps(selector)});el.scrollIntoView({{block:"center"}});const r=el.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2];}})()')
    def click(self,selector,touch=False):
        x,y=self.coords(selector)
        if touch:
            self.call("Input.dispatchTouchEvent",type="touchStart",touchPoints=[{"x":x,"y":y}])
            self.call("Input.dispatchTouchEvent",type="touchEnd",touchPoints=[])
        else:
            self.call("Input.dispatchMouseEvent",type="mousePressed",x=x,y=y,button="left",clickCount=1)
            self.call("Input.dispatchMouseEvent",type="mouseReleased",x=x,y=y,button="left",clickCount=1)
    def key(self,key,code=None):
        code=code or key
        vk={"Enter":13,"Escape":27,"Tab":9,"Home":36,"End":35,"ArrowDown":40,"ArrowUp":38," ":32}.get(key,0)
        self.call("Input.dispatchKeyEvent",type="keyDown",key=key,code=code,windowsVirtualKeyCode=vk,nativeVirtualKeyCode=vk)
        self.call("Input.dispatchKeyEvent",type="keyUp",key=key,code=code,windowsVirtualKeyCode=vk,nativeVirtualKeyCode=vk)
    def select(self,id,value):
        self.ev(f'document.getElementById("{id}").focus()')
        self.key("Home")
        for _ in range(value-2017):self.key("ArrowDown")
        self.wait(f'document.getElementById("{id}").value === "{value}"')
    def screen(self,path):
        # Screenshot actual browser viewport, including focus/interaction state.
        time.sleep(.2)
        data=self.call("Page.captureScreenshot",format="png",fromSurface=True)["data"]
        path.write_bytes(base64.b64decode(data))
    def viewport(self,w,h,mobile=False):
        self.call("Emulation.setDeviceMetricsOverride",width=w,height=h,deviceScaleFactor=1,mobile=mobile)
        self.call("Emulation.setTouchEmulationEnabled",enabled=mobile,**({"maxTouchPoints":1} if mobile else {}))
    def normal_events(self):
        self.ev("true")
        return {
            "console_errors":[e["params"] for e in self.events if e["method"]=="Runtime.exceptionThrown" or (e["method"]=="Runtime.consoleAPICalled" and e["params"]["type"]=="error") or (e["method"]=="Log.entryAdded" and e["params"]["entry"]["level"]=="error")],
            "http_errors":[{"url":e["params"]["response"]["url"],"status":e["params"]["response"]["status"]} for e in self.events if e["method"]=="Network.responseReceived" and e["params"]["response"]["status"]>=400],
            "failed_requests":[e["params"] for e in self.events if e["method"]=="Network.loadingFailed"],
            "requests":[e["params"]["request"]["url"] for e in self.events if e["method"]=="Network.requestWillBeSent"]
        }
def free(port):
    with socket.socket() as s:
        s.setsockopt(socket.SOL_SOCKET,socket.SO_EXCLUSIVEADDRUSE,1)
        try:s.bind(("127.0.0.1",port));return True
        except OSError:return False
def wait_http(url,timeout=15):
    until=time.monotonic()+timeout
    while time.monotonic()<until:
        try:
            if requests.get(url,timeout=.35).ok:return
        except requests.RequestException:pass
        time.sleep(.15)
    raise RuntimeError("HTTP server unavailable")
def main():
    a=argparse.ArgumentParser();a.add_argument("run",type=Path);args=a.parse_args()
    run=args.run.resolve();site=run/"site";evidence=run/"evidence"
    base=(ROOT.parent/"reference_packages"/"validation"/"DEV07_08_20261221"/"fe-preview").resolve()
    assert run.parent==base and site.is_dir() and evidence.is_dir() and CHROME.is_file()
    port=next((p for p in (8080,8081) if free(p)),None)
    if port is None:raise RuntimeError("8080 and 8081 occupied; no process stopped")
    url=f"http://127.0.0.1:{port}/"
    report={"url":url,"run_id":run.name,"browser":"Microsoft Edge actual headless","results":[],"server_stopped":False}
    logfile=(evidence/"server.log").open("xb")
    server=None;chrome=None;cdp=None
    def test(name,fn):
        try:fn();report["results"].append({"test":name,"status":"PASS"}); print("PASS",name,flush=True)
        except Exception as ex:report["results"].append({"test":name,"status":"FAIL","detail":str(ex)});print("FAIL",name,str(ex),flush=True);raise
    def check(value,message):
        if not value:raise AssertionError(message)
    try:
        server=subprocess.Popen([sys.executable,"-B","-m","http.server",str(port),"--bind","127.0.0.1","--directory",str(site)],cwd=str(run),stdout=logfile,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW)
        report["server_pid"]=server.pid;wait_http(url)
        profile=run/"chrome-profile"
        chrome=subprocess.Popen([str(CHROME),"--headless=new","--disable-gpu","--no-first-run","--no-default-browser-check","--disable-background-networking","--remote-debugging-port=0",f"--user-data-dir={profile}","about:blank"],cwd=str(run),stdout=logfile,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW)
        report["chrome_pid"]=chrome.pid
        ready=profile/"DevToolsActivePort"
        until=time.monotonic()+15
        while not ready.exists() and time.monotonic()<until:
            if chrome.poll() is not None:raise RuntimeError(f"Chrome exited {chrome.returncode}")
            time.sleep(.15)
        if not ready.exists():raise RuntimeError("Chrome DevTools port unavailable")
        devport=int(ready.read_text().splitlines()[0])
        tabs=requests.get(f"http://127.0.0.1:{devport}/json/list",timeout=4).json()
        target=next(t for t in tabs if t["type"]=="page")
        cdp=CDP(target["webSocketDebuggerUrl"])
        for method in ("Page.enable","Runtime.enable","Network.enable","Log.enable"):cdp.call(method)
        report["browser_version"]=cdp.call("Browser.getVersion")
        cdp.call("Network.setCacheDisabled",cacheDisabled=True)
        cdp.call("Network.setBlockedURLs",urls=["https://*","http://localhost/*"])
        cdp.viewport(1366,768)
        def desktop_intro():
            cdp.navigate(url); check(cdp.visible("intro"),"intro hidden")
            check(cdp.ev('document.querySelector(".synthetic").textContent.includes("합성")'),"missing synthetic label")
            cdp.screen(evidence/"01-desktop-intro.png")
            cdp.click("#enter-city");check(cdp.visible("city"),"city absent")
            check(cdp.ev('document.activeElement.id === "world-sign"'),"city focus mismatch")
            check(cdp.ev('document.querySelector(".city-stage img").complete && document.querySelector(".city-stage img").naturalWidth>0'),"city asset absent")
            cdp.screen(evidence/"02-desktop-city.png")
        test("Desktop intro and city entrance",desktop_intro)
        def chart_load():
            # Controlled latency proves Loading before validated render.
            cdp.call("Network.emulateNetworkConditions",offline=False,latency=850,downloadThroughput=1000000,uploadThroughput=1000000)
            cdp.click("#world-sign")
            check(cdp.ev('document.querySelector("#data-status").textContent.includes("로딩") && document.querySelector("#chart-panel").hidden'),"loading state not observed")
            cdp.screen(evidence/"03-loading.png")
            cdp.wait('!document.querySelector("#chart-panel").hidden && document.querySelectorAll("#chart .point").length===10')
            cdp.call("Network.emulateNetworkConditions",offline=False,latency=0,downloadThroughput=-1,uploadThroughput=-1)
            check(cdp.ev('document.querySelector("#verification").textContent.includes("SHA-256 확인")'),"SHA badge missing")
            check(cdp.ev('document.querySelector("#chart-table").rows.length===10 && document.querySelector("#chart .point[data-year=\'2019\']").getAttribute("aria-label").includes("0건")'),"data zero lost")
            check(cdp.ev('document.querySelector("#chart .point[data-year=\'2026\']").classList.contains("partial") && document.querySelector(".partial-line")!==null'),"partial year not shown")
            cdp.screen(evidence/"04-desktop-chart.png")
        test("Loading, verified SHA, 10 rows, zero, partial year",chart_load)
        def filters():
            cdp.select("start-year",2019);cdp.select("end-year",2019)
            cdp.wait('document.querySelectorAll("#chart .point").length===1 && document.querySelector("#chart .point").dataset.year==="2019"')
            check(cdp.ev('document.querySelector("#chart-table").rows[0].cells[1].textContent==="0"'),"zero not retained")
            # Actual pointer interaction with chart point.
            x,y=cdp.coords('#chart .point[data-year="2019"]')
            cdp.call("Input.dispatchMouseEvent",type="mouseMoved",x=x,y=y)
            cdp.wait('!document.querySelector("#tooltip").hidden && document.querySelector("#tooltip").textContent.includes("0건")')
            cdp.screen(evidence/"05-tooltip-zero.png")
            cdp.select("start-year",2026)
            cdp.wait('!document.querySelector("#empty-state").hidden && document.querySelector("#chart-area").hidden')
            cdp.screen(evidence/"06-empty-filter.png")
            cdp.click("#reset-filter");cdp.wait('document.querySelectorAll("#chart .point").length===10 && document.querySelector("#empty-state").hidden')
        test("Year filter, 0 count, tooltip, empty, reset",filters)
        def keyboard_return():
            cdp.ev('document.querySelector("#chart .point").focus()');cdp.key("Enter")
            check(cdp.ev('!document.querySelector("#tooltip").hidden'),"keyboard tooltip unavailable")
            cdp.select("start-year",2020)
            cdp.key("Escape")
            check(cdp.visible("city") and cdp.ev('document.activeElement.id==="world-sign"'),"Escape/focus return failed")
            cdp.key("Enter");cdp.wait('!document.querySelector("#chart-panel").hidden')
            check(cdp.ev('document.querySelector("#start-year").value==="2020" && document.querySelectorAll("#chart .point").length===7'),"filter retention failed")
            cdp.click("#back-city-bottom");check(cdp.visible("city"),"return button failed")
            cdp.click("#exit-city");check(cdp.visible("intro"),"exit to intro failed")
            cdp.click("#skip-intro");check(cdp.visible("city"),"skip failed")
        test("Keyboard, Escape, focus restoration, filter retention, skip",keyboard_return)
        def mobile():
            cdp.viewport(390,844,True)
            cdp.call("Emulation.setEmulatedMedia",features=[{"name":"prefers-reduced-motion","value":"reduce"}])
            cdp.navigate(url)
            check(cdp.ev('matchMedia("(prefers-reduced-motion: reduce)").matches && document.documentElement.classList.contains("motion-reduced")'),"reduced motion not active")
            cdp.click("#skip-intro",True)
            check(cdp.visible("city") and cdp.ev('document.querySelector("#quick-data").getBoundingClientRect().height>=44'),"mobile nav missing or short")
            check(cdp.ev("document.documentElement.scrollWidth<=window.innerWidth"),"mobile city overflow")
            cdp.ev("window.scrollTo(0,0)");cdp.screen(evidence/"07-mobile-city.png")
            cdp.click("#quick-data",True);cdp.wait('!document.querySelector("#chart-panel").hidden && document.querySelectorAll("#chart .point").length===10')
            check(cdp.ev("window.innerWidth===390 && document.documentElement.scrollWidth<=window.innerWidth"),"mobile chart overflow/viewport")
            cdp.ev("window.scrollTo(0,0)");cdp.screen(evidence/"08-mobile-chart.png")
            cdp.click("#back-city-bottom",True);check(cdp.visible("city") and cdp.ev('document.activeElement.id==="quick-data"'),"mobile return/focus")
        test("Mobile 390x844 touch, overflow, reduced motion, return",mobile)
        def logcheck():
            normal=cdp.normal_events();report["normal_browser_log"]=normal
            check(not normal["console_errors"],"console errors: "+str(normal["console_errors"]))
            check(not normal["http_errors"],"HTTP errors: "+str(normal["http_errors"]))
            check(not normal["failed_requests"],"failed requests: "+str(normal["failed_requests"]))
            check(all(x.startswith(url) or x.startswith("about:") for x in normal["requests"]),"external requests")
        test("Normal browser Console/Network",logcheck)
        cdp.viewport(1366,768)
        cdp.call("Emulation.setEmulatedMedia",features=[])
        for name,expected in [("hash","SHA-256 불일치"),("missing","HTTP 404"),("path","경로 오류"),("scope","승인 범위"),("schema","타입 또는 범위"),("malformed","파싱 오류")]:
            def bad(name=name,expected=expected):
                before=len(cdp.events)
                cdp.navigate(url+"test-scenarios/"+name+"/")
                cdp.click("#skip-intro");cdp.click("#world-sign")
                cdp.wait('!document.querySelector("#error-state").hidden')
                check(cdp.ev('document.querySelector("#chart-panel").hidden && document.querySelector("#chart").children.length===0 && document.querySelector("#chart-table").rows.length===0'),"unverified output rendered")
                check(expected in cdp.ev('document.querySelector("#error-detail").textContent'),"wrong error")
                check(cdp.ev('document.querySelector("#data-status").textContent.includes("이전 값 자동 사용 안 함")'),"fallback policy missing")
                cdp.screen(evidence/f"09-error-{name}.png")
                report.setdefault("negative_logs",{})[name]=[e for e in cdp.events[before:] if e["method"] in ("Network.loadingFailed","Runtime.exceptionThrown","Log.entryAdded")]
            test("Negative "+name+" blocks rendering",bad)
    except Exception as ex:
        report["fatal"]=str(ex)
        if cdp:
            try:cdp.screen(evidence/"failure.png")
            except Exception:pass
    finally:
        if cdp:
            try:cdp.call("Browser.close")
            except Exception:pass
            try:cdp.ws.close()
            except Exception:pass
        if chrome:
            try:chrome.wait(timeout=8)
            except subprocess.TimeoutExpired:chrome.terminate();chrome.wait(timeout=8)
        if server:
            server.terminate();server.wait(timeout=8)
        logfile.close()
        report["server_stopped"]=bool(server and server.poll() is not None and free(port))
        report["chrome_stopped"]=bool(chrome and chrome.poll() is not None)
        report["passed"]=sum(t["status"]=="PASS" for t in report["results"])
        report["failed"]=sum(t["status"]=="FAIL" for t in report["results"])
        (evidence/"browser-results.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
        print(json.dumps({k:v for k,v in report.items() if k not in ("normal_browser_log","negative_logs","browser_version")},ensure_ascii=False),flush=True)
    return 0 if not report.get("fatal") and report["server_stopped"] and report["failed"]==0 else 1
if __name__=="__main__":sys.exit(main())