// Node 24 + installed Edge. Run against an isolated synthetic preview only.
import fs from 'node:fs';
import path from 'node:path';
import {spawn} from 'node:child_process';
import {createServer} from 'node:http';
import assert from 'node:assert/strict';
import {setTimeout as sleep} from 'node:timers/promises';
const run=path.resolve(process.argv[2]),site=path.join(run,'site');
assert.equal(path.dirname(run),path.resolve('../reference_packages/validation/DEV07_08_20261221/fe-preview'));
const out=path.join(run,'evidence','browser-'+Date.now());
fs.mkdirSync(out);
const routes=new Map(),events=[],checks=[];
for(const sub of ['',...fs.readdirSync(path.join(site,'test-scenarios')).map(n=>'test-scenarios/'+n+'/')]){
 for(const f of ['index.html',...fs.readdirSync('frontend/js').map(s=>'js/'+s),'styles/main.css']){
  assert.deepEqual(fs.readFileSync('frontend/'+f),fs.readFileSync(site+'/'+sub+f),f);
 }
 for(const f of fs.readdirSync(site+'/'+sub,{recursive:true})){
  const name=f.replaceAll('\\','/');
  if(!/^(index.html|assets\/[\w.-]+|js\/[\w.-]+|styles\/main.css|data\/(fe-dev0702\/)?([0-9a-f]{64}\/)?[\w.-]+\.json)$/.test(name))continue;
  routes.set('/'+sub+name,fs.readFileSync(site+'/'+sub+f));
 }
 routes.set('/'+sub,routes.get('/'+sub+'index.html'));
}
routes.set('/qa.html',fs.readFileSync('tests/frontend/city_qa.html'));
const g3=process.argv.includes('--g3');

if(g3){
 routes.set("/g3-qa.html",routes.get("/qa.html"));
 for(const f of fs.readdirSync(site+'/g3',{recursive:true})){
  const name=f.replaceAll('\\','/');
  if(/^(index.html|assets\/[\w.-]+|(?:compat|js)\/[\w.-]+|styles\/main.css|data\/([0-9a-f]{64}\/)?[\w.-]+\.json)$/.test(name))
   routes.set('/g3/'+name,fs.readFileSync(site+'/g3/'+name));
 }
 routes.set('/g3/',routes.get('/g3/index.html'));
 // Invalid responses exist only in the QA process. Never edit either copy on disk.
 for(const [route,original] of [...routes]){
  if(!route.startsWith('/g3/'))continue;
  const badVersion=route.endsWith('/manifest.json')?Buffer.from(original.toString().replace('"schema_version": 2','"schema_version": 999')):original;
  const badHash=route.endsWith('/chart_data.json')?Buffer.concat([original,Buffer.from(' ')]):original;
  routes.set(route.replace('/g3/','/fault-schema/'),badVersion);
  routes.set(route.replace('/g3/','/fault-hash/'),badHash);
 }
}
const server=createServer((req,res)=>{
 const url=req.url,buf=routes.get(url);
 res.writeHead(buf?200:404,{'Content-Type':({js:'text/javascript',json:'application/json',ico:'image/x-icon',png:'image/png',css:'text/css'})[url.split('.').pop()]||'text/html; charset=utf-8','Cache-Control':'no-store'});
 res.end(buf);
});
await new Promise(resolve=>server.listen(process.argv.includes("--alt")?8081:8080,'127.0.0.1',resolve));

