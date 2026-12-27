"""Builds scripts/{arm,again,progress,yield}243_n2_06_<NN>.sh and PLAN_DIGESTS_ARM_<NN>.txt: the switch from zero N1 to zero N2 of NDPNet seed 06 on 243. New files only. Usage: make_arm.py <NN>"""
import base64, hashlib, json, sys, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; T5 = H.parents[1]; nn = sys.argv[1]; h = lambda b: hashlib.sha256(b).hexdigest(); J = '/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243'; W = J + '/switch_n2_06'
F = {'switch_n2_06.sh': (H / 'code/switch_n2_06.sh').read_bytes(), 'config_N2_06.json': (H / 'code/config_N2_06.json').read_bytes(), 'again243_n1_02.sh': (T5 / 'cl1185_approval_243_n1zero_frames_and_118_plan/files/again243_n1_02.sh').read_bytes()}; assert h(F['again243_n1_02.sh']) == '1f6fdc318dc0c6e24d13174811aac5114103367273c8ff7cf84dd95999214416' and not any(b'\r' in b for b in F.values())
c = json.loads(F['config_N2_06.json']); assert c['product'] == 'N2' and c['order'] == [20261006] and len(c['trial']) == 1; sums = ''.join(f'{h(b)}  {k}\n' for k, b in sorted(F.items()))
(H / f'PLAN_DIGESTS_ARM_{nn}.txt').open('x', newline='\n').write(f'recorded {time.strftime("%Y-%m-%dT%H:%M:%S%z")} before the first run of this set; processes {c["trial"][0]}\n{sums}')
smi = 'nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader\n'; put = lambda n, t: (H / f'scripts/{n}243_n2_06_{nn}.sh').open('xb').write(t.encode())
start = '''tmux new-session -d -s cl1187_switch "bash $W/switch_n2_06.sh >> $J/switch_n2_06.log 2>&1"; sleep 10; tmux ls; tail -5 $J/switch_n2_06.log | cut -c1-300; tail -2 $J/job_N1.log | cut -c1-200; date -Is
'''
head = f'''set -eu
J={J}; W={W}; date -Is
if tmux has-session -t "=cl1187_switch" 2>/dev/null; then echo "REFUSED: session cl1187_switch exists"; exit 1; fi
(cd $J; sha256sum -c --quiet SUMS) || {{ echo "REFUSED: a program of the job differs"; exit 1; }}; echo "505b1690c35852053f81382453a479aac523da92f510cc2a536fbc255c1e16a1  $J/SUMS" | sha256sum -c --quiet || {{ echo "REFUSED: SUMS is not the approved one"; exit 1; }}
'''
put('arm', smi + '''# CL1187 section 4 on 243: hangs up the switch that gives the card from the zero-amplitude arm N1 to the zero-amplitude arm N2 of NDPNet seed 06 when N1 of this seed is complete, and back afterwards. Only after approval by this file's SHA-256. No labels, amplitude 0. Deletes nothing, signals nothing.
''' + head + '''if test -e "$W"; then echo "REFUSED: $W exists"; exit 1; fi; mkdir "$W"; cd "$W"
''' + ''.join(f"base64 -d > {k} <<'B64'\n{base64.encodebytes(b).decode()}B64\n" for k, b in F.items()) + f'''cat > SUMS <<'SUMS'
{sums}SUMS
sha256sum -c --quiet SUMS; echo "DIGESTS_OK {len(F)} files"; {c["python"]} -B $J/code/runner.py $W/config_N2_06.json check | cut -c1-300
''' + start)
put('again', smi + '''# starts the same switch again after it ended; what is done is skipped. A YIELD file must be renamed first by whoever gives the card back.
''' + head + '''(cd $W; sha256sum -c --quiet SUMS) || { echo "REFUSED: a file of the switch differs"; exit 1; }; if test -e $J/YIELD; then echo "REFUSED: YIELD exists"; exit 1; fi
''' + start)
put('yield', smi + f'''# gives the card back, whichever of the two jobs is at work: shards at work are finished and checked, then nothing new is started, also not by the switch. Stops no process.
set -eu
date -Is > {J}/YIELD; echo "YIELD $(cat {J}/YIELD)"; tail -2 {J}/switch_n2_06.log | cut -c1-300
''')
put('progress', smi + f'''# read only: switch, zero N2 and zero N1 of 243; counts and readings, no predictions
J={J}; echo "NOW $(date -Is)"; df -B1 --output=avail /mnt/disk1 | tail -1; ls $J/YIELD 2>/dev/null; tail -8 $J/switch_n2_06.log | cut -c1-400
for k in N2_20261006 N1_20261006 N1_20261007 N1_20261008; do echo "$k done $(ls $J/done | grep -c $k) of 48"; done; for f in job_N2_06 job_N1; do echo "== $f"; grep " GATE_R_HIT \\| RATE \\| SEED_DONE \\| CARD_MEMORY\\| JOB_" $J/$f.log 2>/dev/null | tail -8 | cut -c1-400; tail -2 $J/$f.log 2>/dev/null | cut -c1-300; done; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader; tmux ls
''')
for n in ('arm', 'again', 'yield', 'progress'): p = H / f'scripts/{n}243_n2_06_{nn}.sh'; print(h(p.read_bytes()), p.name, p.stat().st_size)
