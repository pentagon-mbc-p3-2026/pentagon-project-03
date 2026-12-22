"""H-021 integration candidate. Runs original chapters in an isolated staging directory.
Do not distribute QA results as published data. Requires Python >=3.10, pandas; all chapters also need Plotly.
"""
import argparse,csv,hashlib,io,json,os,subprocess,sys,tempfile,zipfile
from pathlib import Path
START='5ca767559c892240226805142670eb5e58b968dc6a18cac3e6b2ae8f3ffba2e2'
V1='4cf17dede612288c6c35b5372e24fbe083ea725d1be04ea22ee78751914567d5'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def build(start,v1,dest,chapters=('ch1','ch2','ch3','ch4','ch5'),inject=False):
    start,v1,dest=map(Path,(start,v1,dest))
    if dest.exists(): raise FileExistsError(dest)
    if sha(start)!=START or sha(v1)!=V1: raise ValueError('Unapproved inputs')
    if not chapters or len(set(chapters))!=len(chapters) or any(c not in ('ch1','ch2','ch3','ch4','ch5') for c in chapters): raise ValueError('Invalid chapters')
    dest.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(v1) as z:
        rows=[r for r in csv.DictReader(io.StringIO(z.read('data/detail32.csv').decode('utf-8-sig'))) if r['game_type']=='game']
        src={r['app_id']:r for r in json.loads(z.read('web/detail32.json')) if r['game_type']=='game'}
    if len(rows)!=84 or len(src)!=84 or {r['app_id'] for r in rows}!=set(src): raise ValueError('Unexpected sample')
    with tempfile.TemporaryDirectory(dir=dest.parent,prefix='.build_') as t:
        work=Path(t)/'work'; (work/'analysis').mkdir(parents=True);(work/'raw').mkdir()
        with zipfile.ZipFile(start) as z:
            for n in z.namelist():
                if '/analysis/' in n and n.endswith('.py'): (work/'analysis'/Path(n).name).write_bytes(z.read(n))
        with (work/'raw'/'steam_sample.csv').open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader();w.writerows(rows)
        ch=work/'analysis/ch5_choice.py'; code=ch.read_text(encoding='utf-8')
        old='df["price_current"].where(~df["is_free"], 0)'
        if code.count(old)!=1: raise ValueError('Unexpected starter version')
        code=code.replace(old,'df["price_current"].mask(df["is_free"].eq(True).fillna(False), 0)').replace('df = load()','df = load()\ndf["app_id"] = df["app_id"].astype(str)').replace('["name", "price", "korean"]','["app_id", "name", "price", "korean"]')
        if inject: code+='\nraise RuntimeError("Test failure after output write")\n'
        ch.write_text(code,encoding='utf-8')
        staging=Path(t)/'validated';staging.mkdir()
        for name in chapters:
            files=list((work/'analysis').glob(name+'_*.py'))
            if len(files)!=1: raise ValueError('Unexpected module '+name)
            r=subprocess.run([sys.executable,str(files[0])],cwd=work,capture_output=True,text=True,env={**os.environ,'PYTHONUTF8':'1'})
            if r.returncode: raise RuntimeError(name+' failed; no result directory created: '+r.stderr[-500:])
            path=work/'docs/data'/f'{name}.json'
            page=json.loads(path.read_text(encoding='utf-8'))
            if not all(k in page for k in ('title','text','source')): raise ValueError('Missing fields')
            if name != 'ch5' and not page.get('figure',{}).get('data'): raise ValueError('Missing chart data '+name)
            if name=='ch5':
                g=page['games']; expected={k:(0 if v['is_free'] is True else v['price_current'], '미확인' if v['korean_interface'] is None else '지원' if v['korean_interface'] else '미지원') for k,v in src.items()}
                actual={v['app_id']:(v['price'],v['korean']) for v in g}
                if len(g)!=84 or actual!=expected: raise ValueError('ch5 source comparison failed')
            page.update(source='V1.0 내부 상세 본편 표본 84건; 승인 모집단 아님',scope='internal_qa_only',publication_approved=False)
            (staging/f'{name}.json').write_text(json.dumps(page,ensure_ascii=False,allow_nan=False,indent=2),encoding='utf-8')
        manifest={'chapters':list(chapters),'game_rows':84,'source_sha256':V1,'starter_sha256':START,'scope':'internal_qa_only','publication_approved':False,'files':{p.name:sha(p) for p in staging.glob('*.json')}}
        (staging/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
        if dest.exists(): raise FileExistsError(dest)
        staging.rename(dest)
    return manifest
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('starter');p.add_argument('v1');p.add_argument('dest');p.add_argument('--chapters',nargs='+',default=['ch1','ch2','ch3','ch4','ch5'])
    a=p.parse_args()
    try: print(json.dumps(build(a.starter,a.v1,a.dest,tuple(a.chapters)),ensure_ascii=False,indent=2))
    except Exception as e: print('FAIL:',e,file=sys.stderr);sys.exit(1)
