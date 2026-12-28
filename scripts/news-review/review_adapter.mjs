// R18 SHA-pinned team-internal reader. No fetch, no deployment, no synthetic fallback.
// Use only within a separate internal review route. DO NOT feed into existing loadSnapshot.
export const REVIEW_SHA256="1f9553114e553a2cfc40591e88272de5c466e4a0e3273ddea632438ebdf98a7b";
export const COUNTS=Object.freeze({release_candidates:10,genre_share_by_year:100,price_distribution:7,dlc_cost_comparison:3,korean_support_by_feature:3,korean_support_by_year:10,review_comparison:20,choice_funnel:3,choice_filter_combinations:4});
const ensure=(x,msg)=>{if(!x)throw new Error("R18 review blocked: "+msg)};
const sum=(xs)=>xs.reduce((a,b)=>a+b,0);
const int=(x)=>Number.isSafeInteger(x)&&x>=0;
const unique=(xs)=>new Set(xs).size===xs.length;
const close=(x,y,eps=1e-10)=>Number.isFinite(x)&&Math.abs(x-y)<=eps;
const record=x=>x!==null&&typeof x==="object"&&!Array.isArray(x);
const checkCounts=(r,ks)=>ks.every(k=>int(r[k]));
const year=r=>int(r.release_year)&&r.release_year>=2017&&r.release_year<=2026&&r.partial_year===(r.release_year===2026);
const freeze=o=>{if(o&&typeof o==="object"){for(const v of Object.values(o))freeze(v);Object.freeze(o)}return o};
export function validateReviewPayload(p){
  ensure(record(p)&&p.schema_version===2&&p.project==="PENTAGON"&&p.scope==="team_internal_review"&&p.generated_on_kst==="2026-12-28"&&p.contract_status==="REVIEW_REQUIRED_REAL_DATA_ADAPTER"&&p.runtime_ready===false&&p.publication_approved===false,"review-only profile");
  ensure(record(p.source_windows)&&record(p.source_versions),"missing provenance");
  const c=p.charts;ensure(record(c)&&Object.keys(c).length===9,"9 chart arrays");
  for(const [k,n] of Object.entries(COUNTS))ensure(Array.isArray(c[k])&&c[k].length===n&&c[k].every(record),k+" row count");
  const a=c.release_candidates;ensure(a.every(r=>year(r)&&int(r.candidate_count))&&unique(a.map(r=>r.release_year))&&sum(a.map(r=>r.candidate_count))===136575,"candidate total");
  const annual=new Map(a.map(r=>[r.release_year,r.candidate_count]));ensure(annual.get(2017)===5888&&annual.get(2018)===7406,"candidate exclusions");
  const g=c.genre_share_by_year;ensure(unique(g.map(r=>r.release_year+":"+r.genre))&&g.every(r=>year(r)&&typeof r.genre==="string"&&r.genre&&checkCounts(r,["base","app_count"])&&r.base>0&&r.base<=annual.get(r.release_year)&&r.app_count<=r.base&&r.weighted_share>=0&&r.weighted_share<=r.app_count/r.base+1e-8),"genre base/count/share");
  for(const [y] of annual){const z=g.filter(r=>r.release_year===y);ensure(z.length===10&&unique(z.map(r=>r.genre))&&z.every(r=>r.base===z[0].base)&&close(sum(z.map(r=>r.weighted_share)),1,5.1e-8),"genre year "+y);if(y===2018)ensure(z[0].base===7256,"2018 genre exclusion");if(y===2017)ensure(z[0].base===5695,"2017 genre base")}
  const bins=c.price_distribution;ensure(bins.every((r,i)=>checkCounts(r,["game_count","bin_id","lower_krw_inclusive","upper_krw_exclusive"])&&r.bin_id===i+1&&r.lower_krw_inclusive===(i===0?1:i*10000)&&r.upper_krw_exclusive===(i+1)*10000)&&sum(bins.map(r=>r.game_count))===35,"positive-price bins");
  const price=p.source_windows.price_and_feature_and_choice;ensure(price.sample_count===54&&price.positive_price_count===35&&price.zero_price_count===14&&price.unknown_price_count===5&&price.known_price_count===49,"price population");
  const dlc=c.dlc_cost_comparison;ensure(unique(dlc.map(r=>r.route_id))&&dlc.every(r=>checkCounts(r,["base_krw","additional_krw","first_krw"])&&r.first_krw===r.base_krw+r.additional_krw&&r.app_id!==r.product_id&&r.region==="KR"&&r.currency==="KRW"&&r.recurring===false&&r.cycle==="1회"),"DLC");
  const features=c.korean_support_by_feature;ensure(unique(features.map(r=>r.feature))&&["korean_interface","korean_subtitles","korean_audio"].every(k=>features.some(r=>r.feature===k))&&features.every(r=>checkCounts(r,["supported_count","unsupported_count","unknown_count","sample_count"])&&r.sample_count===54&&r.supported_count+r.unsupported_count+r.unknown_count===54),"feature partition");
  const trend=c.korean_support_by_year;ensure(unique(trend.map(r=>r.release_year))&&trend.every(r=>year(r)&&checkCounts(r,["eligible_app_count","language_known_count","korean_supported_count","language_unknown_count"])&&r.eligible_app_count===r.language_known_count+r.language_unknown_count&&r.language_known_count>0&&r.korean_supported_count<=r.language_known_count&&close(r.korean_support_rate,r.korean_supported_count/r.language_known_count)),"HF rate");
  const reviews=c.review_comparison;ensure(unique(reviews.map(r=>r.app_id))&&reviews.every(r=>checkCounts(r,["total_reviews","positive_reviews","negative_reviews"])&&r.total_reviews===r.positive_reviews+r.negative_reviews&&(r.total_reviews? r.plotted===true&&close(r.positive_rate,r.positive_reviews/r.total_reviews):r.plotted===false&&r.positive_rate===null&&r.chart_order===null)),"review scopes/null");
  ensure(reviews.filter(r=>r.plotted).map(r=>r.chart_order).sort((a,b)=>a-b).every((v,i)=>v===i+1)&&reviews.filter(r=>r.plotted).length===17,"plot order");
  const funnel=c.choice_funnel;const keys=["all_kr55_games","price_lte_20000_krw","korean_interface_supported"];
  ensure(funnel.every((r,i)=>r.step===i+1&&r.step_key===keys[i]&&checkCounts(r,["input_count","selected_count","excluded_known_count","unknown_count"])&&r.input_count===r.selected_count+r.excluded_known_count+r.unknown_count&&r.input_count===(i?funnel[i-1].selected_count:54))&&funnel.map(r=>r.selected_count).join(",")==="54,34,22","funnel");
  const expected={"00":[54,0,0,false,false],"10":[34,15,5,true,false],"01":[29,5,20,false,true],"11":[22,18,14,true,true]};
  ensure(unique(c.choice_filter_combinations.map(r=>r.combination_id))&&c.choice_filter_combinations.every(r=>{const e=expected[r.combination_id];return e&&r.sample_count===54&&r.selected_count===e[0]&&r.excluded_known_count===e[1]&&r.unknown_count===e[2]&&r.budget_enabled===e[3]&&r.korean_menu_enabled===e[4]&&r.budget_krw===(e[3]?20000:null)}),"choice combinations");
  return p;
}
export async function loadInternalReview(bytes,{mode,expectedSha256}={}){
  ensure(mode==="team_internal_review"&&expectedSha256===REVIEW_SHA256,"explicit reviewed trust required");
  ensure(bytes instanceof Uint8Array&&bytes.byteLength>0&&bytes.byteLength<1000000,"byte input");
  // Copy before awaiting hash to prevent mutation between verification and parsing.
  const raw=new Uint8Array(bytes);
  const hash=Array.from(new Uint8Array(await globalThis.crypto.subtle.digest("SHA-256",raw)),x=>x.toString(16).padStart(2,"0")).join("");
  ensure(hash===REVIEW_SHA256,"SHA-256 mismatch");
  const p=validateReviewPayload(JSON.parse(new TextDecoder("utf-8",{fatal:true}).decode(raw)));
  const c=p.charts, byYear=(a,b)=>a.release_year-b.release_year;
  const charts={...c,genre_share_by_year:[...c.genre_share_by_year].sort(byYear).map(r=>({...r,core_genre_base:r.base})),price_distribution:[...c.price_distribution].sort((a,b)=>a.lower_krw_inclusive-b.lower_krw_inclusive),korean_support_by_year:[...c.korean_support_by_year].sort(byYear),choice_funnel:[...c.choice_funnel].sort((a,b)=>a.step-b.step)};
  return freeze({profile:"r18_team_internal_review",reviewOnly:true,synthetic:false,runtime_ready:false,publication_approved:false,digest:hash,rows:[...c.release_candidates].sort(byYear).map(r=>({...r,year:r.release_year})),review:{...p,charts}});
}
