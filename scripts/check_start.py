"""Build a fresh temporary test copy. Only run the pinned, inspected starter."""
import json, subprocess, sys, tempfile, zipfile, os
from pathlib import Path
from validate_data import audit, digest, require

def build(data, starter):
    stats=audit(data)
    require(digest(starter)=='5ca767559c892240226805142670eb5e58b968dc6a18cac3e6b2ae8f3ffba2e2','12월 15일 시작코드 원본 확인 필요')
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        with zipfile.ZipFile(starter) as z:
            for name in z.namelist():
                if '/analysis/' in name and name.endswith('.py'):
                    (root/Path(name).name).write_bytes(z.read(name))
        with zipfile.ZipFile(data) as z:
            (root/'detail.csv').write_bytes(z.read('data/detail32.csv'))
        common=root/'common.py'
        src=common.read_text(encoding='utf8').replace('ROOT = Path(__file__).resolve().parent.parent','ROOT = Path(__file__).resolve().parent')
        src=src.replace('return pd.read_csv(RAW).drop_duplicates("app_id")',
            """df = pd.read_csv(ROOT / "detail.csv", dtype={"app_id":str})
    return df.loc[df["game_type"] == "game"].copy()""")
        common.write_text(src,encoding='utf8')
        ch=root/'ch5_choice.py'
        ch.write_text(ch.read_text(encoding='utf8').replace('df["price_current"].where(~df["is_free"], 0)','df["price_current"].mask(df["is_free"].eq(True).fillna(False), 0)').replace('["name", "price", "korean"]','["app_id", "name", "price", "korean"]'),encoding='utf8')
        for n in range(1,6):
            file,=root.glob(f'ch{n}_*.py')
            subprocess.run([sys.executable,str(file)],cwd=root,env={**os.environ,'PYTHONUTF8':'1'},check=True,stdout=subprocess.DEVNULL)
            page=json.loads((root/'docs/data'/f'ch{n}.json').read_text(encoding='utf8'))
            require(page.get('games' if n==5 else 'figure'),file.name)
            print(file.name,'JSON OK')
        games={r['app_id']:r['price'] for r in page['games']}
        with zipfile.ZipFile(data) as z:
            source=json.loads(z.read('web/detail32.json'))
        expected={r['app_id']:0 if r['is_free'] is True else r['price_current'] for r in source if r['game_type']=='game'}
        require(len(page['games'])==len(games)==stats['game_rows'] and games==expected,'선택용 가격 불일치')
        print('PASS | 5장 가격 대조',len(games),'| 가격 미확인',sum(x is None for x in games.values()))
        print('임시 검수 종료. 원본 변경 없음. 결과는 기사·배포용이 아닙니다.')

if __name__=='__main__':
    if len(sys.argv)!=3:
        sys.exit('python scripts/check_start.py V1.zip START.zip')
    build(*sys.argv[1:])
