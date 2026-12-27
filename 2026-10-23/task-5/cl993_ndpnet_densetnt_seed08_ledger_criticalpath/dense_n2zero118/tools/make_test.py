"""Build scripts/test118_r6_<n>.sh: puts the programs under the released folder dense_main118_20261214/n2prep/code_<n> and runs test_r6_118.py there; CPU only."""
import base64, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; n = sys.argv[1]; F = {'n0_ledger_r6.py': H / 'code/n0_ledger_r6.py', 'check_n2.py': H / 'code/check_n2.py', 'test_r6_118.py': H / 'code/test_r6_118.py'}
s = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1175 section 3 item 4: known-answer test of entry r6 and its check on 118; CPU, two windows, no labels; writes only under {{Q}}
set -eu
Q=/home/thsxw/dense_main118_20261214/n2prep; C=$Q/code_{n}; T=$Q/tmp; test -e $C && {{ echo REFUSED_exists; exit 1; }}; mkdir -p $C $T; cp /home/thsxw/dense_main118_20261214/code/n0_ledger_r4.py $C/
'''.replace('{Q}', '/home/thsxw/dense_main118_20261214/n2prep') + ''.join(f"base64 -d > $C/{k} <<'B64'\n{base64.encodebytes(p.read_bytes()).decode()}B64\n" for k, p in F.items()) + f'''sha256sum $C/*.py; Z=/home/thsxw/dense_n1zero118_20261213
export CUDA_VISIBLE_DEVICES= TMPDIR=$T XDG_CACHE_HOME=$T XDG_CONFIG_HOME=$T MPLCONFIGDIR=$T TORCH_HOME=$T PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 N0_MAIN_ENTRY=$Z/entry N0_SOURCES=$Z/sources
cd $T; nice -n 15 /home/thsxw/cl820/cl823/venv/bin/python -B $C/test_r6_118.py $C $Q/test_{n} || echo "EXIT $?"; du -sh $Q; df -B1 --output=avail / | tail -1
'''
(H / f'scripts/test118_r6_{n}.sh').open('xb').write(s.encode()); print('ok')
