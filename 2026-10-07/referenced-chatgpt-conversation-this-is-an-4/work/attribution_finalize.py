from pathlib import Path
import json,gzip,hashlib
r=Path(__file__).absolute().parents[1];out=r/'outputs/wf_risk_failure_attribution';dest='/root/autodl-tmp/selector_wf_risk_failure_attribution_v1'
with gzip.open(out/'canonical_C.json.gz','wb',compresslevel=6) as h:h.write((out/'results/C.json').read_bytes())
jobs=[dict(action='put',local=str(out/'canonical_C.json.gz'),remote=dest+'/canonical_C.json.gz')]
command="""/root/autodl-tmp/selector_listwise_v1/env/bin/python - <<'PY'
from pathlib import Path
import json,gzip,hashlib
r=Path('/root/autodl-tmp/selector_wf_risk_failure_attribution_v1')
payload=gzip.open(r/'canonical_C.json.gz','rb').read()
assert hashlib.sha256(payload).hexdigest()=='CANONICAL_HASH'
(r/'results/C.json').write_bytes(payload)
source=json.loads((r/'results/SOURCE_MANIFEST.json').read_text());local=json.loads((r/'results/LOCAL_C_SOURCE_MANIFEST.json').read_text())
for n,h in local.items():
 p=Path('/root/autodl-tmp')/n
 if str(p) in source:assert source[str(p)]==h
 source[str(p)]=h
(r/'results/SOURCE_MANIFEST.json').write_text(json.dumps(source,indent=2))
audit=json.loads((r/'results/final_audit.json').read_text());audit.update(C_main_environment='local_CPU_single_thread',C_cases_canonical_local=True,C_input_packet_hash='PACKET_HASH',new_training=False,confirming_A_B_C_finished=True)
(r/'results/final_audit.json').write_text(json.dumps(audit,indent=2));print('CANONICAL_C_AND_SOURCE_MERGE_VERIFIED',len(source))
PY
nohup /root/autodl-tmp/selector_listwise_v1/env/bin/python -u /root/autodl-tmp/selector_wf_risk_failure_attribution_v1/integrity.py > /root/autodl-tmp/selector_wf_risk_failure_attribution_v1/integrity.log 2>&1 < /dev/null & echo INTEGRITY_PID:$!
"""
command=command.replace('CANONICAL_HASH',hashlib.sha256((out/'results/C.json').read_bytes()).hexdigest()).replace('PACKET_HASH',json.loads((out/'C_INPUT_DELIVERY.json').read_text())['sha256'])
jobs.append(dict(action='exec',command=command));(r/'work/attribution_finalize.jsonl').write_text('\n'.join(json.dumps(x) for x in jobs),encoding='utf-8');print('CANONICAL_GZIP_BYTES',(out/'canonical_C.json.gz').stat().st_size)
