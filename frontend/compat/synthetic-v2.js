// ADR-DEV03-001-R1. This profile must never accept a team_internal payload.
import {IDS, combination} from "../js/world-model.js";

const record = x => x !== null && typeof x === "object" && !Array.isArray(x);
const count = x => Number.isSafeInteger(x) && x >= 0;
const text = x => typeof x === "string" && x.trim().length > 0;
const id = x => text(x) && /^[1-9][0-9]*$/.test(x);
const share = x => Number.isFinite(x) && x >= 0 && x <= 1;
const close = (a,b) => Math.abs(a-b) <= 1e-8;
const date = x => text(x) && /^\d{4}-\d{2}-\d{2}$/.test(x) &&
  Number.isFinite(Date.parse(x)) && new Date(x).toISOString().slice(0,10) === x;
const year = r => count(r.release_year) && r.release_year >= 2017 &&
  r.release_year <= 2026 && r.partial_year === (r.release_year === 2026);
const fields = (r,fn,...names) => names.every(k => Object.hasOwn(r,k) && fn(r[k]));
const exact = (r,names) => record(r) && Object.keys(r).length === names.length &&
  names.every(k => Object.hasOwn(r,k));
function check(ok,field) {
  if (!ok) throw Error("합성 v2 검증 실패 · "+field);
}
const digest = x => text(x) && /^[a-f0-9]{64}$/.test(x);
export function validateV2Manifest(m,expected) {
  check(record(m) && m.manifest_version === 1 && m.schema_version === 2 &&
    m.scope === "synthetic_dev" && m.data_kind === "synthetic" &&
    m.publication_approved === false && date(m.generated_on_kst) &&
    m.analytics_zip_sha256 === null && m.source_integrated_sha256 === null,"manifest profile");
  check(digest(expected) && m.chart_data_sha256 === expected &&
    m.chart_data_path === expected+"/chart_data.json","trusted SHA-256 / path");
  return m;
}

const windows = ["release","price_and_feature_and_choice","language_trend","reviews",
  "choice","genre_share","dlc_cost"];
function matches(actual,expected) {
  if (record(expected)) return exact(actual,Object.keys(expected)) &&
    Object.keys(expected).every(k=>matches(actual[k],expected[k]));
  if (Array.isArray(expected)) return Array.isArray(actual) && actual.length===expected.length &&
    expected.every((v,i)=>matches(actual[i],v));
  return actual===expected && (typeof actual!=="number" || Number.isFinite(actual));
}
function validateMetadata(p,m,expectedWindows) {
  check(record(p) && p.schema_version===2 && p.project==="PENTAGON" &&
    p.scope==="synthetic_dev" && p.generated_on_kst===m.generated_on_kst &&
    p.publication_approved===false && p.contract_status==="REVIEW_REQUIRED","payload profile");
  check(matches(p.web_source,{name:"synthetic fixture",sha256:null}) &&
    matches(p.source_versions,{integrated_zip_sha256:null,analytics_zip_sha256:null,
      analytics_schema_version:null,analytics_chart_json_sha256:null,
      web_source_role:"synthetic fixture only"}),"synthetic lineage");
  // Window leaf names must come from the separately reviewed BE metadata, never
  // inferred from the received payload or copied from the real candidate.
  check(exact(expectedWindows,windows) && windows.every(k=>record(expectedWindows[k]) &&
    Object.keys(expectedWindows[k]).length>0) && matches(p.source_windows,expectedWindows),"source_windows");
}

function dataset(charts,key,identity,valid) {
  const rows=charts[key];
  check(Array.isArray(rows) && rows.length>0 && rows.every(r=>record(r)&&valid(r)),key);
  check(new Set(rows.map(identity)).size===rows.length,key+" 중복 키");
  return rows;
}
const partition=(r,total) => fields(r,count,total,"selected_count","excluded_known_count","unknown_count") &&
  r[total]===r.selected_count+r.excluded_known_count+r.unknown_count;
function validateChoice(p) {
  const stages=dataset(p.charts,IDS[6],r=>r.step,r=>partition(r,"input_count") &&
    count(r.step) && r.step>=1 && r.step<=3 && text(r.step_key));
  const options=dataset(p.charts,IDS[7],r=>r.combination_id,r=>{
    const key=r.combination_id;
    return text(key) && /^[01]{2}$/.test(key) && r.budget_enabled===(key[0]==="1") &&
      r.korean_menu_enabled===(key[1]==="1") && r.budget_krw===(r.budget_enabled?20000:null) &&
      partition(r,"sample_count");
  });
  check(stages.length===3 && new Set(stages.map(r=>r.step_key)).size===3 &&
    options.length===4,"C08 단계와 조합");
  const [base,budget,both]=[1,2,3].map(i=>stages.find(r=>r.step===i));
  check(base.input_count>0 && base.input_count===base.selected_count &&
    budget.input_count===base.selected_count && both.input_count===budget.selected_count &&
    options.every(r=>r.sample_count===base.input_count),"C08 분모");
  const menu=combination(p,false,true);
  check(menu.selected_count>=both.selected_count,"C08 메뉴 교집합");
  for (const [r,s] of [[combination(p,false,false),base],[combination(p,true,false),budget],
    [combination(p,true,true),both]]) {
    check(r.selected_count===s.selected_count &&
      r.excluded_known_count===s.excluded_known_count+(s===both?budget.excluded_known_count:0) &&
      r.unknown_count===s.unknown_count+(s===both?budget.unknown_count:0),"C08 누적 제외 및 미확인");
  }
}

