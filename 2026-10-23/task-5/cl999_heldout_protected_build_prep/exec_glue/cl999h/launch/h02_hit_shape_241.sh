set -u
umask 077
# CL999H follow-up to #6759 (read only; nothing written on 241). Counts and lengths only, never a value or a name:
#   for every listed file whose digest equals its manifest entry (checked again here):
#     day_distinct   distinct vehicle-day-form strings YYYY.MM.DD_veh-N
#     veh_outside    "veh-<digit>" hits that do not lie inside a vehicle-day-form match
#     day_as_key     vehicle-day-form strings that occur as a JSON object key ("...":)
#     int13_lengths  digit-length histogram of integers of 13+ digits not after a decimal point
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
P=/home/thsxw/cl999_ho7b_decision/label_join_7b_release_20261209_coverage_r2/private_once
/usr/bin/python3 -I -B - "$P" <<'PY'
import collections, hashlib, json, os, re, stat, sys

P = sys.argv[1]
DAY = re.compile(rb'[0-9]{4}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+')
VEH = re.compile(rb'veh-[0-9]')
INT13 = re.compile(rb'(?<![0-9.])[0-9]{13,}(?![0-9])')
WANT = {'registered_manifest.json': 'bb1b2c325db977609114322f406c63988f1460f6bc0a412a11812d6491b689eb',
        'supplementary_manifest.json': 'e91f8501a68c6c736d339e359df965161d8fb9691eedc7fa2c5d2b35730dec48'}


def read_regular(rel):
    path = os.path.join(P, rel)
    if not stat.S_ISREG(os.lstat(path).st_mode):
        raise SystemExit('STOP: not a regular file')
    with open(path, 'rb') as f:
        return f.read()


for name, want in sorted(WANT.items()):
    raw = read_regular(name)
    got = hashlib.sha256(raw).hexdigest()
    print('MANIFEST %s sha256 %s %s' % (name, got, 'MATCH' if got == want else 'MISMATCH'))
    if got != want:
        raise SystemExit('STOP: manifest changed since #6759')
    for rel, sha in sorted(json.loads(raw.decode('utf-8')).items()):
        data = read_regular(rel)
        if hashlib.sha256(data).hexdigest() != sha:
            raise SystemExit('STOP: file digest differs')
        days = DAY.findall(data)
        spans = [m.span() for m in DAY.finditer(data)]
        outside = sum(1 for m in VEH.finditer(data) if not any(a <= m.start() < b for a, b in spans))
        as_key = len(re.findall(rb'"[0-9]{4}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+":', data))
        lens = collections.Counter(len(x) for x in INT13.findall(data))
        if days or outside or lens:
            print('SHAPE %s day_hits %d day_distinct %d day_as_key %d veh_outside %d int13_lengths %s' % (
                rel, len(days), len(set(days)), as_key, outside,
                ','.join('%d:%d' % kv for kv in sorted(lens.items())) or '-'))
print('DONE')
PY
echo "python rc $?"
echo "== end $(date '+%F %T %z')"
