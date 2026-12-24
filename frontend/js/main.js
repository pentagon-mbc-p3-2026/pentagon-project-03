import {loadSynthetic} from "./data-loader.js";
import {loadWorldFixture} from "./world-loader.js";
import {mountWorldCharts,funnel} from "./world-charts.js";
import {DEFAULT_RANGE, filterChartRows, pointLabel} from "./chart-model.js";
const $ = id => document.getElementById(id);
// Only the isolated, explicitly marked preview requests the pinned G3 profile.
const g3=document.documentElement.dataset.snapshot==="synthetic-v2";
async function loadPreview(signal){
  const {loadHandoff}=await import("../compat/handoff.js");
  return loadHandoff(signal);
}
// One selection per page session. Navigation never resets filters or caches metrics.
const choiceFilters={budget:true,menu:true};
let view = "intro", originButton = null, verified = null, generation = 0, controller = null;
let range = {...DEFAULT_RANGE}, resizeWorld=null;
$("world-skyline").src=document.querySelector(".city-stage img").src;
$("to-index").addEventListener("click",()=>{
  $("chart-links").scrollIntoView({block:"start"});
  $("chart-links").querySelector("button")?.focus({preventScroll:true});
});
const reduced = matchMedia("(prefers-reduced-motion: reduce)");
let manualReduced = false, frame = 0, last = 0, drops = [];
const canvas=$("rain"), ctx=canvas.getContext("2d");
function isReduced(){return reduced.matches || manualReduced;}
function stopRain(){if(frame) cancelAnimationFrame(frame); frame=0;}
function drawRain(t=0,once=false){
  if(view!=="intro"||document.hidden)return;
  if(once||t-last>65){
    last=t; ctx.fillStyle=once?"#071015":"rgba(5,13,17,.23)";ctx.fillRect(0,0,canvas.width,canvas.height);
    ctx.font="15px monospace";
    for(let i=0;i<drops.length;i++){ctx.fillStyle=i%5===0?"#86e9d1":"#247c6f";ctx.fillText("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"[Math.floor(Math.random()*36)],i*17,drops[i]*17); if(drops[i]*17>canvas.height&&Math.random()>.965)drops[i]=0; drops[i]++;}
  }
  if(!once&&!isReduced()) frame=requestAnimationFrame(drawRain);
}
function setupRain(){
  stopRain();if(view!=="intro"||document.hidden)return;
  canvas.width=Math.max(1,canvas.clientWidth);canvas.height=Math.max(1,canvas.clientHeight);
  drops=Array.from({length:Math.ceil(canvas.width/17)},()=>Math.floor(Math.random()*canvas.height/17));
  ctx.fillStyle="#071015";ctx.fillRect(0,0,canvas.width,canvas.height);
  if(isReduced())drawRain(0,true);else frame=requestAnimationFrame(drawRain);
}
function updateMotion(){document.documentElement.classList.toggle("motion-reduced",isReduced()); $("motion-toggle").setAttribute("aria-pressed",String(isReduced()));$("motion-toggle").textContent=isReduced()?"모션 감소 켜짐":"모션 감소";setupRain();}
$("motion-toggle").addEventListener("click",()=>{manualReduced=!manualReduced;updateMotion();});
reduced.addEventListener("change", updateMotion);
document.addEventListener("visibilitychange",setupRain);
let previousWidth=innerWidth;
window.addEventListener("resize",()=>{setupRain();if(innerWidth===previousWidth)return;previousWidth=innerWidth;if(view==="choice") resizeChoice?.();if(view==="world"&&verified){renderChart();resizeWorld?.();}});
function show(name, focusId){
  view=name; for(const section of document.querySelectorAll("#app > .screen")) section.hidden=section.id!==name;
  window.scrollTo(0,0); stopRain(); if(name==="intro")setupRain(); 
  if(focusId)$(focusId).focus({preventScroll:true});
}
function goCity(){
  generation++;
  controller?.abort();
  show("city");
  const key=originButton?.id.replace(/^quick-|-sign$/g,"")||"world";
  const home=key==="data"?"world":key;
  const sign=$(home+"-sign");
  const target=sign.offsetParent!==null?sign:$("quick-"+(home==="world"?"data":home));
  target.focus({preventScroll:true});
}
function openWorld(button){originButton=button;show("world","world-title");loadWorld();}
$("enter-city").addEventListener("click",goCity);$("skip-intro").addEventListener("click",goCity);
$("world-sign").addEventListener("click",()=>openWorld($("world-sign")));$("quick-data").addEventListener("click",()=>openWorld($("quick-data")));
for(const id of ["back-city","back-city-bottom"])$(id).addEventListener("click",goCity);
for(const id of ["exit-city","quick-exit"])$(id).addEventListener("click",()=>show("intro","enter-city"));
document.addEventListener("keydown",e=>{if(e.key==="Escape"){if(view!=="intro"&&view!=="city"){e.preventDefault();goCity();}else if(view==="city"){e.preventDefault();show("intro","enter-city");}}});
for(let year=2017;year<=2026;year++){for(const id of ["start-year","end-year"]){const o=document.createElement("option");o.value=String(year);o.textContent=String(year);$(id).append(o);}}
function applyRange(){ $("start-year").value=String(range.start);$("end-year").value=String(range.end);}
applyRange();
for(const id of ["start-year","end-year"])$(id).addEventListener("change",()=>{range={start:Number($("start-year").value),end:Number($("end-year").value)};renderChart();});
$("reset-filter").addEventListener("click",()=>{range={...DEFAULT_RANGE};applyRange();renderChart();});
$("retry").addEventListener("click",loadWorld);
$("extra-retry").addEventListener("click",loadWorld);
function clearChart(){
  $("diagnostics").hidden=true;
  $("diagnostics").open=false;
  $("extra-digest").textContent="";
  $("to-index").hidden=true;
  $("chart-links").replaceChildren();verified=null;resizeWorld=null;$("world-extra").replaceChildren();$("world-extra").hidden=true;$("extra-error").hidden=true;$("extra-status").hidden=true;$("chart").replaceChildren();$("chart-table").replaceChildren();$("chart-panel").hidden=true;$("empty-state").hidden=true;$("tooltip").hidden=true;}
