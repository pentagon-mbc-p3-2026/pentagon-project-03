"""Create an allowlisted, synthetic-only preview and isolated negative test copies."""
import argparse, hashlib, json, shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
FE = ROOT / "frontend"
ALLOW = ["index.html", "styles/main.css", "js/main.js", "js/data-loader.js", "js/chart-model.js", "js/world-model.js", "js/world-loader.js", "js/world-charts.js", "assets/city-hub-v06.png", "assets/pentagon.ico"]
CITY = "8727f76c733e7d27aa1ab6aaf47bb0724dfd46c2e589fd5682578a6853b8a615"
def sha(b): return hashlib.sha256(b).hexdigest()
def write_new(path, data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("xb") as f: f.write(data)
def encode(value): return (json.dumps(value,ensure_ascii=False,indent=2)+"\n").encode("utf-8")
def copy_app(dest):
    dest.mkdir(parents=True,exist_ok=False)
    for rel in ALLOW:
        source=FE / rel
        assert not source.is_symlink() and source.is_file()
        assert source.resolve().is_relative_to(FE.resolve())
        content=source.read_bytes()
        if rel.endswith("city-hub-v06.png"): assert sha(content)==CITY
        write_new(dest / rel,content)
    # DEV-07-02: independent synthetic FE fixture, never BE/real candidate data.
    fixture=(FE/"fixtures"/"data_world.synthetic.json").read_bytes()
    digest=sha(fixture)
    assert digest=="79c9bceeaeeBA8d07d56dbc31045b10a9b284b92fd6e59b2709a6e2db731c4c9".lower()
    world=json.loads(fixture)
    assert world["fixture_id"]=="DEV07-02-FE-SYNTHETIC" and world["scope"]=="synthetic_dev" and world["publication_approved"] is False
    rel=digest+"/charts.synthetic.json"
    base=dest/"data"/"fe-dev0702"
    write_new(base/rel,fixture)
    write_new(base/"manifest.json",encode({"manifest_version":1,"fixture_version":1,"fixture_id":"DEV07-02-FE-SYNTHETIC","scope":"synthetic_dev","data_kind":"synthetic","publication_approved":False,"generated_on_kst":"2026-12-21","fixture_sha256":digest,"fixture_path":rel}))
def serve_data(dest, bytes_, mode="normal"):
    digest=sha(bytes_)
    m={"manifest_version":1,"data_kind":"synthetic","schema_version":1,"chart_data_sha256":digest,
       "chart_data_path":digest+"/chart_data.json","generated_on_kst":"2026-12-21","scope":"synthetic_dev",
       "analytics_zip_sha256":None,"source_integrated_sha256":None,"publication_approved":False}
    if mode=="path": m["chart_data_path"]="../chart_data.json"
    if mode=="scope": m["scope"]="team_internal"
    if mode!="missing": write_new(dest/"data"/digest/"chart_data.json", bytes_+(b" " if mode=="hash" else b""))
    write_new(dest/"data"/"manifest.json",encode(m))
    return digest
def main():
    p=argparse.ArgumentParser()
    p.add_argument("run",type=Path)
    a=p.parse_args()
    run=a.run.resolve()
    base=(ROOT.parent/"reference_packages"/"validation"/"DEV07_08_20261221"/"fe-preview").resolve()
    assert run.is_relative_to(base) and run.parent==base and run.is_dir() and not run.is_symlink()
    site=run/"site"
    fixture=(FE/"fixtures"/"release_candidates.synthetic.json").read_bytes()
    parsed=json.loads(fixture)
    assert parsed["scope"]=="synthetic_dev" and len(parsed["charts"]["release_candidates"])==10
    copy_app(site)
    digest=serve_data(site, fixture)
    for name in ["hash","missing","path","scope","schema","malformed"]:
        dest=site/"test-scenarios"/name
        copy_app(dest)
        data=fixture
        if name=="schema":
            invalid=json.loads(fixture)
            invalid["charts"]["release_candidates"][2]["candidate_count"]=False
            data=encode(invalid)
        if name=="malformed": data=b"{invalid json"
        serve_data(dest,data,name)
    result={"sha256":digest,"root":str(site),"allowlist":ALLOW,"fixture":"synthetic_dev","test_scenarios":["hash","missing","path","scope","schema","malformed"]}
    write_new(run/"evidence"/"preview-manifest.json",encode(result))
    print(json.dumps(result,ensure_ascii=False))
if __name__=="__main__": main()