import {pct,won,tri,selectYear,combination} from "./world-model.js";
const NS="http://www.w3.org/2000/svg";
const colors=["#70e1cc","#f4b86c","#9abaf5","#de9ce2","#afd17c","#82a6ab","#fac8d1","#7e8cef","#a4a395","#d9e9b3"];
const el=(t,text,cls)=>{const e=document.createElement(t);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e};
const sn=(t,a={},text)=>{const n=document.createElementNS(NS,t);Object.entries(a).forEach(([k,v])=>n.setAttribute(k,String(v)));if(text!==undefined)n.textContent=text;return n};
const fmt=n=>n.toLocaleString("ko-KR");
const yr=r=>r.release_year+(r.partial_year?"*":"");
const feature={korean_interface:"메뉴",korean_subtitles:"자막",korean_audio:"음성"};
const table=(panel,headers,rows,title="차트 데이터 표")=>{const d=el("details");const s=el("summary",title);const t=el("table");t.append(el("caption","합성 데이터 · 표시와 동일한 값"));const head=el("thead"),tr=el("tr");headers.forEach(h=>{const th=el("th",h);th.scope="col";tr.append(th)});head.append(tr);const body=el("tbody");rows.forEach(row=>{const tr=el("tr");row.forEach((v,i)=>{const cell=el(i===0?"th":"td",String(v));if(i===0)cell.scope="row";tr.append(cell)});body.append(tr)});t.append(head,body);d.append(s,t);panel.append(d)};
function legend(panel,labels,palette=colors){const l=el("ul",undefined,"chart-legend");labels.forEach((label,i)=>{const li=el("li");const sw=sn("svg",{viewBox:"0 0 14 14","aria-hidden":"true"});sw.append(sn("rect",{x:1,y:1,width:12,height:12,fill:palette[i]}));li.append(sw,el("span",label));l.append(li)});panel.append(l);}
function graph(panel,label,height=280){
  const W=panel.clientWidth<520?360:640,H=height,L=51,R=26,T=20,B=38;
  const wrap=el("div",undefined,"extra-graph"),svg=sn("svg",{viewBox:`0 0 ${W} ${H}`,role:"group","aria-label":label});
  const tip=el("p","차트 요소에 포인터를 올리거나 선택해 값을 확인하세요.","extra-tooltip");tip.setAttribute("role","status");tip.setAttribute("aria-live","polite");
  wrap.append(svg,tip);panel.append(wrap);
  function mark(n,description){n.classList.add("chart-mark");n.setAttribute("role","button");n.setAttribute("tabindex","0");n.setAttribute("aria-label",description);
    const show=()=>{tip.textContent=description};n.addEventListener("pointerenter",show);n.addEventListener("focus",show);n.addEventListener("click",show);n.addEventListener("keydown",e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();show()}});svg.append(n);}
  const labelAt=(x,y,s,anchor="middle")=>svg.append(sn("text",{x,y,"text-anchor":anchor,class:"axis-label"},s));
  const line=(x1,y1,x2,y2,cls="grid")=>svg.append(sn("line",{x1,y1,x2,y2,class:cls}));
  const grid=(max,format=fmt)=>{for(let i=0;i<=4;i++){const v=max*i/4,y=T+(H-T-B)*(1-i/4);line(L,y,W-R,y);labelAt(L-5,y+4,format(v),"end")}};
  return {W,H,L,R,T,B,svg,mark,labelAt,line,grid};
}
const rect=(x,y,w,h,fill)=>sn("rect",{x,y,width:Math.max(0,w),height:Math.max(0,h),fill,rx:1});
function yearFilter(panel,render){
  const f=el("div",undefined,"extra-filters");const label=el("label","연도 ");const sel=el("select");sel.setAttribute("aria-label",panel.dataset.chart+" 연도 필터");for(const v of ["all",...Array.from({length:10},(_,i)=>String(2017+i))]){const o=el("option",v==="all"?"전체 연도":v);o.value=v;sel.append(o)}label.append(sel);const reset=el("button","초기화","quiet");reset.type="button";f.append(label,reset);panel.append(f);const body=el("div");panel.append(body);const apply=()=>{body.replaceChildren();render(body,sel.value)};sel.addEventListener("change",apply);reset.addEventListener("click",()=>{sel.value="all";apply()});apply();return apply;
}
function genre(p,rows){
  const native=rows[0]?.weighted_count===undefined;
  const years=[...new Set(rows.map(r=>r.release_year))],genres=[...new Set(rows.map(r=>r.genre))];legend(p,genres);
  const g=graph(p,"연도별 가중 장르 비중 100% 누적 열");g.grid(1,v=>Math.round(v*100)+"%");const space=(g.W-g.L-g.R)/years.length,bw=Math.min(45,space*.73);
  years.forEach((y,i)=>{let sum=0;const group=rows.filter(r=>r.release_year===y);group.forEach(r=>{const h=(g.H-g.T-g.B)*r.weighted_share,x=g.L+(i+.5)*space-bw/2;const top=g.H-g.B-(sum+r.weighted_share)*(g.H-g.T-g.B);const color=colors[genres.indexOf(r.genre)];
    if(h>0)g.mark(rect(x,top,bw,h,color),`${yr(r)} · ${r.genre} · ${pct(r.weighted_share)} · ${native?"해당 게임 "+r.app_count:"가중 "+r.weighted_count} / ${r.core_genre_base}`);
    sum+=r.weighted_share});
    if(g.W>=520||years.length<=5||i%2===0||i===years.length-1)g.labelAt(g.L+(i+.5)*space,g.H-12,g.W<520&&years.length>5?String(y).slice(2)+(y===2026?"*":""):String(y)+(y===2026?"*":""));
  });table(p,["연도","장르",native?"해당 게임 수":"가중 수","분모","가중 비중"],rows.map(r=>[yr(r),r.genre,native?r.app_count:r.weighted_count,r.core_genre_base,pct(r.weighted_share)]));
}
function price(p,rows,meta){
  const g=graph(p,"양의 가격 구간별 게임 수 히스토그램"),max=4*Math.ceil(Math.max(4,...rows.map(r=>r.game_count))/4);g.grid(max,v=>String(Math.round(v*10)/10));const space=(g.W-g.L-g.R)/rows.length;
  rows.forEach((r,i)=>{const x=g.L+i*space+2,h=(g.H-g.T-g.B)*r.game_count/max;
    const lower=i===0?"0원 초과":fmt(r.lower_krw_inclusive)+"원 이상";
    const mark=rect(x,g.H-g.B-(h||18),space-4,h||18,h?colors[0]:"transparent");
    if(!h){mark.classList.add("zero-bin");g.labelAt(x+(space-4)/2,g.H-g.B-5,"0");}
    g.mark(mark,lower+" ~ "+fmt(r.upper_krw_exclusive)+"원 미만 · "+r.game_count+"건");
    g.labelAt(x+(space-4)/2,g.H-12,String(i)+"–"+String(i+1));});
  p.append(el("p",`가로축은 만원, 세로축은 게임 수(건)입니다. 양의 가격 ${meta.positive_sample_count??meta.positive_price_count}건 · 확인된 0원 ${meta.zero_price_count}건 · 가격 미확인 ${meta.unknown_price_count}건. 0원과 미확인은 분포 막대 제외.`,"chart-note"));
  table(p,["구간 (만원)","게임 수"],rows.map((r,i)=>[i===0?"0 초과 ~ 1 미만":r.bin_label_10000_krw,r.game_count]),"가격 구간별 게임 수");
  if(meta.free_status_examples)table(p,["무료 여부 (독립 사례)","관측 가격"],meta.free_status_examples.map(r=>[tri(r.is_free),won(r.price_krw)]),"무료 여부와 관측 가격 비교");
}
function costs(p,rows){
  legend(p,["본편 가격","선택 DLC 비용"],[colors[0],colors[1]]);
  const g=graph(p,"본편과 선택 DLC 가격 그룹 가로 막대",260),max=Math.max(...rows.flatMap(r=>[r.base_krw,r.additional_krw]),1),left=82,right=g.W-23;
  rows.forEach((r,i)=>{const y=20+i*72;g.labelAt(left-5,y+26,r.game_name.replace("합성 ","").replace(/^SYNTHETIC /,""),"end");
    [["본편",r.base_krw,colors[0]],["선택 DLC",r.additional_krw,colors[1]]].forEach(([l,v,c],j)=>{const w=(right-left-48)*v/max;g.mark(rect(left,y+j*25,Math.max(w,3),20,v===0?"#697780":c),`${r.game_name} · ${l} ${won(v)} · 최초 합계 ${won(r.first_krw)}`);g.labelAt(left+Math.max(w,3)+4,y+j*25+14,fmt(v),"start")})});
  table(p,["합성 경로","본편","DLC","최초 합계"],rows.map(r=>[r.game_name,won(r.base_krw),won(r.additional_krw),won(r.first_krw)]));
}
function features(p,rows){
  const names=["지원","미지원","미확인"],palette=[colors[0],colors[1],"#68757d"];legend(p,names,palette);
  const g=graph(p,"한국어 기능별 지원 미지원 미확인 가로 누적 막대",230),left=55,right=g.W-22;
  rows.forEach((r,i)=>{const y=27+i*62;g.labelAt(left-8,y+20,feature[r.feature],"end");let pos=left;
    [r.supported_count,r.unsupported_count,r.unknown_count].forEach((v,j)=>{const w=(right-left)*v/r.sample_count;if(v>0){g.mark(rect(pos,y,w,29,palette[j]),`${feature[r.feature]} · ${names[j]} ${v} / ${r.sample_count}건`);if(w>22)g.svg.append(sn("text",{x:pos+w/2,y:y+19,"text-anchor":"middle",class:j===2?"funnel-label unknown-label":"funnel-label"},String(v)));}pos+=w;});});
  table(p,["기능","지원","미지원","미확인","분모"],rows.map(r=>[feature[r.feature],r.supported_count,r.unsupported_count,r.unknown_count,r.sample_count]));
}
function area(p,rows){
  const g=graph(p,"연도별 한국어 지원율 영역 차트");g.grid(1,v=>Math.round(v*100)+"%");const x=i=>rows.length===1?g.W/2:g.L+(g.W-g.L-g.R)*i/(rows.length-1);const y=v=>g.T+(g.H-g.T-g.B)*(1-v);let segment=[];
  const flush=()=>{if(segment.length>1){const pts=segment.map(([xx,yy])=>xx+","+yy);const bottom=g.H-g.B;g.svg.append(sn("polygon",{points:[segment[0][0]+","+bottom,...pts,segment.at(-1)[0]+","+bottom].join(" "),fill:"#70e1cc",opacity:.2}));g.svg.append(sn("polyline",{points:pts.join(" "),fill:"none",stroke:colors[0],"stroke-width":2}))}segment=[]};
  rows.forEach((r,i)=>{if(r.korean_support_rate===null){flush();return}if(r.partial_year){flush();if(i&&rows[i-1].korean_support_rate!==null)g.line(x(i-1),y(rows[i-1].korean_support_rate),x(i),y(r.korean_support_rate),"partial-line");return}segment.push([x(i),y(r.korean_support_rate)])});flush();
  rows.forEach((r,i)=>{if(g.W>=520||rows.length<=5||i%2===0||i===rows.length-1)g.labelAt(x(i),g.H-12,g.W<520&&rows.length>5?String(r.release_year).slice(2)+(r.partial_year?"*":""):yr(r));if(r.korean_support_rate!==null)g.mark(sn("circle",{cx:x(i),cy:y(r.korean_support_rate),r:6,fill:r.partial_year?colors[1]:colors[0]}),`${yr(r)} · ${pct(r.korean_support_rate)} · ${r.korean_supported_count}/${r.language_known_count}건`);else g.labelAt(x(i),g.T+14,"N/A");});
  if(rows.every(r=>r.korean_support_rate===null))p.append(el("p","선택한 연도의 분모가 0이므로 비율은 미산출입니다.","chart-note"));
  table(p,["연도","지원","언어 확인","미확인","비율"],rows.map(r=>[yr(r),r.korean_supported_count,r.language_known_count,r.language_unknown_count,pct(r.korean_support_rate)]));
}
function scatter(p,rows){
  const g=graph(p,"리뷰 수 로그축과 긍정률 산점도"),plotted=rows.filter(r=>r.plotted),max=Math.max(1,...plotted.map(r=>Math.log10(r.total_reviews))),ceil=Math.ceil(max);g.grid(1,v=>Math.round(v*100)+"%");
  const x=v=>g.L+(g.W-g.L-g.R)*Math.log10(v)/ceil;
  for(let i=0;i<=ceil;i++)g.labelAt(x(10**i),g.H-12,fmt(10**i));
  plotted.forEach(r=>g.mark(sn("circle",{cx:x(r.total_reviews),cy:g.T+(g.H-g.T-g.B)*(1-r.positive_rate),r:7,fill:colors[0]}),`${r.game_name} · 리뷰 ${fmt(r.total_reviews)} · 긍정률 ${pct(r.positive_rate)} · ${r.positive_reviews}/${r.total_reviews}`));
  p.append(el("p",`로그 x축 · 표시 ${plotted.length}점 / 전체 ${rows.length}개 사례. 분모 0은 산점도 제외·표에 미산출로 유지. 리뷰는 판매량·매출이 아님.`,"chart-note"));
  table(p,["사례","리뷰 수","긍정","부정","긍정률"],rows.map(r=>[r.game_name,r.total_reviews,r.positive_reviews,r.negative_reviews,pct(r.positive_rate)]));
}
export function funnel(panel,fixture,prefix="dw",onChange,filters={budget:true,menu:true}){
  const f=el("div",undefined,"extra-filters");
  const make=(name,text)=>{const l=el("label",undefined,"check-label"),i=el("input");i.id=name;i.type="checkbox";l.append(i,el("span",text));f.append(l);return i};
  const b=make(prefix+"-budget","2만원 이하 (KRW)"),k=make(prefix+"-menu","한국어 메뉴 지원");const reset=el("button","초기화","quiet");reset.type="button";f.append(reset);panel.append(f);const body=el("div");panel.append(body);
  function render(){
    b.checked=filters.budget;
    k.checked=filters.menu;
    body.replaceChildren();const row=combination(fixture,filters.budget,filters.menu),base=fixture.charts.choice_funnel[0],a=[{label:"기준 표본",value:base.selected_count}];if(b.checked)a.push({label:"예산 조건",value:fixture.charts.choice_funnel[1].selected_count});if(k.checked)a.push({label:"메뉴 조건",value:row.selected_count});
    onChange?.(row,pct(row.sample_count ? row.selected_count/row.sample_count : null));
    const g=graph(body,"선택 조건별 게임 수 퍼널",220),left=24,right=g.W-24,full=right-left,step=170/a.length;
    a.forEach((r,i)=>{const w=full*r.value/base.selected_count,center=g.W/2,y=12+i*step,gap=8;const w2=i<a.length-1?full*a[i+1].value/base.selected_count:w;g.mark(sn("polygon",{points:`${center-w/2},${y} ${center+w/2},${y} ${center+w2/2},${y+step-gap} ${center-w2/2},${y+step-gap}`,fill:colors[i]}),`${r.label} · ${r.value}건`);g.svg.append(sn("text",{x:center,y:y+step/2,"text-anchor":"middle",class:"funnel-label"},r.label+" · "+r.value+"건"))});
    body.append(el("p",`선택 ${row.selected_count}건 · 확정 제외 ${row.excluded_known_count}건 · 미확인 ${row.unknown_count}건 / 기준 ${row.sample_count}건`,"chart-note"));
    table(body,["조합","선택","확정 제외","미확인","기준"],fixture.charts.choice_filter_combinations.map(r=>[(r.combination_id===row.combination_id?"▶ ":"")+({"00":"전체","01":"메뉴","10":"예산","11":"예산 + 메뉴"})[r.combination_id],r.selected_count,r.excluded_known_count,r.unknown_count,r.sample_count]));}
  function change(){
    filters.budget=b.checked;
    filters.menu=k.checked;
    render();
  }
  b.addEventListener("change",change);
  k.addEventListener("change",change);
  reset.addEventListener("click",()=>{
    filters.budget=filters.menu=true;
    render();
  });
  render();
  return render;
}
const defs=[
["C02","연도별 장르 비중","2017–2026* (부분연도) · % · 합성 후보의 핵심 장르 가중 분모(1/k) · 임의 장르 A–J, 실제 장르 통계 아님", "genre_share_by_year"],
["C03","유료 게임 가격 분포","2026-12-21 합성 관측 · KR/KRW · 0원 초과 · 첫 구간을 제외하고 하한 포함 · 상한 제외 · 0원 및 미확인 별도","price_distribution"],
["C04","본편과 선택 DLC 비용","2026-12-21 합성 관측 · KR/KRW · 3개 일회성 가상 경로 · 최초 합계, 필수 비용 아님","dlc_cost_comparison"],
["C05","한국어 메뉴·자막·음성 지원","2026-12-21 합성 관측 · 건 · 기능별 가상 표본 분모 · 지원/미지원/미확인 구분","korean_support_by_feature"],
["C06","출시연도별 한국어 지원율","2026-12-21 합성 관측 · 출시 2017–2026* · % · 가상 언어 확인 표본 분모 · 후보 수와 별개 · 2026 부분연도","korean_support_by_year"],
["C07","리뷰 수와 긍정률","2026-12-21 10시 KST 합성 관측 · 건/% · 가상 동일 조건 누적 리뷰 · 긍정/전체, 분모 0은 미산출","review_comparison"],
["C08","조건별 소비자 선택권","2026-12-21 합성 관측 · 건 · 가상 KR 본편 표본 · 고정 2만원/메뉴 조건 · 모집단 대표 아님","choice_funnel"]
];
export function mountWorldCharts(root,loaded,filters){
  root.replaceChildren();const f=loaded.fixture;
  const w=f.schema_version===2?f.source_windows:null;
  const sample=w?.price_and_feature_and_choice.observed_on;
  const dates=w&&{C03:sample,C04:w.dlc_cost.observed_on,C05:sample,C06:w.language_trend.observed_on,C07:f.charts.review_comparison[0].observed_at_kst.slice(0,10),C08:sample};
  const nav=el("nav",undefined,"chart-jump");nav.setAttribute("aria-label","DATA WORLD 차트 빠른 이동");
  [["C01","출시 후보"],...defs].forEach(([id,title])=>{const b=el("button",undefined,"quiet");b.append(el("span",id),el("strong",title));b.type="button";b.addEventListener("click",()=>{const target=document.getElementById(id==="C01"?"chart-heading":id+"-heading");target.focus();target.scrollIntoView({block:"start",behavior:"instant"})});nav.append(b)});root.append(nav);
  const rerenders=[];
  for(const [id,title,meta,key] of defs){
    const panel=el("section",undefined,"chart-panel extra-panel");panel.dataset.chart=id;panel.id=id;panel.setAttribute("aria-labelledby",id+"-heading");
    const header=el("div",undefined,"chart-head");const titleBox=el("div"),h=el("h2",id+" · "+title);h.id=id+"-heading";h.tabIndex=-1;titleBox.append(h,el("p",w?meta.replace("2026-12-21",dates[id]).replace("임의 장르 A–J","합성 장르 3개"):meta,"subtitle"));header.append(titleBox,el("span","합성 데이터","verified"));panel.append(header);
    if(id==="C02"){
      const skip=el("button","장르 그래프 건너뛰고 표 보기","skip-plot");
      skip.type="button";
      skip.addEventListener("click",()=>{const d=panel.querySelector("details");d.open=true;d.querySelector("summary").focus()});
      panel.append(skip);
    }
    const data=f.charts[key], body=el("div");body.dataset.chart=id;panel.append(body);root.append(panel);
    const redraw=()=>{body.replaceChildren();if(id==="C03")price(body,data,w?w.price_and_feature_and_choice:f.metadata.price);if(id==="C04")costs(body,data);if(id==="C05")features(body,data);if(id==="C07")scatter(body,data)};
    if(id==="C02")rerenders.push(yearFilter(body,(dest,v)=>genre(dest,selectYear(data,v))));
    else if(id==="C06")rerenders.push(yearFilter(body,(dest,v)=>area(dest,selectYear(data,v))));
    else if(id==="C08")rerenders.push(funnel(body,f,"dw",undefined,filters));
    else {redraw();rerenders.push(redraw)}
    panel.append(el("p","출처 · "+(w?"Backend 합성 v2":"프런트엔드 합성 자료")+" / 2026-12-21 생성 · 실제 분석 및 Power BI 수치 미연동","source"));
  }
  return ()=>{
    const expanded=Array.from(root.querySelectorAll("details"),d=>d.open);
    rerenders.forEach(fn=>fn());
    root.querySelectorAll("details").forEach((d,i)=>d.open=expanded[i]);
  };
}