export function validateV2Payload(p,m,trust) {
  validateV2Manifest(m,trust?.sha256);
  validateMetadata(p,m,trust.windows);
  const c=p.charts;
  check(exact(c,["release_candidates",...IDS]),"8 charts + helper");
  dataset(c,"release_candidates",r=>r.release_year,r=>year(r)&&count(r.candidate_count));
  const genres=dataset(c,IDS[0],r=>JSON.stringify([r.release_year,r.genre]),
    r=>year(r)&&text(r.genre)&&fields(r,count,"base","app_count")&&r.base>0&&
      r.app_count<=r.base&&share(r.weighted_share)&&r.weighted_share<=r.app_count/r.base+1e-8);
  const groups=new Map();
  for(const r of genres){
    const g=groups.get(r.release_year)??{base:r.base,sum:0};
    check(g.base===r.base,"C02 연도별 분모");
    g.sum+=r.weighted_share;
    groups.set(r.release_year,g);
  }
  for(const g of groups.values()) check(close(g.sum,1),"C02 가중 비중 합계");
  const prices=dataset(c,IDS[1],r=>r.bin_id,r=>text(r.bin_label_10000_krw) &&
    fields(r,count,"bin_id","lower_krw_inclusive","upper_krw_exclusive","game_count") &&
    r.lower_krw_inclusive<r.upper_krw_exclusive);
  const sorted=prices.toSorted((a,b)=>a.lower_krw_inclusive-b.lower_krw_inclusive);
  check(sorted.every((r,i)=>!i || sorted[i-1].upper_krw_exclusive<=r.lower_krw_inclusive),"C03 구간 중첩");
  dataset(c,IDS[2],r=>r.route_id,r=>fields(r,text,"route_id","game_name","dlc_name","cycle","condition","evidence_id") &&
    id(r.app_id)&&id(r.product_id)&&date(r.observed_at)&&r.recurring===false&&r.region==="KR"&&r.currency==="KRW"&&
    fields(r,count,"base_krw","additional_krw","first_krw")&&r.first_krw===r.base_krw+r.additional_krw);
  const features=dataset(c,IDS[3],r=>r.feature,r=>text(r.feature)&&
    fields(r,count,"supported_count","unsupported_count","unknown_count","sample_count") &&
    r.sample_count===r.supported_count+r.unsupported_count+r.unknown_count);
  check(features.length===3,"C05 세 기능");
  dataset(c,IDS[4],r=>r.release_year,r=>year(r)&&
    fields(r,count,"eligible_app_count","language_known_count","korean_supported_count","language_unknown_count") &&
    r.language_known_count>0 && r.language_known_count+r.language_unknown_count===r.eligible_app_count &&
    r.korean_supported_count<=r.language_known_count && share(r.korean_support_rate) &&
    close(r.korean_support_rate,r.korean_supported_count/r.language_known_count));
  const reviews=dataset(c,IDS[5],r=>r.app_id,r=>id(r.app_id)&&text(r.game_name)&&text(r.review_scope)&&
    text(r.observed_at_kst)&&date(r.observed_at_kst.slice(0,10))&&
    /^\d{4}-\d\d-\d\dT(?:[01]\d|2[0-3]):[0-5]\d:[0-5]\d(?:\.\d+)?\+09:00$/.test(r.observed_at_kst)&&
    fields(r,count,"total_reviews","positive_reviews","negative_reviews") &&
    r.total_reviews===r.positive_reviews+r.negative_reviews && r.plotted===(r.total_reviews>0) &&
    (r.plotted ? count(r.chart_order)&&share(r.positive_rate)&&close(r.positive_rate,r.positive_reviews/r.total_reviews)
      : r.positive_rate===null && r.chart_order===null));
  check(reviews.every(r=>r.review_scope===reviews[0].review_scope &&
    r.observed_at_kst===reviews[0].observed_at_kst),"C07 관측 조건");
  const orders=reviews.filter(r=>r.plotted).map(r=>r.chart_order);
  check(new Set(orders).size===orders.length,"C07 표시 순서");
  validateChoice(p);
  return p;
}
