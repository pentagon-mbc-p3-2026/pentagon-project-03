"""Read-only checks for the approved PENTAGON V1.0 snapshot."""
import csv, hashlib, io, json, sys, zipfile
from collections import Counter
from pathlib import Path

V1 = "4cf17dede612288c6c35b5372e24fbe083ea725d1be04ea22ee78751914567d5"

def require(ok, message):
    if not ok:
        raise ValueError(message)

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def check_detail(rows):
    ids = set()
    for r in rows:
        key = r['app_id']
        require(key.isascii() and key.isdigit() and int(key)>0 and key not in ids, 'ID 오류 '+key)
        ids.add(key)
        require(r['is_free'] in ('true','false',''), '무료 여부 '+key)
        if r['price_current']:
            require(r['price_region']=='KR' and r['currency']=='KRW' and int(r['price_current'])>=0, '가격 '+key)
        n,p,m,v = [r[x] for x in ('total_reviews','positive_reviews','negative_reviews','positive_rate')]
        if not n:
            require(not (p or m or v), '미수집 리뷰 '+key)
        else:
            require(min(int(p),int(m))>=0 and int(n)==int(p)+int(m), '리뷰 합계 '+key)
            require(float(v)==round(int(p)/int(n),6) if int(n) else not v, '긍정률 '+key)

def audit(path):
    with zipfile.ZipFile(path) as z:
        m=json.loads(z.read('manifest.json'))
        require(m['version']=='1.0' and m['standards_approved'] and not m['publication_approved'],'버전 및 승인 범위')
        require(len(z.namelist())==len(set(z.namelist())) and set(z.namelist())==set(m['sha256'])|{'manifest.json'},'파일 목록')
        for f,h in m['sha256'].items():
            require(hashlib.sha256(z.read(f)).hexdigest()==h, '변경된 파일 '+f)
        def read(name):
            return csv.DictReader(io.StringIO(z.read('data/'+name+'.csv').decode('utf-8-sig')))
        rows=list(read('detail32'))
        cols=[r['source_column'] for r in read('contract32')]
        require(len(cols)==32 and list(rows[0])==cols,'공통 열')
        check_detail(rows)
        for r,j in zip(rows,json.loads(z.read('web/detail32.json')),strict=True):
            require(set(j)==set(cols),'JSON 열')
            for k,v in j.items():
                val=json.loads(r[k]) if isinstance(v,list) else r[k]
                expected='' if v is None else str(v).lower() if isinstance(v,bool) else v if isinstance(v,list) else str(v)
                require(val==expected, 'CSV/JSON '+r['app_id']+' '+k)
        counts=Counter()
        ids=set()
        for r in read('candidate_index'):
            i=r['app_id']
            require(i.isdigit() and i not in ids,'후보 ID '+i)
            ids.add(i)
            counts[r['release_year'],r['supply_status']]+=1
        years=list(read('annual'))
        require(len(years)==10 and {int(y['release_year']) for y in years}==set(range(2017,2027)), '연도')
        for y in years:
            year=y['release_year']
            require((year=='2026')==(y['partial_year']=='true'),'부분연도')
            numbers=[counts[year,k] for k in ('crosschecked_sample','early_access_separate','dlc_excluded','type_hold')]
            require(sum(numbers)==int(y['candidate_count']) and all(counts[year,k]==int(y[k]) for k in ('crosschecked_sample','early_access_separate','dlc_excluded','type_hold')),year+' 집계')
        require(len(ids)==sum(int(y['candidate_count']) for y in years),'전체 후보')
        require(digest(path)==V1,'검증된 V1.0과 해시가 다름. 버전 확인 필요')
        return dict(version='1.0',sha256=V1,candidate_count=len(ids),detail_count=len(rows),
                    game_rows=sum(r['game_type']=='game' for r in rows),
                    missing_year=sum(not r['release_year'] for r in rows),
                    unknown_free=sum(not r['is_free'] for r in rows),
                    missing_reviews=sum(not r['total_reviews'] for r in rows),
                    zero_reviews=sum(r['total_reviews']=='0' for r in rows),
                    rated=sum(bool(r['positive_rate']) for r in rows),
                    publication_approved=False)

if __name__=='__main__':
    if len(sys.argv)!=2:
        sys.exit('python scripts/validate_data.py V1.zip')
    print(json.dumps(audit(sys.argv[1]),indent=2))