const url='http://127.0.0.1:' + server.address().port + '/';
globalThis.location=new URL(url);
globalThis.window={isSecureContext:!!globalThis.crypto?.subtle};
const {loadSynthetic}=await import('../../frontend/js/data-loader.js');
const {loadWorldFixture}=await import('../../frontend/js/world-loader.js');
const c01=await loadSynthetic(),world=await loadWorldFixture();
if(g3){
 globalThis.location=new URL(url+'g3/');
 const {loadHandoff}=await import('../../frontend/compat/handoff.js');
 assert.equal((await loadHandoff()).rows.length,10);
 for(const fault of ['hash','schema']){
   globalThis.location=new URL(url+'fault-'+fault+'/');
   await assert.rejects(loadHandoff(),/SHA-256/);
 }
 globalThis.location=new URL(url+'g3/');
}
const statuses=[];
for(const [route,bytes] of routes){
 const res=await fetch(url+route.slice(1));
 assert.equal(res.status,200);assert.deepEqual(Buffer.from(await res.arrayBuffer()),bytes);
 statuses.push(route);
}
for(const name of ['hash','missing','scope','schema','malformed','path','extra-hash','extra-missing']){
 globalThis.location=new URL(url+'test-scenarios/'+name+'/');
 if(name.startsWith('extra')){await loadSynthetic();await assert.rejects(loadWorldFixture())}
 else await assert.rejects(loadSynthetic());
}
console.log({requests:statuses.length,blocked:g3?10:8,hashes:[c01.digest,world.digest]});
fs.writeFileSync(path.join(out,'http.json'),JSON.stringify({statuses,blocked:g3?10:8,hashes:[c01.digest,world.digest]},null,2));
if(process.argv.includes('--http')){server.close();process.exit(0)}
if(process.argv.includes('--serve')){console.log(url);
 if(g3&&process.argv.includes('--open')){
  spawn('explorer.exe',[url+'g3-qa.html'],{windowsHide:true,stdio:'ignore'}).unref();
 }
 await new Promise(resolve=>server.once('close',resolve));process.exit(0)}
