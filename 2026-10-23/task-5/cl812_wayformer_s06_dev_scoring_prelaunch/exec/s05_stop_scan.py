"""Inventory the current relay's own wrapper receipts and scan bound local operation sources."""
import hashlib
import json
from pathlib import Path
import re

task = Path(__file__).resolve().parents[1]
records = task/'records/S04_TRANSFER_01'
pattern = re.compile(r'\b(?:sudo|rm|rmdir|mv|kill|pkill|scp|rsync|Stop-Process|unlink|mkdir|write_bytes|copyfile|open|touch|create_dataset)\b')
scopes = ['exec/relay_ledgers.py','exec/guarded_source.py','exec/build_candidate.py','exec/rehearse.py',
          'exec/verify_pair.py','exec/registered_scores.py','exec/access_io.py','exec/scoring_entries.py',
          'exec/check_delivery.py','exec/s05_build_audit_upload.py','exec/s05_pair_status_241.sh',
          'exec/s05_run_pair_241.sh','exec/s05_pair_audit_241.sh','exec/s05_read_pair_evidence_241.sh']
for source in scopes:
    for i,row in enumerate((task/source).read_text(encoding='utf-8').splitlines(),1):
        hits = pattern.findall(row)
        if hits:
            print('SOURCE',source,i,hits,row[:180])
for host, logs in [('142','cl471_wayformer_training/remote/ssh142_log'),('241','cl131_post_seed2_tools/phase_b/ssh_log')]:
    files = sorted(records.glob('*_'+host+'.json'))
    for file in files:
        m = json.loads(file.read_bytes())
        rel = f"{logs}/{m['n']:04d}_{m['host']}"
        original = json.loads((task.parent/rel/'meta.json').read_bytes())
        print('RELAY',file.name,rel,'expected meta equal observed',m==original,'remote rc',m['rc'],'at',m['end'])
        assert m == original
    if host=='142':
        raw = task.parent/rel/'stdout.txt'
        with raw.open('rb') as f:
            f.seek(max(0,raw.stat().st_size-10000))
            lines=f.read().splitlines()
        guard=json.loads(next(s[6:] for s in lines if s.startswith(b'GUARD ')))
        print('LAST SOURCE GUARD',{k:guard[k] for k in ['time','count','baseline','threshold','peak']})
print('PC stop exact process: PID 36660 (own relay), result chunk 399c4a; local session 46132 exit -1.')
print('Earlier stage scans: scan_step0.txt, S02_READBACK.txt, S03_SCAN.txt. Supplement 05 other SSH scripts: S05_COLLECT_RAW.txt.')
print('Scope: CL812 receipt metadata, named operation source lines and current transcript. Historical Codex records excluded by supplement 02.')
