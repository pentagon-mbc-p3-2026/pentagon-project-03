"""Read-only DEV-08-03 handoff -> isolated FE preview with exact bytes.
Normal site copies only the two approved BE data files; negative cases are
synthetic test copies. No BE source or repository files are written.
"""
import argparse, json
from pathlib import Path
from prepare_preview import ROOT, ALLOW, copy_app, encode, serve_data, sha, write_new

SOURCE_RUN = "DEV08_03_20261221_89e18ca3"
MANIFEST_SHA = "d4d2398d6f515eb1b707d1a06fe2bb329e162686a11a3b54482c3493b140852a"
PAYLOAD_SHA = "88d6226528f8f5814acfe814dd8743ad5697fb74b384166f2a329f58bcf7b869"
REL = PAYLOAD_SHA + "/chart_data.json"
EXPECTED_COUNTS = [10,4,0,15,8,3,16,9,5,12]
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    args=parser.parse_args()
    validation=(ROOT.parent/"reference_packages/validation/DEV07_08_20261221").resolve()
    base=validation/"fe-preview"
    run=args.run.resolve()
    if run.parent != base or not run.is_dir() or args.run.is_symlink():
        raise ValueError("Run must be an existing direct FE preview directory")
    source=validation/"be-output"/SOURCE_RUN/"data"
    mp=source/"manifest.json"; pp=source/REL
    for p in (mp,pp):
        if p.resolve()!=p or not p.is_file(): raise ValueError("Source path not an exact regular file")
    mb=mp.read_bytes(); pb=pp.read_bytes()
    if sha(mb)!=MANIFEST_SHA or sha(pb)!=PAYLOAD_SHA or len(pb)!=1160:
        raise ValueError("Trusted BE source hash/size mismatch; no preview created")
    m=json.loads(mb.decode("utf-8",errors="strict")); payload=json.loads(pb.decode("utf-8",errors="strict"))
    expected={"manifest_version":1,"schema_version":1,"data_kind":"synthetic","scope":"synthetic_dev",
        "publication_approved":False,"analytics_zip_sha256":None,"source_integrated_sha256":None,
        "generated_on_kst":"2026-12-21","chart_data_sha256":PAYLOAD_SHA,"chart_data_path":REL}
    if m!=expected or type(m["manifest_version"]) is not int or type(m["schema_version"]) is not int or m["publication_approved"] is not False:
        raise ValueError("Manifest does not match approved synthetic transport")
    if type(payload["schema_version"]) is not int or payload["schema_version"]!=1 or payload["project"]!="PENTAGON" or payload["scope"]!="synthetic_dev" or payload["generated_on_kst"]!=m["generated_on_kst"] or set(payload["charts"])!={"release_candidates"}:
        raise ValueError("Invalid BE synthetic envelope")
    rows=payload["charts"]["release_candidates"]
    if len(rows)!=10:raise ValueError("Wrong row count")
    for row,year,count in zip(rows,range(2017,2027),EXPECTED_COUNTS):
        if type(row["year"]) is not int or row["year"]!=year or type(row["candidate_count"]) is not int or row["candidate_count"]!=count or row["partial_year"] is not (year==2026):
            raise ValueError("BE handoff row mismatch")
    site=run/"site"
    copy_app(site)
    write_new(site/"data/manifest.json",mb); write_new(site/"data"/REL,pb)
    # Re-read BOTH source and destination after copy, preserving all bytes.
    if sha(mp.read_bytes())!=MANIFEST_SHA or sha(pp.read_bytes())!=PAYLOAD_SHA or sha((site/"data/manifest.json").read_bytes())!=MANIFEST_SHA or sha((site/"data"/REL).read_bytes())!=PAYLOAD_SHA:
        raise ValueError("Post-copy byte verification failed")
    for name in ("hash","missing","path","scope","schema","malformed"):
        dest=site/"test-scenarios"/name
        copy_app(dest)
        data=pb
        if name=="schema":
            invalid=json.loads(pb)
            invalid["charts"]["release_candidates"][2]["candidate_count"]=False
            data=encode(invalid)
        if name=="malformed":data=b"{invalid json"
        serve_data(dest,data,name)
    result={"source_run":SOURCE_RUN,"source":str(source),"root":str(site),
        "manifest_sha256":MANIFEST_SHA,"sha256":PAYLOAD_SHA,"payload_bytes":len(pb),
        "source_and_destination_exact_hash_verified":True,"counts":EXPECTED_COUNTS,
        "data_kind":"synthetic","scope":"synthetic_dev","publication_approved":False,
        "allowlist":ALLOW,"negative_scenarios":["hash","missing","path","scope","schema","malformed"]}
    write_new(run/"evidence/preview-manifest.json",encode(result))
    print(json.dumps(result,ensure_ascii=False))
if __name__=="__main__":main()