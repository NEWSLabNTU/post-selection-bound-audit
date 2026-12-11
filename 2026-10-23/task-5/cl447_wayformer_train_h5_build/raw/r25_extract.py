import json, glob, hashlib, tarfile, base64, io, os
for r in sorted(glob.glob('evidence/r25/runtime/*/attempt-*/BATCH_RECEIPT.json')) + sorted(glob.glob('code/versions/runtime/train-s02-batch-0010/attempt-1/BATCH_RECEIPT.json')):
    raw = open(r, 'rb').read(); d = json.loads(raw)
    print(os.path.dirname(r), d.get('status'), d.get('seconds'), d.get('h5_bytes'), hashlib.sha256(raw).hexdigest(), d.get('manifest_sha256'))
    for s in d['steps']:
        print('   ', s.get('t'), s['step'], s.get('returncode'), s.get('seconds'), 'wait', s.get('lock_wait_seconds', s.get('waited_seconds')))
print('--- progress passes')
for l in open('evidence/r25/runtime/progress.jsonl'):
    d = json.loads(l); print(d['t'], d['batch'], d['attempt'], d['status'])
t = open('raw/r19_versions.b64', 'rb').read().split(b'\n'); b = max(t, key=len)
m = tarfile.open(fileobj=io.BytesIO(base64.b64decode(b.strip()))).getmembers()
print('r19 tar: files', sum(x.isfile() for x in m), 'dirs', sum(x.isdir() for x in m))
g = json.load(open('evidence/s11/mnt_disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2/gate_report.json'))
print('142 gate', {k: g.get(k) for k in ('status', 'checker', 'provenance', 'scene_reads_verified', 'h5')})
s = json.load(open('evidence/s11/mnt_disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2/supervisor_receipt.json'))
print('142 sup', {k: s.get(k) for k in ('status', 'cgroup_limits', 'cgroup_final', 'plan_sha256')})