async function loadWorld(jump){
  const thisRun=++generation;controller?.abort(); controller=new AbortController();
  clearChart();$("error-state").hidden=true;$("data-status").textContent="데이터 로딩 및 SHA-256 검증 중…";
  try{const loaded=await (g3?loadPreview:loadSynthetic)(controller.signal);if(thisRun!==generation||view!=="world")return;verified=loaded;
      $("data-status").textContent="출시 후보 자료 확인 완료";
      $("diagnostics").hidden=false; $("verification").textContent="합성 데이터";
      $("data-source").textContent="C01 · schema v"+loaded.manifest.schema_version+" · 합성 스냅샷 · 생성일 KST "+loaded.manifest.generated_on_kst+" · SHA-256 "+loaded.digest+" · 공개 승인 없음";
      $("chart-panel").hidden=false;renderChart();
      $("extra-status").hidden=false;$("extra-status").textContent="C02–C08 · 합성 자료 검증 중…";
      try {
        const extra=g3?loaded:await loadWorldFixture(controller.signal);
        if(thisRun!==generation||view!=="world")return;
        $("world-extra").hidden=false;resizeWorld=mountWorldCharts($("world-extra"),extra,choiceFilters);
        $("chart-links").append($("world-extra").querySelector("nav"));
        $("extra-status").hidden=true;
        $("extra-digest").textContent="C02–C08 · 합성 자료 · SHA-256 "+extra.digest+" · 공개 승인 없음";
        $("to-index").hidden=false;
        if(Number.isInteger(jump)) $("chart-links").querySelectorAll("button")[jump-1]?.click();
        $("data-status").textContent="차트 8개 · 보고 싶은 주제를 선택하세요";
      } catch(err) {
        if(thisRun!==generation||view!=="world")return;
        $("world-extra").replaceChildren();$("world-extra").hidden=true;resizeWorld=null;
        $("extra-status").textContent="C02–C08 차단 · 이전 값 자동 사용 안 함 · C01 독립 검증 유지";
        $("extra-error-detail").textContent=err.message;$("extra-error").hidden=false;
      }
    }
  catch(error){if(thisRun!==generation||view!=="world")return;clearChart();$("data-status").textContent="데이터 검증 실패 · 이전 값 자동 사용 안 함";$("error-detail").textContent=error.message;$("error-state").hidden=false;}
}
const NS="http://www.w3.org/2000/svg";
const svgNode=(tag,attrs={},text)=>{const node=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))node.setAttribute(k,String(v));if(text!==undefined)node.textContent=text;return node;};
function renderChart(){
  if(!verified)return;
  const rows=filterChartRows(verified.rows,range);
  $("filter-summary").textContent=range.start+"–"+range.end+" · "+rows.length+"개 연도 (합성)";
  $("chart").replaceChildren();$("chart-table").replaceChildren();$("tooltip").hidden=true;
  $("empty-state").hidden=rows.length!==0;$("chart-area").hidden=rows.length===0;$("values").hidden=rows.length===0;
  if(!rows.length)return;
  const w=Math.max(288,Math.floor($("chart").clientWidth)),h=w<500?245:290,left=w<500?36:55,right=18,top=23,bottom=42;
  const max=Math.max(1,...rows.map(r=>r.candidate_count));const step=Math.max(1,Math.ceil(max/4));const upper=step*4;
  const x=i=>rows.length===1?(left+w-right)/2:left+(w-left-right)*i/(rows.length-1);const y=v=>top+(h-top-bottom)*(1-v/upper);
  const svg=svgNode("svg",{viewBox:"0 0 "+w+" "+h,role:"group","aria-label":"합성 출시 후보 수 그래프"});
  for(let i=0;i<=4;i++){const v=step*i;svg.append(svgNode("line",{x1:left,y1:y(v),x2:w-right,y2:y(v),class:"grid"}),svgNode("text",{x:left-6,y:y(v)+4,"text-anchor":"end",class:"axis-label"},String(v)));}
  for(let i=1;i<rows.length;i++)svg.append(svgNode("line",{x1:x(i-1),y1:y(rows[i-1].candidate_count),x2:x(i),y2:y(rows[i].candidate_count),class:rows[i].partial_year?"partial-line":"series"}));
  rows.forEach((r,i)=>{
    const label=pointLabel(r);
    if(w>=500||rows.length<=5||i%2===0||i===rows.length-1)svg.append(svgNode("text",{x:x(i),y:h-bottom+21,"text-anchor":"middle",class:"axis-label"},(w<500?String(r.year).slice(2):String(r.year))+(r.partial_year?"*":"")));
    const point=svgNode("circle",{cx:x(i),cy:y(r.candidate_count),r:7,class:"point"+(r.partial_year?" partial":""),tabindex:0,role:"button","aria-label":label,"data-year":r.year});
    const reveal=()=>{const tip=$("tooltip");tip.textContent=label;tip.hidden=false;tip.style.left=Math.max(0,Math.min(x(i)+12,w-tip.offsetWidth))+"px";tip.style.top=Math.max(0,y(r.candidate_count)-42)+"px";};
    point.addEventListener("pointerenter",reveal);point.addEventListener("pointerleave",()=>{if(document.activeElement!==point)$("tooltip").hidden=true;});point.addEventListener("focus",reveal);point.addEventListener("blur",()=>{$("tooltip").hidden=true;});point.addEventListener("click",reveal);point.addEventListener("keydown",e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();reveal();}});
    svg.append(point);
    const tr=document.createElement("tr");for(const [tag,text] of [["th",String(r.year)],["td",r.candidate_count.toLocaleString("ko-KR")],["td",r.partial_year?"부분연도":"전체 연도"]]){const cell=document.createElement(tag);cell.textContent=text;if(tag==="th")cell.scope="row";tr.append(cell);} $("chart-table").append(tr);
  });
  $("chart").append(svg);
}
updateMotion();

