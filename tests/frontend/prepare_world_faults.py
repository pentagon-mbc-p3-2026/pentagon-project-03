"""Generate isolated supplemental-fixture failure scenarios; no worktree data mutation."""
import argparse,json
from pathlib import Path
from prepare_preview import ROOT,copy_app,write_new,sha
parser=argparse.ArgumentParser()
parser.add_argument("run",type=Path)
run=parser.parse_args().run.resolve()
base=(ROOT.parent/"reference_packages/validation/DEV07_08_20261221/fe-preview").resolve()
assert run.parent==base and (run/"site").is_dir()
data=run/"site/data"
manifest=(data/"manifest.json").read_bytes()
m=json.loads(manifest)
payload=(data/m["chart_data_path"]).read_bytes()
assert sha(payload)==m["chart_data_sha256"]
for name in ("extra-hash","extra-missing"):
    d=run/"site/test-scenarios"/name
    copy_app(d)
    write_new(d/"data/manifest.json",manifest)
    write_new(d/"data"/m["chart_data_path"],payload)
    fm=json.loads((d/"data/fe-dev0702/manifest.json").read_bytes())
    fp=d/"data/fe-dev0702"/fm["fixture_path"]
    assert fp.resolve().is_relative_to(d.resolve()) and sha(fp.read_bytes())==fm["fixture_sha256"]
    if name=="extra-hash":
        fp.write_bytes(fp.read_bytes()+b" ")
    else:
        fp.unlink()
print("PASS supplemental fault scenarios generated")
