"""CL1193: my own checks of the zero N2 package for host 118. No server. usage: python -I -B check1193.py T5 OUT"""
import base64, hashlib, io, re, sys, tarfile
from pathlib import Path
T5, out = Path(sys.argv[1]), open(sys.argv[2], 'w', encoding='utf-8')
CP = T5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'; P = CP / 'dense_n2zero118'; R = CP / 'n0_entry/records'
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.write(s + '\n')
sha = lambda b: hashlib.sha256(b).hexdigest()
arm = (P / 'scripts/arm118_n2zero_01.sh').read_text(encoding='utf-8')
b64 = arm.split("<<'B64'\n")[1].split('\nB64\n')[0]; t = tarfile.open(fileobj=io.BytesIO(base64.b64decode(b64.replace('\n', ''))))
sums = dict(reversed(x.split('  ')) for x in arm.split("<<'SUMS'\n")[1].split('\nSUMS\n')[0].splitlines())
for m in t.getmembers():
    if not m.isfile(): continue
    n = m.name[2:] if m.name.startswith('./') else m.name; b = t.extractfile(m).read(); pc = P / n
    say('ARM', n, sha(b)[:16], 'SUMS', 'same' if sums.get(n) == sha(b) else 'DIFFERENT', 'PC', 'same' if pc.exists() and sha(pc.read_bytes()) == sha(b) else 'other place or different')
say('SUMS entries', len(sums), 'relative', sum(not k.startswith('/') for k in sums))
say('RISKY words in the job', re.findall(r'\b(rm|kill|pkill|mv|truncate|dd)\b', '\n'.join(x for x in (P / 'code/n2zero_job.sh').read_text(encoding='utf-8').splitlines() if not x.lstrip().startswith('#'))))
# the main ledger job whose lines and folders the N2 job reads
want = sums['/home/thsxw/dense_main118_20261214/code/main_job.sh']; hit = [p for p in CP.rglob('main_job*.sh') if sha(p.read_bytes()) == want]
say('MAIN JOB copies on the PC', len(hit), hit and hit[0].relative_to(T5))
if hit:
    for i, x in enumerate(hit[0].read_text(encoding='utf-8').splitlines(), 1):
        if re.search(r'LANE_END|card_|done/|foreign|LINE=|LIMIT=|memory', x): say('MAIN', i, x.strip()[:420])
for x in (R / 'cl1187_n2zero_rehearsal_01').read_text(encoding='utf-8', errors='replace').splitlines():
    if not re.match(r'^[A-Za-z0-9+/=]{60,}$', x): say('REH', x[:230])
for x in (P / 'outputs/test_n2_job_04.txt').read_text(encoding='utf-8', errors='replace').splitlines():
    if re.match(r'^(PASS|FAIL)', x): say('JOBTEST', x[:170])
out.close()
