"""Linux rehearsal of arm118_n2zero_<NN>.sh, n2zero_job.sh, again, yield and progress on 118, CPU only, under dense_main118_20261214/n2prep (released folder): the scripts with the job folder and the session name changed, n2zero_job.sh with only the job folder changed.
The real main-ledger log is watched, so both lanes must wait; the real dry run (r4 main rows, then r6 against them, two windows) runs on the CPU. Then yield must end it with 9, again must refuse while YIELD is there and go on after the rename. Usage: make_rehearsal.py <NN of arm> <NN of rehearsal>"""
import base64, gzip, hashlib, io, re, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; nn, rr = sys.argv[1:3]; J, K = '/home/thsxw/dense_n2zero118_20261214', f'/home/thsxw/dense_main118_20261214/n2prep/rehearsal_{rr}'; h = lambda b: hashlib.sha256(b).hexdigest(); rep = []
a = (H / f'scripts/arm118_n2zero_{nn}.sh').read_text(encoding='utf-8'); b64 = re.search(r"<<'B64'\n(.*?)\nB64\n", a, re.S).group(1); t = tarfile.open(fileobj=io.BytesIO(gzip.decompress(base64.b64decode(b64)))); files = {m.name: t.extractfile(m).read() for m in t.getmembers()}
job = files['code/n2zero_job.sh']; assert job == (H / 'code/n2zero_job.sh').read_bytes() and job.count(J.encode()) == 1; files['code/n2zero_job.sh'] = job.replace(J.encode(), K.encode())
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as o:
    for k, b in sorted(files.items()): q = tarfile.TarInfo(k); q.size = len(b); q.mode = 0o644; o.addfile(q, io.BytesIO(b))
def standin(name):
    s = a if name == 'arm' else (H / f'scripts/{name}118_n2zero_{nn}.sh').read_text(encoding='utf-8'); n = s
    if name == 'arm': n = n.replace(b64, '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split())); assert n.count(h(job)) == 1; n = n.replace(h(job), h(files['code/n2zero_job.sh'])); rep.append('arm: program bundle and digest of n2zero_job.sh (its folder line changed)')
    for x, y, w in ((J, K, 'job folder'), ('=dense_n2zero118"', '=n2zero_reh"', 'session name'), ('-s dense_n2zero118 ', '-s n2zero_reh ', 'session name'), ('session dense_n2zero118 exists', 'session n2zero_reh exists', 'session name')): rep.append(f'{name}: {w} places {n.count(x)}'); n = n.replace(x, y)
    assert 'dense_n2zero118' not in n.replace('zero-amplitude', ''), name; return n
S = {n: standin(n) for n in ('arm', 'again', 'yield', 'progress')}; spoiled = S['arm'].replace(K, K + '_spoiled').replace('shards/s00.txt', 'shards/s01.txt', 1); Q = '/home/thsxw/dense_main118_20261214/n2prep'
out = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1187 section 2 item 5: rehearsal of the four scripts of the zero N2 job on 118, CPU only, two windows, no labels; writes only under {Q}. No process on a card.
R={Q}/scripts_{rr}; test -e $R && {{ echo REFUSED; exit 1; }}; mkdir -p $R
''' + ''.join(f"base64 -d > $R/{n}.sh <<'B64X'\n{base64.encodebytes(s.encode()).decode()}B64X\n" for n, s in {**S, 'spoiled': spoiled}.items()) + f'''
run() {{ echo "== $1 ($2)"; bash $R/$1.sh 2>&1 | cut -c1-420; echo "EXIT ${{PIPESTATUS[0]}}"; }}
run spoiled "one listed digest belongs to another file: must refuse"; run arm "must start and wait for the main lanes"; run arm "second time: must refuse"
for i in $(seq 60); do grep -q "DRY_OK\\|JOB_END" {K}/job.log && break; sleep 5; done; sleep 5; run progress "must print"; nvidia-smi --query-compute-apps=pid --format=csv,noheader
run yield "must end the job with 9 9"; for i in $(seq 20); do grep -q JOB_END {K}/job.log && break; sleep 5; done; tail -3 {K}/job.log | cut -c1-300; tmux ls
run again "YIELD is there: must refuse"; mv -n {K}/YIELD {K}/YIELD_ended; run again "must go on without a second dry run"; date -Is > {K}/YIELD; for i in $(seq 20); do [ $(grep -c JOB_END {K}/job.log) = 2 ] && break; sleep 5; done
cut -c1-900 {K}/job.log; ls {K}/runs {K}/done {K}/checks; M=/home/thsxw/dense_main118_20261214; echo "== what the job will read from the main ledger"; cat $M/done/20261006_s00; ls -d $M/runs/card_gpu*_*/; ls -la $(cut -d' ' -f2 $M/done/20261006_s00); tmux ls; du -sh {Q}; date -Is
'''
(H / f'scripts/rehearse118_n2zero_{rr}.sh').open('xb').write(out.encode()); (H / f'outputs/REHEARSAL_{rr}_REPLACED.txt').open('xb').write(('\n'.join(rep) + '\n').encode()); print('\n'.join(rep)); print(h(out.encode()))