const profile=fs.mkdtempSync(path.join(run,'qa-'));
const edge=spawn(process.argv.includes('--chrome')?'C:/Program Files/Google/Chrome/Application/chrome.exe':'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',['--headless=new','--disable-gpu','--no-first-run','--disable-background-networking','--user-data-dir='+profile,'--remote-debugging-port=0','about:blank'],{windowsHide:true,env:{...process.env,TEMP:profile,TMP:profile},stdio:['ignore','ignore','inherit']});
let ws,seq=0;
const pending=new Map();
const send=(method,params={})=>new Promise((resolve,reject)=>{
 const id=++seq;pending.set(id,{resolve,reject});ws.send(JSON.stringify({id,method,params}));
 setTimeout(()=>{if(pending.delete(id))reject(Error(method+' timeout'))},45000).unref();
});
const ev=async expression=>{
 const r=await send('Runtime.evaluate',{expression,returnByValue:true});
 if(r.exceptionDetails)throw Error(r.exceptionDetails.exception.description);
 return r.result.value;
};
async function wait(expr){
 for(let i=0;i<80;i++){if(await ev(expr))return;await sleep(75)}
 throw Error(expr+' '+await ev('document.body.innerText.slice(-500)'));
}
function check(name,ok){assert.ok(ok,name);checks.push(name);console.log(name)}
const shot=async name=>fs.writeFileSync(path.join(out,name+'.jpg'),Buffer.from((await send('Page.captureScreenshot',{format:'jpeg',quality:86})).data,'base64'));
const key=async(key,code)=>{for(const type of ['keyDown','keyUp'])await send('Input.dispatchKeyEvent',{type,key,code:key,windowsVirtualKeyCode:code})};
const click=async(s,touch=false)=>{
 
 const {x,y}=await ev('(()=>{const n=document.querySelector('+JSON.stringify(s)+');n.scrollIntoView({block:"center"});let r=n.getBoundingClientRect();return {x:r.x+r.width/2,y:r.y+r.height/2}})()');
 if(touch){for(const type of ['touchStart','touchEnd'])await send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchStart'?[{x,y}]:[]});await sleep(100)}
 else for(const type of ['mouseMoved','mousePressed','mouseReleased'])await send('Input.dispatchMouseEvent',{type,x,y,button:'left',clickCount:1});
};
async function open(sub='',mobile=false){
 await send('Page.navigate',{url:url+sub});
 await wait('location.href==="'+url+sub+'" && document.readyState==="complete" && !!document.querySelector("#enter-city")');
 await click(mobile?'#skip-intro':'#enter-city',mobile);
 await wait('!document.querySelector("#city").hidden');
 await click(mobile?'#quick-data':'#world-sign',mobile);
 await wait('!document.querySelector("#world").hidden');
}
try{
 const portFile=path.join(profile,'DevToolsActivePort');
 for(let i=0;i<120&&!fs.existsSync(portFile);i++)await sleep(100);
 const port=Number(fs.readFileSync(portFile,'utf8').split('\n')[0]);
 
 
 const page=await(await fetch('http://127.0.0.1:'+port+'/json/new?about:blank',{method:'PUT'})).json();
 ws=new WebSocket(page.webSocketDebuggerUrl);
 ws.onclose=e=>console.log('closed',e.code,e.reason);
 ws.onmessage=async e=>{
  const {id,result,error,method,params:p}=JSON.parse(e.data);
  if(id&&pending.has(id)){const h=pending.get(id);pending.delete(id);if(error)h.reject(Error(error.message));else h.resolve(result)}
  if(method==='Network.responseReceived')events.push([p.response.status,p.response.url]);
  if(method==='Runtime.exceptionThrown'||method==='Network.loadingFailed'||(method==='Runtime.consoleAPICalled'&&['warning','error'].includes(p.type))||(method==='Log.entryAdded'&&['warning','error'].includes(p.entry.level)))events.push([method,p]);
 };
 await new Promise((resolve,reject)=>{ws.onopen=resolve;ws.onerror=reject});
 for(const domain of ['Page','Runtime','Network','Log'])await send(domain+'.enable');
 
 console.log(out,(await send('Browser.getVersion')).product);
 for(const width of [1280,320,390]){
  const mobile=width<720;
  const mode=String(width);
  await send('Emulation.setDeviceMetricsOverride',{width,height:mobile?844:960,deviceScaleFactor:1,mobile});
  await send('Emulation.setTouchEmulationEnabled',{enabled:mobile});
  await send('Emulation.setEmulatedMedia',{features:[{name:'prefers-reduced-motion',value:mobile?'reduce':'no-preference'}]});
  await open(g3?'g3/':'',mobile);
  await wait('document.querySelectorAll(".extra-graph svg").length===7');
  check(mode+' motion and layout',await ev('document.documentElement.classList.contains("motion-reduced")==='+mobile+' && document.documentElement.scrollWidth<=innerWidth'));
  for(let i=1;i<=8;i++){
   const id=i===1?'#chart-panel':'#C0'+i,mark=id+(i===1?' .point':' .chart-mark');
   await click('.chart-jump button:nth-child('+i+')',mobile);
   check(mode+' C0'+i+' navigation and table',await ev('document.activeElement===document.querySelector("'+id+' h2") && !!document.querySelector("'+id+' tbody tr") && document.querySelector("'+mark+'").getBoundingClientRect().width>0'));
   await sleep(90);await shot(mode+'-C0'+i);
   if(mobile)await click(mark,true);
   else {await ev('document.querySelector("'+mark+'").focus()');await key('Enter',13)}
   check(mode+' C0'+i+' tooltip',await ev('document.querySelector("'+id+(i===1?' #tooltip':' .extra-tooltip')+'").textContent===document.querySelector("'+mark+'").getAttribute("aria-label")'));
  }
  for(const [sel,n] of g3?[['#dw-budget',7],['#dw-menu',12],['#dw-budget',6],['#C08 .extra-filters button',4]]:[['#dw-budget',7],['#dw-menu',13],['#dw-budget',8],['#C08 .extra-filters button',5]]){
   await click(sel,mobile);check(mode+' choice '+n,await ev('document.querySelector("#C08 .chart-note").textContent.startsWith("선택 '+n+'건")'));
  }
  const select=async(s,v)=>ev('(()=>{let e=document.querySelector("'+s+'");e.value="'+v+'";e.dispatchEvent(new Event("change"))})()');
  await select('#start-year',2026);await select('#end-year',2019);
  check(mode+' empty',await ev('!document.querySelector("#empty-state").hidden'));
  await click('#reset-filter',mobile);
  if(g3)check(mode+' C01 reset partial',await ev('document.querySelectorAll(".point").length===10 && document.querySelector(".point").ariaLabel.includes("12건") && !!document.querySelector(".partial")'));
  else check(mode+' C01 reset zero partial',await ev('document.querySelectorAll(".point").length===10 && document.querySelector(".point[data-year=\\"2019\\"]").ariaLabel.includes("0건") && !!document.querySelector(".partial")'));
  for(const id of ['#C02','#C06']){
   await select(id+' select',id==='#C02'?2026:2019);
   if(g3)check(mode+id+' filter',await ev('document.querySelectorAll("'+id+' tbody tr").length==='+ (id==='#C02'?3:1)));
   else check(mode+' '+id+' filter',await ev(id==='#C02'?'document.querySelectorAll("#C02 tbody tr").length===10':'document.querySelector("#C06 tbody").textContent.includes("미산출")'));
   await click(id+' .extra-filters button',mobile);
   check(mode+' '+id+' reset',await ev('document.querySelector("'+id+' select").value==="all"'));
  }
  check(mode+' zero reviews',await ev('document.querySelector("#C07 tbody").textContent.includes("미산출") && document.querySelectorAll("#C07 circle").length===5'));
  if(mobile)await click('#back-city-bottom',true);else await key('Escape',27);
  check(mode+' city return',await ev('!document.querySelector("#city").hidden'));
  if(g3){
   await click(mobile?'#quick-choice':'#choice-sign',mobile);
   await wait('!!document.querySelector("#choice-result strong")');
   for(const [sel,n,rate] of [['',4,'33.3%'],['#choice-budget',7,'58.3%'],['#choice-menu',12,'100.0%'],['#choice-budget',6,'50.0%'],['#choice-menu',4,'33.3%']]){
    if(sel)await click(sel,mobile);
    check(mode+' choice world '+rate,await ev('document.querySelector("#choice-result strong").textContent==="'+rate+'" && document.querySelector("#choice-result").textContent.includes("선택 가능 '+n+'건") && document.documentElement.scrollWidth<=innerWidth'));
   }
   await shot(mode+'-choice');
   await key('Escape',27);
  }
  await key('Escape',27);check(mode+' intro return',await ev('!document.querySelector("#intro").hidden'));
 }
 check('normal console and network',events.length>10&&events.every(([n,u])=>n===200&&u.startsWith(url)));
 if(g3)for(const fault of ['hash','schema']){
  await open('fault-'+fault+'/',true);
  await wait('!document.querySelector("#error-state").hidden');
  check('g3 blocked '+fault,await ev('document.querySelector("#chart-panel").hidden && !document.querySelector(".extra-graph") && !document.querySelector(".point")'));
 }

 if(!g3)for(const name of ['hash','missing','schema','scope','malformed','path','extra-hash','extra-missing']){
  await open('test-scenarios/'+name+'/',true);
  const extra=name.startsWith('extra');
  await wait('!document.querySelector("'+(extra?'#extra-error':'#error-state')+'").hidden');
  check(name,await ev('document.querySelector("#chart-panel").hidden==='+!extra+' && !document.querySelector(".extra-graph")'));
  if(name.includes('hash')){await ev('document.querySelector("'+(extra?'#extra-error':'#error-state')+'").scrollIntoView({block:"center"})');await shot(name)}
 }
 check('no runtime exception',!events.some(([n])=>n==='Runtime.exceptionThrown'));
 console.log('PASS',checks.length);
}finally{
 fs.writeFileSync(path.join(out,'results.json'),JSON.stringify({checks,events,g3},null,2));
 ws?.close();edge.kill();server.closeAllConnections();server.close();
}
