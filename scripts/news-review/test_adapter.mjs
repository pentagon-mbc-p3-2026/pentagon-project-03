import assert from "node:assert/strict";
import fs from "node:fs";
import {loadInternalReview,validateReviewPayload,REVIEW_SHA256,COUNTS} from "./review_adapter.mjs";
const path=process.argv[2];if(!path)throw Error("Usage: node test_adapter.mjs R18_INTERNAL_REVIEW.json");
const bytes=fs.readFileSync(path),p=JSON.parse(bytes);
const opt={mode:"team_internal_review",expectedSha256:REVIEW_SHA256};
const m=await loadInternalReview(bytes,opt),c=m.review.charts;
const tests=[];
function pass(name,fn){fn();tests.push({test:name,result:"PASS"})}
async function reject(name,fn){await assert.rejects(fn,/R18 review blocked/);tests.push({test:name,result:"PASS_EXPECTED_REJECTION"})}
pass("9 arrays / 160 rows / exact pinned digest",()=>{assert.equal(Object.keys(c).length,9);assert.equal(Object.values(c).flat().length,160);assert.equal(m.digest,REVIEW_SHA256)});
pass("C01: annual candidates + field alias",()=>{assert.equal(m.rows.reduce((n,r)=>n+r.candidate_count,0),136575);assert.equal(m.rows[0].year,2017);assert.equal(m.rows[0].candidate_count,5888);assert.equal(m.rows[1].candidate_count,7406)});
pass("C02: 2018 denominator alias",()=>{assert.equal(c.genre_share_by_year.filter(r=>r.release_year===2018).length,10);assert(c.genre_share_by_year.filter(r=>r.release_year===2018).every(r=>r.core_genre_base===7256));assert(c.genre_share_by_year.filter(r=>r.release_year===2017).every(r=>r.core_genre_base===5695))});
pass("C03: price lower boundary + count",()=>{assert.equal(c.price_distribution[0].lower_krw_inclusive,1);assert.equal(c.price_distribution.reduce((n,r)=>n+r.game_count,0),35)});
pass("C04: 3 DLC cost examples",()=>{assert.equal(c.dlc_cost_comparison.length,3);assert(c.dlc_cost_comparison.every(r=>r.base_krw+r.additional_krw===r.first_krw))});
pass("C05: features 54",()=>{assert(c.korean_support_by_feature.every(r=>r.supported_count+r.unsupported_count+r.unknown_count===54))});
pass("C06: HF 10 rates",()=>{assert.equal(c.korean_support_by_year.length,10);assert(c.korean_support_by_year.every(r=>Math.abs(r.korean_support_rate-r.korean_supported_count/r.language_known_count)<1e-12))});
pass("C07: review plot 17 / null 3",()=>{assert.equal(c.review_comparison.filter(r=>r.plotted).length,17);assert.equal(c.review_comparison.filter(r=>r.positive_rate===null).length,3)});
pass("C08: four combinations",()=>{for(const [id,vals] of Object.entries({"00":[54,0,0],"10":[34,15,5],"01":[29,5,20],"11":[22,18,14]})){const r=c.choice_filter_combinations.find(r=>r.combination_id===id);assert.deepEqual([r.selected_count,r.excluded_known_count,r.unknown_count],vals)}});
pass("No publication/runtime promotion; model immutable",()=>{assert.equal(m.runtime_ready,false);assert.equal(m.publication_approved,false);assert.equal(m.reviewOnly,true);assert.throws(()=>{m.review.charts.release_candidates[0].candidate_count=0},TypeError)});
await reject("Explicit review opt-in missing",()=>loadInternalReview(bytes,{}));
await reject("Wrong trusted digest",()=>loadInternalReview(bytes,{...opt,expectedSha256:"0".repeat(64)}));
const bad=Buffer.from(bytes);bad[10]^=1;await reject("One byte mutation",()=>loadInternalReview(bad,opt));
await reject("Truncated bytes",()=>loadInternalReview(bytes.subarray(0,bytes.length-5),opt));
await reject("JSON duplicate appended key changes trusted hash",()=>loadInternalReview(Buffer.from(bytes.toString().trim().slice(0,-1)+',"scope":"synthetic_dev"}'),opt));
for(const [name,mut] of Object.entries({
 "synthetic profile":x=>x.scope="synthetic_dev",
 "runtime escalation":x=>x.runtime_ready=true,
 "publication escalation":x=>x.publication_approved=true,
 "missing array":x=>delete x.charts.review_comparison,
 "duplicate year":x=>x.charts.release_candidates[1].release_year=2017,
 "wrong genre denom":x=>x.charts.genre_share_by_year.find(r=>r.release_year===2018).base++,
 "price zero included":x=>x.charts.price_distribution[0].lower_krw_inclusive=0,
 "DLC arithmetic":x=>x.charts.dlc_cost_comparison[0].first_krw++,
 "HF numerator":x=>x.charts.korean_support_by_year[0].korean_supported_count++,
 "review zero becomes zero ratio":x=>x.charts.review_comparison.find(r=>r.total_reviews===0).positive_rate=0,
 "wrong funnel key":x=>x.charts.choice_funnel[2].step_key="korean_menu",
 "wrong choice count":x=>x.charts.choice_filter_combinations.find(r=>r.combination_id==="11").unknown_count=13
})){const q=structuredClone(p);mut(q);assert.throws(()=>validateReviewPayload(q),/R18 review blocked/);tests.push({test:name,result:"PASS_EXPECTED_REJECTION"})}
console.log(JSON.stringify({tests,passed:tests.length,chart_tests:8,negative:tests.filter(t=>t.result==="PASS_EXPECTED_REJECTION").length,actual_browser_QA:0,operational_runtime:false},null,2));
