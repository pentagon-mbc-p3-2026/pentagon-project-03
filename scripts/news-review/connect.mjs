import {loadInternalReview,REVIEW_SHA256} from './review_adapter.mjs';
export async function readR18({mode,signal}={}) {
 if(mode!=='team_internal_review') throw Error('내부 검수 모드를 확인하세요.');
 const url=new URL('./data/R18_INTERNAL_REVIEW.json',import.meta.url);
 const res=await fetch(url,{signal,cache:'no-store',mode:'same-origin',redirect:'error'});
 if(!res.ok) throw Error('자료를 읽을 수 없습니다. HTTP '+res.status);
 return loadInternalReview(new Uint8Array(await res.arrayBuffer()),{mode,expectedSha256:REVIEW_SHA256});
}
export function selectFilter(model,budget,menu){
 const key=Number(budget).toString()+Number(menu);
 const row=model.review.charts.choice_filter_combinations.find(v=>v.combination_id===key);
 if(!row||row.sample_count!==row.selected_count+row.excluded_known_count+row.unknown_count)throw Error('조건별 합계가 다릅니다.');
 return row;
}
