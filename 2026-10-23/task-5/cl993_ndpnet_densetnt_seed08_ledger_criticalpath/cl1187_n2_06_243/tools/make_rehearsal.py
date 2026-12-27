"""Build scripts/rehearse243_<RR>.sh. Usage: make_rehearsal.py <NN of the four scripts> <folder tests/t06_XX on 243 whose standin/good is the pattern> <RR>"""
import base64, hashlib, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; nn, src, rr = sys.argv[1:4]; F = {f'{n}243_n2_06_{nn}.sh': (H / f'scripts/{n}243_n2_06_{nn}.sh').read_bytes() for n in ('arm', 'again', 'yield', 'progress')}; F['rehearse.py'] = (H / 'tools/rehearse.py').read_bytes()
s = f'''nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1187 section 4 on 243: rehearsal of the scripts of the switch with stand-in forwards. CPU, no card, no labels. Writes only under tests/t07_{rr}.
set -eu; J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; T=$J/tests/t07_{rr}; test -e $T && {{ echo REFUSED_exists; exit 1; }}; mkdir $T; cd $T
''' + ''.join(f"base64 -d > {k} <<'B64X'\n{base64.encodebytes(b).decode()}B64X\n" for k, b in F.items()) + f'''sha256sum -c --quiet - <<'SUMS' && echo DIGESTS_OK
''' + ''.join(f'{hashlib.sha256(b).hexdigest()}  {k}\n' for k, b in F.items()) + f'''SUMS
set +e; CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 TMPDIR=$J/tmp nice -n 10 /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python -B rehearse.py $T {nn} $J/tests/{src}/standin/good $T/run 2>&1; echo "EXIT_REHEARSAL $?"; tmux ls; date -Is
'''
(H / f'scripts/rehearse243_{rr}.sh').open('xb').write(s.encode()); print(hashlib.sha256(s.encode()).hexdigest(), len(s))
