"""Byte-pinned offline gate for R18, compatible with Python 3.10+.
No network, no runtime promotion, no synthetic fallback.
"""
import hashlib,json,sys
from pathlib import Path
DIGEST="1f9553114e553a2cfc40591e88272de5c466e4a0e3273ddea632438ebdf98a7b"
COUNTS={"release_candidates":10,"genre_share_by_year":100,"price_distribution":7,"dlc_cost_comparison":3,"korean_support_by_feature":3,"korean_support_by_year":10,"review_comparison":20,"choice_funnel":3,"choice_filter_combinations":4}
def fail(s):raise ValueError("R18 review blocked: "+s)
def pairs(xs):
 d={}
 for k,v in xs:
  if k in d:fail("duplicate JSON key")
  d[k]=v
 return d
def verify(raw,mode,expected):
 if mode!="team_internal_review" or expected!=DIGEST:fail("explicit reviewed trust required")
 if not isinstance(raw,bytes) or not 0<len(raw)<1000000:fail("byte input")
 if hashlib.sha256(raw).hexdigest()!=DIGEST:fail("SHA-256 mismatch")
 p=json.loads(raw.decode("utf-8",errors="strict"),object_pairs_hook=pairs,parse_constant=lambda _:fail("non-finite JSON"))
 if type(p) is not dict or p.get("schema_version")!=2 or p.get("project")!="PENTAGON" or p.get("generated_on_kst")!="2026-12-28" or p.get("scope")!=mode or p.get("contract_status")!="REVIEW_REQUIRED_REAL_DATA_ADAPTER" or p.get("runtime_ready") is not False or p.get("publication_approved") is not False:fail("profile")
 c=p.get("charts")
 if type(c) is not dict or set(c)!=set(COUNTS) or any(type(c[k]) is not list or len(c[k])!=n for k,n in COUNTS.items()):fail("array counts")
 return dict(profile=mode,review_only=True,runtime_ready=False,publication_approved=False,sha256=DIGEST,chart_count=len(c),rows=sum(map(len,c.values())),chart_counts=COUNTS)
def selftest(path):
 raw=Path(path).read_bytes(); good=verify(raw,"team_internal_review",DIGEST);checks=[]
 for name,b,mode,h in [("missing_opt_in",raw,None,DIGEST),("wrong_digest",raw,"team_internal_review","0"*64),("one_byte_mutation",raw[:-1]+b" ","team_internal_review",DIGEST),("truncated",raw[:-10],"team_internal_review",DIGEST),("synthetic_mode",raw,"synthetic_dev",DIGEST)]:
  try:verify(b,mode,h)
  except ValueError:checks.append(name)
  else:raise RuntimeError("wrongly accepted "+name)
 return dict(accepted=good,negative_tests_pass=len(checks),rejected=checks,assertions_required=False)
if __name__=="__main__":
 if len(sys.argv)!=2:raise SystemExit("Usage: python verify_review.py R18_INTERNAL_REVIEW.json")
 print(json.dumps(selftest(sys.argv[1]),ensure_ascii=False,indent=2))
