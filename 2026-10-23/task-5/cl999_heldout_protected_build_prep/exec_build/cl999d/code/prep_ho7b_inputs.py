"""CL999D (supplement 01 ruling 2), on 241: build the held-out window list and the per-window attribute file from the
decrypted confirmation list and the protected-build manifest, and the dev control inputs. Prints counts, digests and
verdicts only; no window, recording or vehicle-day name is printed. Exit 3 on any failed check (nothing more written).

usage: python -I -B prep_ho7b_inputs.py CODE_DIR LIST_CSV LIST_SHA256 MANIFEST MANIFEST_SHA256 SAFE_KEYS SAFE_KEYS_SHA256
                                       OUT_DIR DEV_WINDOW_LIST DEV_N
Writes (each must not exist):
  OUT_DIR/windows_ho7b.csv        recording_id, actual_anchor_timestamp_us, vehicle_day (manifest order)
  OUT_DIR/window_attributes.csv   window_id, recording_id, vehicle_day, city (sorted by UTF-8 bytes of window_id;
                                   city = the list's city column for the recording, as the dev folds carry it per day)
  OUT_DIR/dev_ctl_safe_keys.json  qualified keys of the first DEV_N dev windows (dev control stand-in)
  OUT_DIR/dev_ctl_plus_one.txt    the first DEV_N dev window ids plus the next one (window not in those keys)
"""
import collections
import csv
import gzip
import hashlib
import importlib.util
import io
import json
import os
import sys

CODE, LIST, LIST_SHA, MAN, MAN_SHA, SAFE, SAFE_SHA, OUT, DEVLIST, DEVN = sys.argv[1:11]
DEVN = int(DEVN)
ANCHOR_KEYS_SHA256 = '4f8ba77c4cf30c066eadf61521e67a4c8163e0f5a51079e4363d0a6efac9b42e'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def stop(msg):
    print('PREP STOP: ' + msg)
    sys.exit(3)


def write(name, data):
    p = os.path.join(OUT, name)
    with open(p, 'xb') as f:
        f.write(data)
    os.chmod(p, 0o600)
    print('wrote %s bytes %d sha256 %s' % (name, len(data), sha(data)))
    return sha(data)


raw = open(LIST, 'rb').read()
if sha(raw) != LIST_SHA:
    stop('list digest differs from the expected value')
print('list digest equal: yes; bytes %d' % len(raw))
kp = os.path.join(CODE, 'anchor_keys_v1.py')
if sha(open(kp, 'rb').read()) != ANCHOR_KEYS_SHA256:
    stop('anchor_keys_v1.py digest')
spec = importlib.util.spec_from_file_location('anchor_keys_v1', kp)
AK = importlib.util.module_from_spec(spec)
spec.loader.exec_module(AK)

rows = list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'), newline='')))
by_rec = {}
for r in rows:
    if r['recording_id'] in by_rec:
        stop('list holds a recording twice')
    if not r['vehicle_day'] or not r['city']:
        stop('list row without vehicle_day or city')
    by_rec[r['recording_id']] = (r['vehicle_day'], r['city'])
day_city = collections.defaultdict(set)
for vd, city in by_rec.values():
    day_city[vd].add(city)
print('list rows %d; recordings %d; vehicle days %d; distinct cities %d; days with more than one city %d'
      % (len(rows), len(by_rec), len(day_city), len({c for v in day_city.values() for c in v}),
         sum(1 for v in day_city.values() if len(v) > 1)))
if any(len(v) > 1 for v in day_city.values()):
    stop('a vehicle day has more than one city')

mraw = open(MAN, 'rb').read()
if sha(mraw) != MAN_SHA:
    stop('manifest digest')
scenes = json.loads(mraw)['scenes']
sraw = open(SAFE, 'rb').read()
if sha(sraw) != SAFE_SHA:
    stop('safe keys digest')
safe = json.loads(sraw)
qualified = {r['key'] for r in safe if r.get('qualified') is True}
wins = []
for s in scenes:
    rec, ts = s['recording_id'], int(s['actual_anchor_timestamp_us'])
    if rec not in by_rec:
        stop('a manifest recording is not in the list')
    wins.append((rec, ts))
keys = [AK.key(rec, ts, 'ego') for rec, ts in wins]
print('manifest scenes %d; distinct windows %d; manifest recordings %d; list recordings without a window %d'
      % (len(scenes), len(set(keys)), len({r for r, _ in wins}), len(set(by_rec) - {r for r, _ in wins})))
print('safe keys rows %d; qualified %d; windows not in safe keys %d; safe keys not among windows %d'
      % (len(safe), len(qualified), len(set(keys) - qualified), len(qualified - set(keys))))
if len(set(keys)) != len(keys) or set(keys) != qualified:
    stop('window set differs from the qualified safe keys')

os.makedirs(OUT, exist_ok=True)
buf = io.StringIO(newline='')
w = csv.writer(buf, lineterminator='\n')
w.writerow(['recording_id', 'actual_anchor_timestamp_us', 'vehicle_day'])
for rec, ts in wins:
    w.writerow([rec, ts, by_rec[rec][0]])
write('windows_ho7b.csv', buf.getvalue().encode('utf-8'))
buf = io.StringIO(newline='')
w = csv.writer(buf, lineterminator='\n')
w.writerow(['window_id', 'recording_id', 'vehicle_day', 'city'])
att = sorted(('%s|%d|ego' % (rec, ts), rec) for rec, ts in wins)
att.sort(key=lambda t: t[0].encode('utf-8'))
for wid, rec in att:
    w.writerow([wid, rec, by_rec[rec][0], by_rec[rec][1]])
write('window_attributes.csv', buf.getvalue().encode('utf-8'))
print('attribute rows %d' % len(att))

# dev control inputs (dev windows, never the held-out ones)
with gzip.open(DEVLIST, 'rt', encoding='utf-8', newline='') as f:
    dev = list(csv.DictReader(f))
first = dev[:DEVN + 1]
dk = [{'key': AK.key(r['recording_id'], int(r['actual_anchor_timestamp_us']), 'ego'), 'qualified': True} for r in first[:DEVN]]
dk.sort(key=lambda d: d['key'].encode('utf-8'))
write('dev_ctl_safe_keys.json', json.dumps(dk, ensure_ascii=False).encode('utf-8'))
ids = ['%s|%d|ego' % (r['recording_id'], int(r['actual_anchor_timestamp_us'])) for r in first]
write('dev_ctl_plus_one.txt', ('\n'.join(ids) + '\n').encode('utf-8'))
print('dev window list rows %d; control keys %d; plus-one ids %d' % (len(dev), len(dk), len(ids)))
print('PREP VERDICT: PASS')
