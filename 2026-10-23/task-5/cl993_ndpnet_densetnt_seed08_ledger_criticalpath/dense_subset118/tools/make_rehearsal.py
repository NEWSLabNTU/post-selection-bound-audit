"""Linux rehearsal of arm, again, yield, progress and the two baseline scripts of the subset job on 118, processor only, real model and real weights of the three seeds, under dense_checks118_20261214 and trial_rehearsal_<RR> on the lab drive.
Changed places are printed and kept in outputs/REHEARSAL_<RR>_REPLACED.txt: job folder, stand-in for the zero N2 folder, drive folder, session name, card names '-' (= processor) with 0 MiB wanted, the trial file (the same two windows on the processor), seven two-window shards.
All other shards and the three seed totals are marked done beforehand (the total has its own test). Usage: make_rehearsal.py <NN of arm> <RR>"""
import base64, gzip, hashlib, io, json, re, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; nn, rr = sys.argv[1:3]; J, C = '/home/thsxw/dense_subset118_20261214', '/home/thsxw/dense_checks118_20261214'; K, V = f'{C}/subset_rehearsal_{rr}', f'{C}/subset_rehearsal_{rr}_n2'; NAS = '/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_subset118'; h = lambda b: hashlib.sha256(b).hexdigest(); rep = []
a = (H / f'scripts/arm118_subset_{nn}.sh').read_text(encoding='utf-8'); b64 = re.search(r"<<'B64'\n(.*?)\nB64\n", a, re.S).group(1); t = tarfile.open(fileobj=io.BytesIO(gzip.decompress(base64.b64decode(b64)))); files = {m.name: t.extractfile(m).read() for m in t.getmembers()}; new = dict(files)
cpu = next(x for x in (CP / 'n0_entry/records/cl1187_read_cpu_trial_04').read_text(encoding='utf-8').splitlines() if x.startswith('{"rows_sha256"')); assert h(cpu.encode()) == 'b37af67dce6fc2ed3d1111080a864b9685de87fede408d9982b34d5a1b8599b4'; new['code/TRIAL.json'] = cpu.encode(); rep.append('TRIAL.json: the two windows on the processor instead of the cards')
s = files['code/subset_job.sh'].decode(); assert s.encode() == (H / 'code/subset_job.sh').read_bytes()
for x, y in ((f'J={J}; V=/home/thsxw/dense_n2zero118_20261214;', f'J={K}; V={V};'), (f'P={NAS}\n', f'P={NAS}/trial_rehearsal_{rr}\n'), ('GPU0=GPU-24d17003-cd42-7adc-fa80-2da689e6f151; GPU1=GPU-911e7491-9515-5b40-860a-2a3e24c60be8', 'GPU0=-; GPU1=-'), ('; NEED=4000', '; NEED=0')): assert s.count(x) == 1, x; s = s.replace(x, y); rep.append(f'subset_job.sh: {x.strip()} -> {y.strip()}')
new['code/subset_job.sh'] = s.encode(); TODO = ['20261006_t00', '20261006_t01', '20261006_t02', '20261007_t00', '20261007_t01', '20261008_t00', '20261008_t01']
for k in ('t00', 't01', 't02'): new[f'lists/{k}.txt'] = files['lists/two.txt']; rep.append(f'lists/{k}.txt: the two trial windows')
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as o:
    for k, b in sorted(new.items()): q = tarfile.TarInfo(k); q.size = len(b); q.mode = 0o644; o.addfile(q, io.BytesIO(b))
