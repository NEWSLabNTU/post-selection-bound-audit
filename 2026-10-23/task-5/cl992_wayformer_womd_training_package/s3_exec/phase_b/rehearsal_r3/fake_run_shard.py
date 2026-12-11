import json, os, pickle, sys, time
from pathlib import Path
W = Path(os.environ['S3_FAKE_W']); s = os.environ['S3_SHARD']; assert os.environ['S3_RUN'] == 'full'
fail = (W / 'fail_shards.txt').read_text().split() if (W / 'fail_shards.txt').exists() else []
run = W / 'logs' / 'full' / s; run.mkdir(parents=True)
time.sleep(float(os.environ.get('S3_FAKE_SLEEP', '0.5')))
if s in fail:
    (run / 'pipeline_exit.json').write_text(json.dumps(dict(exit_code=1))); sys.exit(1)
root = W / 'cache_raw' / ('training-' + s); root.mkdir(parents=True)
(root / '0.h5').write_bytes(('h5-' + s).encode())
fl = {('k%d' % i): dict(h5_path=str(root / '0.h5')) for i in (2, 0, 1)}
(root / 'file_list.pkl').write_bytes(pickle.dumps(fl, protocol=pickle.HIGHEST_PROTOCOL))
import hashlib
h = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
(run / 'pilot_result.json').write_text(json.dumps(dict(status='PASS', samples=3, h5_sha256=h(root / '0.h5'), file_list_sha256=h(root / 'file_list.pkl'), preprocess_skipped=0, converted=3)))
(run / 'pipeline_exit.json').write_text(json.dumps(dict(exit_code=0)))
