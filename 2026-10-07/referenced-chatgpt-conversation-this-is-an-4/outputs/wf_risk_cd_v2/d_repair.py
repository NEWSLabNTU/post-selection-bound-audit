"""Metadata serialization repair only; frozen SQL/pool logic remains byte-identical."""
from common import ROOT,sha,read,write
import d_prepare as d
def json_native(v):
 if isinstance(v,set):return sorted(v)
 if isinstance(v,dict):return {k:json_native(x) for k,x in v.items()}
 if isinstance(v,(list,tuple)):return [json_native(x) for x in v]
 return v
original=d.write
def serializable_write(p,v):return original(p,json_native(v))
if __name__=='__main__':
 previous={n:sha(ROOT/'D_preparation'/n) for n in ['queue.json','raw_metadata_candidates.json','rejections.json'] if (ROOT/'D_preparation'/n).exists()}
 write(ROOT/'D_SERIALIZATION_REPAIR.json',dict(wrapper_sha256=sha(__file__),original_d_prepare_sha256=sha(ROOT/'d_prepare.py'),reason='SQLite whitelist sets require conversion to JSON arrays in audit output',SQL_authorizer_or_pool_rules_changed=False,previous_output_hashes=previous,before_repaired_run=True))
 d.write=serializable_write;d.main()
 for n,h in previous.items():assert sha(ROOT/'D_preparation'/n)==h
 write(ROOT/'D_SERIALIZATION_REPAIR_VERIFY.json',dict(passed=True,previous_queue_and_candidates_identical=True,only_output_serialization_changed=True))