// Each city destination shares the same back, Escape and focus behavior.
let resizeChoice=null;
function visitRoom(id,button){
  originButton=button;
  show(id,id+"-title");
  if(id==="choice") loadChoice();
}
for(const room of document.querySelectorAll(".space")){
  for(const button of [$(room.id+"-sign"),$("quick-"+room.id)]){
    button.addEventListener("click",()=>visitRoom(room.id,button));
  }
}
document.querySelectorAll("[data-city]").forEach(button=>button.addEventListener("click",goCity));
document.querySelectorAll("[data-chart]").forEach(button=>button.addEventListener("click",()=>{
  generation++;controller?.abort();
  show("world","world-title");
  loadWorld(Number(button.dataset.chart));
}));
$("choice-retry").addEventListener("click",loadChoice);
async function loadChoice(){
  const token=++generation;
  controller?.abort();
  controller=new AbortController();
  resizeChoice=null;
  const plot=$("choice-plot"),result=$("choice-result");
  plot.replaceChildren();
  result.textContent="합성 자료 검증 중…";
  $("choice-source").textContent="";
  $("choice-retry").hidden=true;
  try{
    const loaded=await (g3?loadPreview:loadWorldFixture)(controller.signal);
    if(token!==generation||view!=="choice")return;
    resizeChoice=funnel(plot,loaded.fixture,"choice",(row,rate)=>{
      const number=document.createElement("strong");
      number.textContent=rate;
      const detail=document.createElement("p");
      detail.textContent="확정 제외 "+row.excluded_known_count+"건  ·  미확인 "+row.unknown_count+"건";
      result.replaceChildren("전체 "+row.sample_count+"건 중 선택 가능 "+row.selected_count+"건",number,detail);
    },choiceFilters);
    $("choice-source").textContent="C08 · "+(g3?loaded.fixture.source_windows.price_and_feature_and_choice.observed_on:loaded.manifest.generated_on_kst)+" 합성 관측 · KR 본편 가상 표본. 실제 시장을 대표하지 않습니다.";
  }catch(error){
    if(token!==generation)return;
    plot.replaceChildren();
    result.textContent="검증 실패 · "+error.message;
    $("choice-retry").hidden=false;
  }
}

