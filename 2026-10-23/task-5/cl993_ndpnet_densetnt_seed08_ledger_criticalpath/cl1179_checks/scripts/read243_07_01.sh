nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1175 section 4, read only: 07's formal NDPNet ledger on 243: receipt digest, size and time of the database before any read, identity in its metadata
date -Is; F=/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/ledger_ndpnet_20261007; ls -la --time-style=full-iso $F; sha256sum $F/receipt.json; head -c 3000 $F/receipt.json; echo
/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python -B - "$F" <<'PY'
import json, sqlite3, sys
db = sqlite3.connect(f'file:{sys.argv[1]}/predictions.sqlite?mode=ro', uri=True); m = {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}
print({k: m.get(k) for k in ('model', 'seed', 'checkpoint_sha256', 'action_table_sha256', 'adapter_sha256', 'rehearsal')}); print(db.execute("SELECT name, sql FROM sqlite_master").fetchall())
PY
ls -la --time-style=full-iso $F; grep "RUN_\|COMPARE\|FORMAL\|JOB" /mnt/disk1/thsxw/cl1167_ndpnet_repeat243/job.log | tail -4 | cut -c1-200; grep '"20261007"' -A3 /mnt/disk1/thsxw/cl1167_ndpnet_repeat243/code/expected.json | head; date -Is
