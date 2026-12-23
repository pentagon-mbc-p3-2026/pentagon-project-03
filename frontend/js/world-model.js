// DEV-07-02: FE-only synthetic fixture validation. Not a production schema.
export const IDS = ["genre_share_by_year","price_distribution","dlc_cost_comparison","korean_support_by_feature","korean_support_by_year","review_comparison","choice_funnel","choice_filter_combinations"];
const fail = msg => { throw new Error("FE 합성 Fixture: "+msg); };
const ok = (v,msg) => { if(!v) fail(msg); };
const int = x => Number.isSafeInteger(x)&&x>=0;
const num = x => typeof x==="number"&&Number.isFinite(x)&&x>=0;
const count = (r,...keys) => keys.every(k=>int(r[k]));
const equal = (a,b) => Math.abs(a-b)<=1e-8;
const year = r => int(r.release_year)&&r.release_year>=2017&&r.release_year<=2026&&r.partial_year===(r.release_year===2026);
const keys = (a,k) => new Set(a.map(k)).size===a.length;
const obj = x => x!==null&&typeof x==="object"&&!Array.isArray(x);
const rows = (p,k,n) => {const a=p.charts[k];ok(Array.isArray(a)&&a.length===n&&a.every(obj),k+" 행 구조");return a;};
export const pct = v => v===null?"미산출":(v*100).toFixed(1)+"%";
export const won = v => v===null?"가격 미확인":v.toLocaleString("ko-KR")+"원";
export const tri = v => v===null?"미확인":v===true?"예":"아니오";
export function validateWorldManifest(m) {
  ok(obj(m)&&m.manifest_version===1&&m.fixture_version===1&&m.fixture_id==="DEV07-02-FE-SYNTHETIC"&&m.scope==="synthetic_dev"&&m.data_kind==="synthetic"&&m.publication_approved===false&&m.generated_on_kst==="2026-12-21","manifest 승인·버전");
  ok(typeof m.fixture_sha256==="string"&&/^[a-f0-9]{64}$/.test(m.fixture_sha256)&&m.fixture_path===m.fixture_sha256+"/charts.synthetic.json","manifest 경로/해시");
  return m;
}
export function validateWorld(p) {
  ok(obj(p)&&p.fixture_version===1&&p.fixture_id==="DEV07-02-FE-SYNTHETIC"&&p.project==="PENTAGON"&&p.scope==="synthetic_dev"&&p.publication_approved===false&&p.generated_on_kst==="2026-12-21"&&obj(p.charts)&&Object.keys(p.charts).length===IDS.length&&IDS.every(k=>k in p.charts),"버전 또는 범위");
  const g=rows(p,IDS[0],100);
  ok(keys(g,r=>r.release_year+"|"+r.genre),"장르 키");
  for(let y=2017;y<=2026;y++){
    const a=g.filter(r=>r.release_year===y);ok(a.length===10&&a.every(r=>year(r)&&/^장르 [A-J]$/.test(r.genre)&&int(r.core_genre_base)&&r.core_genre_base>0&&num(r.weighted_count)&&num(r.weighted_share)&&r.weighted_share<=1&&r.core_genre_base===a[0].core_genre_base&&equal(r.weighted_share,r.weighted_count/r.core_genre_base)),"장르 분모/비중");
    ok(equal(a.reduce((s,r)=>s+r.weighted_share,0),1)&&equal(a.reduce((s,r)=>s+r.weighted_count,0),a[0].core_genre_base),"장르 1/k 합계");
  }
  const price=rows(p,IDS[1],7),m=p.metadata?.price;
  ok(obj(m)&&m.region==="KR"&&m.currency==="KRW"&&m.observation==="2026-12-21"&&count(m,"positive_sample_count","zero_price_count","unknown_price_count")&&keys(price,r=>r.bin_id),"가격 관측");
  ok(price.every((r,i)=>count(r,"bin_id","lower_krw_inclusive","upper_krw_exclusive","game_count")&&r.bin_id===i+1&&r.lower_krw_inclusive===i*10000&&r.upper_krw_exclusive===(i+1)*10000&&typeof r.bin_label_10000_krw==="string")&&price.reduce((s,r)=>s+r.game_count,0)===m.positive_sample_count,"가격 구간");
  ok(Array.isArray(m.free_status_examples)&&m.free_status_examples.length===3&&m.free_status_examples.every(r=>(r.is_free===null||typeof r.is_free==="boolean")&&(r.price_krw===null||int(r.price_krw))),"가격/무료 tri-state");
  const cost=rows(p,IDS[2],3);
  ok(keys(cost,r=>r.route_id)&&cost.every(r=>/^SYN-ROUTE-[A-C]$/.test(r.route_id)&&typeof r.app_id==="string"&&/^99000000000[1-3]$/.test(r.app_id)&&typeof r.product_id==="string"&&/^99000000001[1-3]$/.test(r.product_id)&&/^합성 사례 [A-C]$/.test(r.game_name)&&r.region==="KR"&&r.currency==="KRW"&&r.recurring===false&&r.observed_at==="2026-12-21"&&count(r,"base_krw","additional_krw","first_krw")&&r.base_krw+r.additional_krw===r.first_krw),"비용 경로");
  const k=rows(p,IDS[3],3);
  ok(keys(k,r=>r.feature)&&k.every(r=>["korean_interface","korean_subtitles","korean_audio"].includes(r.feature)&&count(r,"supported_count","unsupported_count","unknown_count","sample_count")&&r.sample_count===k[0].sample_count&&r.supported_count+r.unsupported_count+r.unknown_count===r.sample_count),"언어 유형 분모");
  const ky=rows(p,IDS[4],10);
  ok(keys(ky,r=>r.release_year)&&ky.every(r=>year(r)&&count(r,"eligible_app_count","language_known_count","korean_supported_count","language_unknown_count")&&r.language_known_count+r.language_unknown_count===r.eligible_app_count&&r.korean_supported_count<=r.language_known_count&&(r.language_known_count===0?r.korean_support_rate===null:num(r.korean_support_rate)&&equal(r.korean_support_rate,r.korean_supported_count/r.language_known_count))),"연도별 언어 분모/비율");
  const rev=rows(p,IDS[5],6);
  ok(keys(rev,r=>r.app_id)&&rev.every(r=>typeof r.app_id==="string"&&/^99000000010[1-6]$/.test(r.app_id)&&/^합성 리뷰 [A-F]$/.test(r.game_name)&&r.review_scope==="SYNTHETIC_A20_STYLE"&&r.observed_at_kst==="2026-12-21T10:00:00+09:00"&&count(r,"total_reviews","positive_reviews","negative_reviews")&&r.total_reviews===r.positive_reviews+r.negative_reviews&&r.plotted===(r.total_reviews>0)&&(r.total_reviews===0?r.positive_rate===null&&r.chart_order===null:num(r.positive_rate)&&equal(r.positive_rate,r.positive_reviews/r.total_reviews)&&int(r.chart_order))),"리뷰 분모/표시");
  const f=rows(p,IDS[6],3);
  ok(f.every((r,i)=>r.step===i+1&&r.step_key===["base","budget","korean_menu"][i]&&count(r,"input_count","selected_count","excluded_known_count","unknown_count")&&r.input_count===r.selected_count+r.excluded_known_count+r.unknown_count&&(i===0?r.input_count===r.selected_count:r.input_count===f[i-1].selected_count)),"퍼널 단계");
  const c=rows(p,IDS[7],4);
  ok(keys(c,r=>r.combination_id)&&c.every(r=>["00","10","01","11"].includes(r.combination_id)&&r.budget_enabled===(r.combination_id[0]==="1")&&r.korean_menu_enabled===(r.combination_id[1]==="1")&&r.budget_krw===(r.budget_enabled?20000:null)&&count(r,"sample_count","selected_count","excluded_known_count","unknown_count")&&r.sample_count===f[0].input_count&&r.sample_count===r.selected_count+r.excluded_known_count+r.unknown_count),"4조합");
  const lookup=id=>c.find(r=>r.combination_id===id);
  ok(lookup("00").selected_count===f[0].selected_count&&lookup("10").selected_count===f[1].selected_count&&lookup("11").selected_count===f[2].selected_count&&lookup("11").excluded_known_count===f[1].excluded_known_count+f[2].excluded_known_count&&lookup("11").unknown_count===f[1].unknown_count+f[2].unknown_count,"퍼널·조합 일치");
  return p;
}
export function selectYear(rows,value){return value==="all"?rows:rows.filter(r=>r.release_year===Number(value));}
export function combination(p,budget,menu){return p.charts.choice_filter_combinations.find(r=>r.combination_id===String(Number(budget))+String(Number(menu)));}
