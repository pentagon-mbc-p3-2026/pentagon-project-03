// Unit inputs only. No BE run, preview snapshot or integration result is produced.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
import {adaptV2,loadSnapshot} from "../../frontend/compat/snapshot.js";
import {validateV2Manifest} from "../../frontend/compat/synthetic-v2.js";
import {combination} from "../../frontend/js/world-model.js";
const sample=JSON.parse(readFileSync("frontend/fixtures/data_world.synthetic.json")).charts;
const sha256="a".repeat(64);
const m={manifest_version:1,schema_version:2,data_kind:"synthetic",scope:"synthetic_dev",
  generated_on_kst:"2026-12-21",publication_approved:false,analytics_zip_sha256:null,
  source_integrated_sha256:null,chart_data_sha256:sha256,chart_data_path:sha256+"/chart_data.json"};
const windows=Object.fromEntries(["release","price_and_feature_and_choice","language_trend","reviews",
  "choice","genre_share","dlc_cost"].map(k=>[k,{test:"synthetic unit input"}]));
const trust={sha256,windows};
const year={release_year:2026,partial_year:true};
const p={project:"PENTAGON",schema_version:2,scope:m.scope,generated_on_kst:m.generated_on_kst,
  contract_status:"REVIEW_REQUIRED",publication_approved:false,
  web_source:{name:"synthetic fixture",sha256:null},source_windows:structuredClone(windows),
  source_versions:{integrated_zip_sha256:null,analytics_zip_sha256:null,analytics_schema_version:null,
    analytics_chart_json_sha256:null,web_source_role:"synthetic fixture only"},
  charts:{...sample,release_candidates:[{...year,candidate_count:0}],
    genre_share_by_year:["a","b"].map(genre=>({...year,genre,base:2,app_count:2,weighted_share:0.5})),
    dlc_cost_comparison:[{...sample.dlc_cost_comparison[0],dlc_name:"unit",cycle:"once",condition:"unit",evidence_id:"test"}],
    korean_support_by_year:sample.korean_support_by_year.filter(r=>r.language_known_count>0),
    choice_funnel:sample.choice_funnel.toReversed()}};
const before=structuredClone(p);
const result=adaptV2(p,m,trust);
assert.deepEqual(before,p);
assert.equal(result.rows[0].year,2026);
assert.equal(result.rows[0].candidate_count,0);
const genre=result.fixture.charts.genre_share_by_year[0];
assert.equal(genre.core_genre_base,2);
assert.equal(genre.app_count,2);
assert.equal(genre.weighted_count,undefined);
assert.equal(result.fixture.charts.choice_funnel[0].step,1);
for(const [b,k,n] of [[false,false,13],[true,false,8],[false,true,7],[true,true,5]])
  assert.equal(combination(result.fixture,b,k).selected_count,n);
assert(result.fixture.charts.review_comparison.some(r=>r.positive_rate===null));
assert(result.fixture.charts.review_comparison.some(r=>r.positive_rate===0));
let blocked=0;
for(const change of [{manifest_version:2},{schema_version:999},{schema_version:"2"},{schema_version:true},{schema_version:1},
  {data_kind:"team_internal"},{scope:"team_internal"},{publication_approved:true},{chart_data_sha256:"b".repeat(64)},
  {source_integrated_sha256:sha256},{chart_data_path:"../chart_data.json"},{generated_on_kst:"2026-02-30"}]){
  assert.throws(()=>validateV2Manifest({...m,...change},sha256),/합성 v2/);blocked++;
}
for(const mutate of [
  q=>q.schema_version=3,q=>q.project="OTHER",q=>q.scope="team_internal",q=>q.publication_approved=true,
  q=>q.source_versions.integrated_zip_sha256=sha256,q=>delete q.source_windows.reviews,
  q=>q.generated_on_kst="2026-12-20",q=>delete q.charts.price_distribution,
  q=>q.charts.release_candidates[0].candidate_count=false,q=>delete q.charts.release_candidates[0].partial_year,
  q=>q.charts.genre_share_by_year[0].base="2",q=>q.charts.genre_share_by_year[0].weighted_share=NaN,
  q=>q.charts.genre_share_by_year[0].genre="b",q=>q.charts.price_distribution[0].game_count=-1,
  q=>q.charts.dlc_cost_comparison[0].product_id=1,q=>q.charts.dlc_cost_comparison[0].first_krw++,
  q=>q.charts.korean_support_by_feature[0].unknown_count++,q=>q.charts.korean_support_by_year[0].language_known_count=0,
  q=>q.charts.review_comparison.find(r=>!r.plotted).positive_rate=0,
  q=>q.charts.review_comparison[0].total_reviews=Infinity,q=>q.charts.choice_funnel[0].selected_count++,
  q=>q.charts.choice_filter_combinations[0].budget_enabled=0,q=>delete q.charts.choice_filter_combinations[0].budget_krw,
  q=>q.charts.choice_filter_combinations[1].budget_krw=30000,q=>q.charts.choice_filter_combinations.pop(),
  q=>{const x=q.charts.choice_filter_combinations[3];x.excluded_known_count++;x.unknown_count--;}
]){
  const copy=structuredClone(p);mutate(copy);
  assert.throws(()=>adaptV2(copy,m,trust),/합성 v2/);blocked++;
}
globalThis.window={isSecureContext:true};
globalThis.location=new URL("http://127.0.0.1:8080/");
const calls=[];
let raw=JSON.stringify(m);
const trusted=()=>({...trust,manifestHash:createHash('sha256').update(raw).digest('hex')});
const body=readFileSync("frontend/fixtures/release_candidates.synthetic.json");
globalThis.fetch=async(url,opts)=>{
  assert.equal(opts.redirect,"error");assert.equal(opts.cache,"no-store");calls.push(url.pathname);
  return new ResponseStub(url,url.pathname.endsWith("manifest.json")?Buffer.from(raw):body);
};
class ResponseStub {
  constructor(url,data){this.url=url.href;this.ok=true;this.data=data}
  async arrayBuffer(){return Uint8Array.from(this.data).buffer}
}
await assert.rejects(loadSnapshot(2),/인계/);
await assert.rejects(loadSnapshot(999,trust),/version/);
await assert.rejects(loadSnapshot("2",trust),/version/);
globalThis.location=new URL("https://example.invalid/");
await assert.rejects(loadSnapshot(2,trusted()),/로컬/);
assert.equal(calls.length,0);
globalThis.location=new URL("http://127.0.0.1:8080/");
raw='{"scope":"duplicate",'+raw.slice(1);
await assert.rejects(loadSnapshot(2,trusted()),/중복/);
raw=JSON.stringify(m);
await assert.rejects(loadSnapshot(2,trusted()),/SHA-256/);
const hash=createHash("sha256").update(body).digest("hex");
const valid={...m,chart_data_sha256:hash,chart_data_path:hash+"/chart_data.json"};
raw=JSON.stringify(valid);
await assert.rejects(loadSnapshot(2,{...trusted(),sha256:hash}),/payload profile/);
raw=JSON.stringify({...valid,schema_version:1});
await assert.rejects(loadSnapshot(2,trusted()),/manifest profile/);
assert.equal(calls.length,6);
assert.equal((await loadSnapshot(1)).rows.length,10);
console.log({unit:"PASS",invalidStructuresBlocked:blocked,loaderRejections:8,v1Rows:10,g3:"NOT RUN"});
