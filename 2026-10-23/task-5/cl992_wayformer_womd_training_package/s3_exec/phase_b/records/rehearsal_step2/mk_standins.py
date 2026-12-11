# Stand-in tree for the CL992-S3 step-2 runner rehearsal (own tooling, scratchpad).  usage: python -I -B mk_standins.py BASE
import hashlib, json, os, sys
from pathlib import Path

base = Path(sys.argv[1])
WT = base / 'wt'
wts = WT.as_posix()
shards = ['00008', '00020']


def sha(b):
    return hashlib.sha256(b).hexdigest()


raw = WT / 'raw' / 'training'
raw.mkdir(parents=True)
sums = []
for s in shards:
    data = ('raw shard %s\n' % s).encode() * 50
    n = 'training.tfrecord-%s-of-01000' % s
    (raw / n).write_bytes(data)
    sums.append('%s  %s' % (sha(data), n))
(raw / 'SHA256SUMS_RAW_TRAIN.txt').write_bytes(('\n'.join(sums) + '\n').encode())
(base / 'TRAIN_SHARDS_v1.txt').write_bytes(b'# stand-in shard list\n00008\n00020\n')

agg = {'shards': []}
for s in shards:
    d = WT / 'converted_v2' / s
    d.mkdir(parents=True)
    rows = []
    sd = []
    for k in ('a', 'b'):
        name = 'sd_waymo_v1.1_%s%s.pkl' % (s, k)
        (d / name).write_bytes(('scene %s %s' % (s, k)).encode() * 20)
        sd.append(name)
        rows.append(json.dumps({'scenario_id': s + k, 'converted_file': '%s/converted_v2/%s/%s' % (wts, s, name)}))
    (d / 'raw_identity.jsonl').write_bytes(('\n'.join(rows) + '\n').encode())
    (d / 'conversion_failures.jsonl').write_bytes(b'')
    (d / 'dataset_summary.pkl').write_bytes(b'summary ' + s.encode())
    (d / 'dataset_mapping.pkl').write_bytes(b'mapping ' + s.encode())
    names = [p.name for p in d.iterdir() if p.is_file()]
    stats = dict(shard=int(s), scenarios=2, converted=2, failures=0, failure_reasons={},
                 output_bytes=sum((d / n).stat().st_size for n in names),
                 scenario_pickle_bytes=sum((d / n).stat().st_size for n in sd),
                 raw_identity_sha256=sha((d / 'raw_identity.jsonl').read_bytes()), elapsed_seconds=1.0)
    (d / 'conversion_stats.json').write_bytes(json.dumps(stats, indent=2).encode())
    agg['shards'].append({'shard': s, 'conversion': stats})
(base / 'final_aggregate.json').write_bytes(json.dumps(agg).encode())

(WT / 'cache_v2' / '00008').mkdir(parents=True)
(WT / 'cache_v2' / '00008' / '0.h5').write_bytes(b'h5')
lg = WT / 'cl211_logs'
lg.mkdir()
(lg / 'run.log').write_bytes(b'log')
for hidden in ('x_sealed_y', 'run7s', 'part_s'):
    (lg / hidden).mkdir()
    (lg / hidden / 'inside.txt').write_bytes(b'not to be listed')
(lg / 'keep_S').mkdir()
(lg / 'keep_S' / 'listed.txt').write_bytes(b'listed')
(lg / 'judgement_notes.txt').write_bytes(b'not to be listed')
print('STANDINS', base, 'raw_list_sha', sha((raw / 'SHA256SUMS_RAW_TRAIN.txt').read_bytes()),
      'shard_list_sha', sha((base / 'TRAIN_SHARDS_v1.txt').read_bytes()))
