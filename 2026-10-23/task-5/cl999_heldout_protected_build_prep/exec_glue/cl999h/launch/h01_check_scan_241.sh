set -u
umask 077
# CL999H step 1+2 (read only; nothing is written on 241): digests of registered_manifest.json and
# supplementary_manifest.json, then every listed file against its manifest entry (any mismatch: STOP, no scan), then
# pattern hit counts per file. Prints names, byte counts, digests and counts only; never file content.
# Patterns (bytes, the files are UTF-8 JSON written with ensure_ascii=False):
#   ts16   a 16-digit integer: (?<![0-9.])[0-9]{16}(?![0-9])            deciding
#   rec    recording-name form YYYY.MM.DD.hh.mm.ss_veh-N               deciding
#   day    vehicle-day form YYYY.MM.DD_veh-N                           deciding
#   veh    any "veh-" followed by a digit                              deciding
#   wkey   window-key form |<16 digits>|                               deciding
#   frac16 16 or more digits right after a decimal point (float fraction, not a timestamp)   shown, not deciding
#   int13  an integer of 13 or more digits not after a decimal point                        shown, not deciding
#   ts16hex  how many ts16 hits lie inside a 64-hex token (a digest); shown only, ts16 still decides
# rec/day/wkey forms are those of the CL999D name filter (exec_build/cl999d/scripts/st_main_r2.sh, a5499602).
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
P=/home/thsxw/cl999_ho7b_decision/label_join_7b_release_20261209_coverage_r2/private_once
/usr/bin/python3 -I -B - "$P" <<'PY'
import hashlib, json, os, re, stat, sys

P = sys.argv[1]
PAT = (('ts16', rb'(?<![0-9.])[0-9]{16}(?![0-9])', True),
       ('rec', rb'[0-9]{4}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+', True),
       ('day', rb'[0-9]{4}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+', True),
       ('veh', rb'veh-[0-9]', True),
       ('wkey', rb'\|[0-9]{16}\|', True),
       ('frac16', rb'(?<=\.)[0-9]{16,}', False),
       ('int13', rb'(?<![0-9.])[0-9]{13,}(?![0-9])', False))
PAT = [(n, re.compile(p), d) for n, p, d in PAT]
EXCLUDED = ('mask_reconciliation.json', 'events.jsonl', 'failure.json')
HEX64 = re.compile(r'^[0-9a-f]{64}$')


def mask(s):
    b = s.encode('utf-8')
    for _, rx, _ in PAT:
        b = rx.sub(b'<X>', b)
    return b.decode('utf-8', 'replace')


def read_regular(rel):
    path = os.path.join(P, rel)
    st = os.lstat(path)
    if not stat.S_ISREG(st.st_mode):
        raise SystemExit('STOP: %s is not a regular file' % mask(rel))
    with open(path, 'rb') as f:
        return f.read()


HEXTOK = re.compile(rb'(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])')


def counts(data):
    c = {n: len(rx.findall(data)) for n, rx, _ in PAT}
    spans = [m.span() for m in HEXTOK.finditer(data)]
    c['ts16hex'] = sum(1 for m in PAT[0][1].finditer(data) if any(a <= m.start() and m.end() <= b for a, b in spans))
    return c


manifests = {}
for name, prefix in (('registered_manifest.json', 'registered/'), ('supplementary_manifest.json', 'supplementary/')):
    raw = read_regular(name)
    print('MANIFEST %s bytes %d sha256 %s' % (name, len(raw), hashlib.sha256(raw).hexdigest()))
    body = json.loads(raw.decode('utf-8'))
    ok = isinstance(body, dict) and all(isinstance(k, str) and isinstance(v, str) and HEX64.match(v)
                                        for k, v in body.items())
    print('MANIFEST %s entries %s form %s' % (name, len(body) if isinstance(body, dict) else 'n/a',
                                              'rel->sha256' if ok else 'UNEXPECTED'))
    if not ok:
        raise SystemExit('STOP: manifest form')
    for rel in body:
        good = (rel.startswith(prefix) and not rel.startswith('/') and '..' not in rel.split('/')
                and os.path.basename(rel) not in EXCLUDED)
        if not good:
            raise SystemExit('STOP: unexpected entry name in %s: %s' % (name, mask(rel)))
    manifests[name] = (raw, body)

n_reg = len(manifests['registered_manifest.json'][1])
print('REGISTERED_ENTRIES %d expected 22 %s' % (n_reg, 'MATCH' if n_reg == 22 else 'DIFFERS'))
if n_reg != 22:
    raise SystemExit('STOP: registered manifest does not list 22 files')

bad = 0
files = {}
for name in ('registered_manifest.json', 'supplementary_manifest.json'):
    for rel in sorted(manifests[name][1]):
        want = manifests[name][1][rel]
        data = read_regular(rel)
        got = hashlib.sha256(data).hexdigest()
        same = got == want
        bad += not same
        files[rel] = data
        print('FILE %s bytes %d sha256 %s %s' % (mask(rel), len(data), got, 'MATCH' if same else 'MISMATCH'))
print('DIGEST_CHECK files %d mismatches %d' % (len(files), bad))
if bad:
    raise SystemExit('STOP: digest mismatch; no scan')

hdr = ' '.join(n for n, _, _ in PAT)
print('SCAN columns: %s | deciding: %s' % (hdr, ' '.join(n for n, _, d in PAT if d)))
zero = hit = 0
for rel, data in [(n, manifests[n][0]) for n in ('registered_manifest.json', 'supplementary_manifest.json')] + sorted(files.items()):
    c = counts(data)
    dec = sum(c[n] for n, _, d in PAT if d)
    zero += dec == 0
    hit += dec != 0
    print('SCAN %s %s ts16hex=%d deciding_total %d %s' % (mask(rel), ' '.join('%s=%d' % (n, c[n]) for n, _, _ in PAT),
                                                          c['ts16hex'], dec,
                                                'ZERO' if dec == 0 else 'HIT'))
print('SCAN_SUMMARY files %d zero %d hit %d' % (zero + hit, zero, hit))
PY
echo "python rc $?"
echo "== end $(date '+%F %T %z')"
