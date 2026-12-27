"""Linux rehearsal of arm, again, yield and progress of the NDPNet job on 118, processor only, real weight of seed 07, two-window shards, under dense_checks118_20261214 and cl1187_dense_checks118/ndp07_rehearsal_<RR> on the lab drive. No process on a card.
Changed places are printed and kept in outputs/REHEARSAL_<RR>_REPLACED.txt: job folder, stand-ins for the zero N2 folder and the subset folder, drive folder, session name, card names '-' (= processor) with 0 MiB wanted, twelve two-window shards, pauses of 60 s made 3 s.
All other shards and the seed total are marked done beforehand (the total has its own test). Usage: make_rehearsal_03.py <NN of arm> <RR>"""
import base64, gzip, hashlib, io, re, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; nn, rr = sys.argv[1:3]; J, C = '/home/thsxw/ndp_n1zero118_20261214', '/home/thsxw/dense_checks118_20261214'; K, V, B = (f'{C}/ndp07_rehearsal_{rr}{x}' for x in ('', '_n2', '_subset')); NAS = '/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203'; D = f'{NAS}/cl1187_dense_checks118/ndp07_rehearsal_{rr}'; h = lambda b: hashlib.sha256(b).hexdigest(); rep = []
a = (H / f'scripts/arm118_ndp07_{nn}.sh').read_text(encoding='utf-8'); b64 = re.search(r"<<'B64'\n(.*?)\nB64\n", a, re.S).group(1); t = tarfile.open(fileobj=io.BytesIO(gzip.decompress(base64.b64decode(b64)))); files = {m.name: t.extractfile(m).read() for m in t.getmembers()}; new = dict(files)
s = files['code/ndp_job.sh'].decode(); assert s.encode() == (H / 'code/ndp_job.sh').read_bytes()
for x, y, n in ((f'J={J}; V=/home/thsxw/dense_n2zero118_20261214; B=/home/thsxw/dense_subset118_20261214;', f'J={K}; V={V}; B={B};', 1), (f'P={NAS}/cl1187_ndp_n1zero118\n', f'P={D}\n', 1), ('GPU0=GPU-24d17003-cd42-7adc-fa80-2da689e6f151; GPU1=GPU-911e7491-9515-5b40-860a-2a3e24c60be8', 'GPU0=-; GPU1=-', 1), ('; NEED=4000;', '; NEED=0;', 1), ('sleep 60', 'sleep 3', s.count('sleep 60'))): assert s.count(x) == n > 0, (x, s.count(x)); s = s.replace(x, y); rep.append(f'ndp_job.sh: {x.strip()} -> {y.strip()} ({n} places)')
new['code/ndp_job.sh'] = s.encode(); TODO = [f's{k:02d}' for k in range(12)]
for k in TODO: new[f'lists/{k}.txt'] = files['lists/two.txt']; rep.append(f'lists/{k}.txt: the two start windows')
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as o:
    for k, b in sorted(new.items()): q = tarfile.TarInfo(k); q.size = len(b); q.mode = 0o644; o.addfile(q, io.BytesIO(b))


def standin(name):
    n = a if name == 'arm' else (H / f'scripts/{name}118_ndp07_{nn}.sh').read_text(encoding='utf-8')
    if name == 'arm':
        n = n.replace(b64, '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split()))
        for k in files:
            if new[k] != files[k]: x = f'{h(files[k])}  {k}\n'; assert n.count(x) == 1, k; n = n.replace(x, f'{h(new[k])}  {k}\n'); rep.append(f'arm: digest of {k}')
    for x, y, w in ((J, K, 'job folder'), ('=ndp_n1zero118"', '=ndp07_reh"', 'session name'), ('-s ndp_n1zero118 ', '-s ndp07_reh ', 'session name'), ('session ndp_n1zero118 exists', 'session ndp07_reh exists', 'session name')): rep.append(f'{name}: {w} places {n.count(x)}'); n = n.replace(x, y)
    return n


S = {n: standin(n) for n in ('arm', 'again', 'yield', 'progress')}; x = '  lists/s20.txt'; assert S['arm'].count(x) == 1 and h(new['lists/s20.txt']) != h(new['lists/s21.txt']); spoiled = S['arm'].replace(K, K + '_spoiled').replace(x, '  lists/s21.txt'); R = f'{K}_scripts'
out = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1187 section 3: rehearsal of the scripts of the NDPNet zero N1 job of seed 07 on 118, processor only, two-window shards, no labels. No process on a card. Deletes nothing.
R={R}; K={K}; V={V}; B={B}; for d in $R $K $V $B {D}; do test -e $d && {{ echo REFUSED $d; exit 1; }}; done; mkdir -p $R $V $B
echo 'x JOB_START session b pid 2' > $V/job.log
''' + ''.join(f"base64 -d > $R/{n}.sh <<'B64X'\n{base64.encodebytes(s.encode()).decode()}B64X\n" for n, s in {**S, 'spoiled': spoiled}.items()) + f'''
run() {{ echo "== $1 ($2)"; bash $R/$1.sh 2>&1 | cut -c1-330; echo "EXIT ${{PIPESTATUS[0]}}"; }}
until_log() {{ for i in $(seq $3); do [ "$(grep -c "$1" $K/job.log)" -ge "$2" ] && return 0; sleep 3; done; echo "NOT_SEEN $1"; }}
run spoiled "one listed digest belongs to another file: must refuse"; run arm "must start and wait for the end of zero N2"; run arm "second time: must refuse"
mkdir -p $K/done; echo "x marked by the rehearsal" > $K/done/total_20261007; for k in $(seq -w 12 47); do echo "x marked by the rehearsal" > $K/done/20261007_s$k; done; ls $K/done | grep -c _s
echo 'x JOB_START session s pid 7' > $B/job.log; echo 'x JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0 free 1 ; nothing else is started' >> $V/job.log; date -Is > $V/FINISHED_36
until_log "START_CHECK gpu[01] rc=0" 2 100; until_log "SHARD_START 20261007" 1 20; echo "== the subset job wants the cards"; date -Is | tee $B/WANTS_CARDS; until_log "GIVES_WAY before" 1 100; sleep 45; ls $K/done | grep -c _s; sleep 9; ls $K/done | grep -c _s; grep -c "SHARD_START 20261007" $K/job.log; echo "== the subset job has ended"; echo 'x JOB_END lanes rc 0 0 shards done 288 of 288 seeds read again 3 of 3 free 1 ; nothing else is started' >> $B/job.log; until_log "GOES_ON with" 1 20; until_log "SHARD_START 20261007" 4 40
run yield "what runs is finished, nothing new is started"; until_log " JOB_END " 1 100; tail -3 $K/job.log | cut -c1-260; ls $K/done | grep -c _s; run again "YIELD is there: must refuse"; mv -n $K/YIELD $K/YIELD_ended; echo "== left before the second start"; ls $K/done | grep -c _s; run again "must do what is left"; until_log " JOB_END " 2 100; ls $K/done | grep -c _s; run progress "must print"
echo "== whole log"; cut -c1-420 $K/job.log; ls $K/runs $K/records; ls $K/FINISHED_48; find {D} -type f | wc -l; find {D} -name '*part*' | wc -l
tmux ls; du -sh $K; tail -2 /home/thsxw/dense_main118_20261214/job.log | cut -c1-150; date -Is
'''
(H / f'scripts/rehearse118_ndp07_{rr}.sh').open('xb').write(out.encode()); (H / f'outputs/REHEARSAL_{rr}_REPLACED.txt').open('xb').write(('\n'.join(rep) + '\n').encode()); print('\n'.join(rep)); print(h(out.encode()))
