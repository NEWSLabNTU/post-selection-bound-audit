"""Linux rehearsal of arm118_main_03.sh and main_job.sh on 118, CPU only, inside cl1148_ctrain/tmp_diag: the arm script with the folder and the session name changed, main_job.sh with only the line of J changed.
The real C-train log is watched, so both lanes must wait (the first start's end lines do not count); the script then puts the YIELD file. Usage: make_rehearsal.py <NN>"""
import base64, gzip, hashlib, io, re, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; nn = sys.argv[1]; J, K = '/home/thsxw/dense_main118_20261214', f'/home/thsxw/cl1148_ctrain/tmp_diag/main118_rehearsal_{nn}'; h = lambda b: hashlib.sha256(b).hexdigest()
a = (H / 'scripts/arm118_main_03.sh').read_text(encoding='utf-8'); b64 = re.search(r"<<'B64'\n(.*?)\nB64\n", a, re.S).group(1); t = tarfile.open(fileobj=io.BytesIO(gzip.decompress(base64.b64decode(b64)))); files = {m.name: t.extractfile(m).read() for m in t.getmembers()}
job = files['code/main_job.sh']; assert job == (H / 'code/main_job.sh').read_bytes() and job.count(J.encode()) == 1; files['code/main_job.sh'] = job.replace(J.encode(), K.encode())
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as o:
    for k, b in sorted(files.items()): q = tarfile.TarInfo(k); q.size = len(b); q.mode = 0o644; o.addfile(q, io.BytesIO(b))
n = a.replace(b64, '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split())); assert n.count(h(job)) == 1; n = n.replace(h(job), h(files['code/main_job.sh'])).replace(J, K).replace('dense_main118"', 'main118_reh"').replace('-s dense_main118 ', '-s main118_reh ').replace('session dense_main118 exists', 'session main118_reh exists')
(H / f'scripts/rehearse118_main_{nn}.sh').open('xb').write(n.encode()); 
for x, y in zip(a.splitlines(), n.splitlines()):
    if x != y and len(x) < 400 and not re.fullmatch(r'[A-Za-z0-9+/=]{50,}', x): print('-', x[:230]); print('+', y[:230])
(H / f'scripts/rehearse118_end_{nn}.sh').open('xb').write(f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# reads the rehearsal; once the dry run is over and both lanes wait, puts its YIELD file and waits for the end
date -Is; K={K}; for i in $(seq 80); do grep -q "DRY_OK\\|JOB_END" $K/job.log && break; sleep 10; done; sleep 3; tmux ls; nvidia-smi --query-compute-apps=pid --format=csv,noheader
date -Is > $K/YIELD; for i in $(seq 15); do grep -q JOB_END $K/job.log && break; sleep 10; done; cut -c1-1300 $K/job.log; ls -la $K $K/done $K/runs $K/checks; tail -5 $K/runs/*.log | cut -c1-600; tmux ls 2>&1; date -Is
'''.encode())
