# CL1014-04 check T0 on 142 (read-only, venv310): scalar_argsort against 142's default np.argsort on the fixed
# tie-heavy cases, and the tie probe. Writes nothing.
set -u
export LC_ALL=C
echo "CLOCK_START $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used --format=csv
/home/thsxw/cl464/venv310/bin/python -I -B - <<'PY'
import sys, types
SA = r"""__SA__"""
ST = r"""__ST__"""
m = types.ModuleType('scalar_argsort'); exec(compile(SA, 'scalar_argsort.py', 'exec'), m.__dict__); sys.modules['scalar_argsort'] = m
sys.argv = ['selftest_argsort.py']
exec(compile(ST, 'selftest_argsort.py', 'exec'), {'__name__': '__main__'})
PY
echo "PY_RC $?"
echo "CLOCK_END $(date '+%F %T %z')"
