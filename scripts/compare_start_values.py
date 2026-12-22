"""Reconcile all five internal QA chapters with source CSV, not market statistics."""
import argparse,base64,csv,io,json,math,struct,zipfile
from collections import Counter
from pathlib import Path
from check_start_atomic import V1,sha

def arr(v):
    if isinstance(v,list): return v
    types={'i1':'b','u1':'B','i2':'h','u2':'H','i4':'i','u4':'I','f4':'f','f8':'d'}
    if not isinstance(v,dict) or v.get('dtype') not in types: raise ValueError('Unsupported array')
    raw=base64.b64decode(v['bdata'],validate=True)
    return [a[0] for a in struct.iter_unpack('<'+types[v['dtype']],raw)]
def require(ok,label):
    if not ok: raise ValueError(label)
def compare(v1,folder):
    require(sha(v1)==V1,'Source version mismatch')
    with zipfile.ZipFile(v1) as z:
        rs=[r for r in csv.DictReader(io.StringIO(z.read('data/detail32.csv').decode('utf-8-sig'))) if r['game_type']=='game']
    folder=Path(folder); man=json.loads((folder/'manifest.json').read_text(encoding='utf8'))
    require(set(man['chapters'])=={'ch1','ch2','ch3','ch4','ch5'} and man['source_sha256']==V1 and man['publication_approved'] is False,'Manifest scope mismatch')
    pages={}
    for n in range(1,6):
        p=folder/f'ch{n}.json';require(sha(p)==man['files'][p.name],'Output hash mismatch')
        pages[n]=json.loads(p.read_text(encoding='utf8'))
        require(pages[n]['publication_approved'] is False,'Unexpected publication flag')
    def xy(n):
        t,=pages[n]['figure']['data'];x,y=arr(t['x']),arr(t['y']);require(len(x)==len(y),'Coordinate length');return list(zip(x,y))
    yearly=Counter(int(r['release_year']) for r in rs if r['release_year'])
    require(dict(xy(1))==yearly and len(xy(1))==len(yearly),'ch1 year count mismatch')
    price=Counter((float(r['price_current']),r['name']) for r in rs if r['price_current'])
    require(Counter(xy(2))==price,'ch2 price/name mismatch')
    support=lambda x:'지원' if x=='true' else '미지원' if x=='false' else '미확인'
    lang=Counter(support(r['korean_interface']) for r in rs)
    require(dict(xy(3))=={k:lang[k] for k in ('지원','미지원','미확인')},'ch3 language count mismatch')
    expected=sorted((int(r['total_reviews']),float(r['positive_rate'])) for r in rs if r['total_reviews'] and int(r['total_reviews'])>0 and r['positive_rate'])
    actual=sorted(xy(4))
    require(len(expected)==len(actual) and all(a[0]==b[0] and math.isclose(a[1],b[1],abs_tol=1e-9) for a,b in zip(actual,expected)),'ch4 review mismatch')
    expected5={r['app_id']:(0 if r['is_free']=='true' else float(r['price_current']) if r['price_current'] else None,support(r['korean_interface'])) for r in rs}
    games=pages[5]['games'];actual5={r['app_id']:(r['price'],r['korean']) for r in games}
    require(len(games)==len(expected5) and actual5==expected5,'ch5 app data mismatch')
    return {'scope':'internal_qa_only','publication_approved':False,'checks':{'ch1_years':len(yearly),'ch2_price_rows':sum(price.values()),'ch3_language_rows':sum(lang.values()),'ch4_review_rows':len(expected),'ch5_app_rows':len(expected5)},'unclassified_year_rows':len(rs)-sum(yearly.values()),'all_five':'PASS'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('v1');p.add_argument('output');a=p.parse_args()
    print(json.dumps(compare(a.v1,a.output),ensure_ascii=False,indent=2))
