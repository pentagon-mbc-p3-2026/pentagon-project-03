"""Loopback HTTP smoke test of the isolated synthetic preview, not browser QA."""
import argparse, hashlib, http.client, http.server, json, socket, threading, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
class Server(http.server.ThreadingHTTPServer):
    allow_reuse_address=False
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("run", type=Path)
    ap.add_argument("--hold",type=int,default=0,help="Keep local server alive temporarily for interactive QA")
    a=ap.parse_args()
    base=(ROOT.parent/"reference_packages/validation/DEV07_08_20261221/fe-preview").resolve()
    run=a.run.resolve()
    assert run.parent==base and (run/"site").is_dir()
    site=run/"site"
    report={"type":"Actual loopback HTTP smoke test; NOT browser QA","results":[]}
    server=None
    for port in (8080,8081):
        try:
            server=Server(("127.0.0.1",port),lambda *args,**kwargs:QuietHandler(*args,directory=str(site),**kwargs))
            break
        except OSError: continue
    if server is None:raise RuntimeError("Both allowed ports occupied")
    report["url"]=f"http://127.0.0.1:{port}/"
    thread=threading.Thread(target=server.serve_forever,daemon=True)
    thread.start()
    def get(path):
        conn=http.client.HTTPConnection("127.0.0.1",port,timeout=5)
        try:
            conn.request("GET",path)
            r=conn.getresponse()
            return r.status,r.getheader("Content-Type"),r.read()
        finally:conn.close()
    def check(path,status,mime=None):
        actual,content_type,body=get(path)
        assert actual==status,(path,actual,status)
        if mime:assert mime in content_type,(path,content_type,mime)
        report["results"].append({"path":path,"status":actual,"content_type":content_type,"bytes":len(body)})
        return body
    try:
        check("/",200,"text/html")
        check("/js/main.js",200,"javascript")
        check("/js/data-loader.js",200,"javascript")
        check("/js/chart-model.js",200,"javascript")
        check("/styles/main.css",200,"text/css")
        check("/assets/city-hub-v06.png",200,"image/png")
        check("/assets/pentagon.ico",200,"image")
        m=json.loads(check("/data/manifest.json",200,"application/json"))
        data=check("/data/"+m["chart_data_path"],200,"application/json")
        assert hashlib.sha256(data).hexdigest()==m["chart_data_sha256"]
        bad=json.loads(check("/test-scenarios/missing/data/manifest.json",200,"application/json"))
        check("/test-scenarios/missing/data/"+bad["chart_data_path"],404)
        check("/evidence/browser-results.json",404)
        check("/frontend/fixtures/release_candidates.synthetic.json",404)
        report["exact_hash_verified"]=True
        print(json.dumps({"ready":report["url"],"passed":len(report["results"])}),flush=True)
        if a.hold: time.sleep(a.hold)
    finally:
        server.shutdown();server.server_close();thread.join(timeout=5)
        with socket.socket() as s:
            s.settimeout(1); report["server_stopped"]=s.connect_ex(("127.0.0.1",port))!=0
        with (run/"evidence/http-results.json").open("x",encoding="utf-8") as f:json.dump(report,f,indent=2)
        print(json.dumps(report),flush=True)
    assert report["server_stopped"]
if __name__=="__main__":main()
