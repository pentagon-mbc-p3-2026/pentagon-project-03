"""Compare a claim with a metric of the fixed snapshot."""
import argparse
from validate_data import audit
p=argparse.ArgumentParser()
p.add_argument('archive')
p.add_argument('metric',choices=['candidate_count','detail_count','game_rows','missing_year','unknown_free','missing_reviews','zero_reviews','rated'])
p.add_argument('claim',type=int)
a=p.parse_args()
value=audit(a.archive)[a.metric]
print(a.metric, '제시값',a.claim,'검산값',value,'일치' if value==a.claim else '불일치')
raise SystemExit(int(value!=a.claim))