def standin(name):
    s = a if name == 'arm' else (H / f'scripts/{name}118_subset_{nn}.sh').read_text(encoding='utf-8'); n = s
    if name == 'arm':
        n = n.replace(b64, '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split()))
        for k in files:
            if new[k] != files[k]: x = f'{h(files[k])}  {k}\n'; assert n.count(x) == 1, k; n = n.replace(x, f'{h(new[k])}  {k}\n'); rep.append(f'arm: digest of {k}')
    for x, y, w in ((J, K, 'job folder'), ('=dense_subset118"', '=subset_reh"', 'session name'), ('-s dense_subset118 ', '-s subset_reh ', 'session name'), ('session dense_subset118 exists', 'session subset_reh exists', 'session name')): rep.append(f'{name}: {w} places {n.count(x)}'); n = n.replace(x, y)
    return n
N = ('arm', 'again', 'yield', 'progress', 'baseline_main118_', 'baseline_reader133_'); S = {n: standin(n) for n in N}; spoiled = S['arm'].replace(K, K + '_spoiled').replace('  lists/t03.txt', '  lists/t04.txt', 1); R = f'{C}/subset_rehearsal_{rr}_scripts'
tot = json.dumps({str(s): dict(rows=3150786, bitwise_equal=3150786, gate_v=dict(rows_not_equal=0, windows_not_equal=0)) for s in (20261006, 20261007, 20261008)} | dict(bad=[], exit=0), indent=1)
out = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1187 section 2 item 6: rehearsal of the scripts of the 0.1 m subset job on 118, processor only, two-window shards, no labels. No process on a card. Deletes nothing.
R={R}; K={K}; V={V}; for d in $R $K $V {NAS}/trial_rehearsal_{rr}; do test -e $d && {{ echo REFUSED $d; exit 1; }}; done; mkdir -p $R $V/sessions/b
echo 'x JOB_START session b pid 2' > $V/job.log; cat > $V/sessions/b/TOTAL.json <<'TOT'
{tot}
TOT
''' + ''.join(f"base64 -d > $R/{n}.sh <<'B64X'\n{base64.encodebytes(s.encode()).decode()}B64X\n" for n, s in {**S, 'spoiled': spoiled}.items()) + f'''
run() {{ echo "== $1 ($2)"; bash $R/$1.sh 2>&1 | cut -c1-330; echo "EXIT ${{PIPESTATUS[0]}}"; }}
until_log() {{ for i in $(seq $3); do [ "$(grep -c "$1" $K/job.log)" -ge "$2" ] && return 0; sleep 3; done; echo "NOT_SEEN $1"; }}
run spoiled "one listed digest belongs to another file: must refuse"; run arm "must start and wait for its three conditions"; run arm "second time: must refuse"
mkdir -p $K/done; for s in 20261006 20261007 20261008; do echo "x marked by the rehearsal" > $K/done/total_$s; for k in $(seq -w 0 95); do case " {' '.join(TODO)} " in *" ${{s}}_t$k "*) ;; *) echo "x marked by the rehearsal" > $K/done/${{s}}_t$k ;; esac; done; done; ls $K/done | grep -c _t
echo 'x JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0 free 1 ; nothing else is started' >> $V/job.log; date -Is > $V/FINISHED_36
run baseline_main118_ "the choice: must be written"; run baseline_reader133_ "a second choice: must refuse"; until_log "START_CHECK gpu[01] rc=0" 2 80; until_log "SHARD_START 2026100" 4 20
run yield "what runs is finished, nothing new is started"; until_log " JOB_END " 1 100; tail -4 $K/job.log | cut -c1-260; ls $K/done | grep -c _t; run again "YIELD is there: must refuse"; mv -n $K/YIELD $K/YIELD_ended; run again "must do the three that are left"; until_log " JOB_END " 2 100; run progress "must print"
echo "== whole log"; cut -c1-360 $K/job.log; ls $K/runs $K/records; ls $K/FINISHED_288 $K/WANTS_CARDS; find {NAS}/trial_rehearsal_{rr} -type f | wc -l; find {NAS}/trial_rehearsal_{rr} -name '*part*' | wc -l
grep -ho '"baseline": "[a-z0-9]*"' $K/specs/2026*.json | sort | uniq -c; tmux ls; du -sh $K; tail -2 /home/thsxw/dense_main118_20261214/job.log | cut -c1-150; date -Is
'''
(H / f'scripts/rehearse118_subset_{rr}.sh').open('xb').write(out.encode()); (H / f'outputs/REHEARSAL_{rr}_REPLACED.txt').open('xb').write(('\n'.join(rep) + '\n').encode()); print('\n'.join(rep)); print(h(out.encode()))