function readStory(id){
  document.querySelectorAll("#studio article").forEach(a=>a.hidden=a.id!==id);
  document.querySelectorAll("[data-story]").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.story===id)));
  $(id).querySelector("h2").focus();
}
document.querySelectorAll("[data-story]").forEach(b=>b.addEventListener("click",()=>readStory(b.dataset.story)));
document.querySelectorAll("[data-room]").forEach(b=>b.addEventListener("click",()=>{
  const id=b.dataset.room,sign=$(id+"-sign");
  visitRoom(id,matchMedia("(max-width:720px)").matches?$("quick-"+id):sign);
  if(b.dataset.article)readStory(b.dataset.article);
}));

// Unregistered assets never trigger requests. Wire only reviewed local files.
document.querySelectorAll(".still,.cover img").forEach(img=>img.src=$("world-skyline").src);
function mountPublication({film,pdf,csv}){
  if(film?.video && film.captions && film.poster){
    const player=$("film-template").content.firstElementChild.cloneNode(true);
    player.poster=film.poster;
    player.querySelector("track").src=film.captions;
    player.src=film.video;
    player.addEventListener("error",()=>player.replaceWith("영상을 불러오지 못했습니다."));
    document.querySelector(".projection").replaceWith(player);
    document.querySelector("#cinema .deck").textContent="AI 생성 콘텐츠 · 한국어 자막";
    document.querySelector("#cinema aside").textContent=film.credit;
    $("cinema-title").textContent=film.title;
  }
  if(pdf){
    const links=$("pdf-template").content.cloneNode(true);
    links.querySelectorAll("a").forEach(a=>a.href=pdf.url);
    $("pdf-state").replaceWith(links);
    document.querySelector(".cover img").src=pdf.cover;
  }
  if(csv){
    const link=$("csv-template").content.firstElementChild.cloneNode(true);
    link.href=csv.url;
    link.textContent=csv.label;
    document.querySelector("#lab aside").replaceChildren(link);
  }
}
mountPublication({});
