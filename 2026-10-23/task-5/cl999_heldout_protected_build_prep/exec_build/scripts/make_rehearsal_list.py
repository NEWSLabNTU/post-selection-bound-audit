"""CL999B rehearsal input (supplement 01 item 3): the 3-row development list that stands in for the confirmation-side
list, made from the development list copy and the CL968 rehearsal members file.
usage: python -I -B make_rehearsal_list.py DEV_LIST(8998cbaa) S05_MEMBERS(a9eb7c32) OUT_DIR
Writes OUT_DIR/list_dev3.csv (the dev list header line, then the rows of the 3 recordings whose member paths are in
S05_MEMBERS, dev list order, bytes of each line unchanged) and OUT_DIR/expected_list_sha256_dev3.txt (its SHA-256).
Prints counts and digests only.
"""
import hashlib, os, re, sys

dev, mem, out = sys.argv[1:4]
want = {dev: '8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df',
        mem: 'a9eb7c32f883747e72d742fab5438aeba01b5e7cfd72e0994cd3a05bc699452f'}
for p, h in want.items():
    if hashlib.sha256(open(p, 'rb').read()).hexdigest() != h:
        print('STOP: digest of an input'); sys.exit(2)
recs = set()
for line in open(mem, encoding='utf-8').read().splitlines():
    if line.strip():
        base = line.split(' ', 1)[1].rsplit('/', 1)[1]
        m = re.match(r'^(\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+)_\d+_\d+\.db$', base)
        if not m:
            print('STOP: member shape'); sys.exit(2)
        recs.add(m.group(1))
lines = open(dev, 'rb').read().split(b'\n')
header, body = lines[0], [l for l in lines[1:] if l]
cols = header.rstrip(b'\r').decode().split(',')
ri = cols.index('recording_id')
picked = [l for l in body if l.decode().split(',')[ri] in recs]
if len(recs) != 3 or len(picked) != 3:
    print('STOP: expected 3 recordings, got %d / %d rows' % (len(recs), len(picked))); sys.exit(2)
os.makedirs(out, exist_ok=True)
data = b'\n'.join([header] + picked) + b'\n'
for name, content in (('list_dev3.csv', data), ('expected_list_sha256_dev3.txt', (hashlib.sha256(data).hexdigest() + '\n').encode())):
    with open(os.path.join(out, name), 'xb') as f:
        f.write(content)
print('recordings %d; rows %d; list_dev3.csv %d bytes sha256 %s' % (len(recs), len(picked), len(data), hashlib.sha256(data).hexdigest()))
