# CL992-S3 phase B: build the read-only 142 run of the P5 producer (S3_PRINT_ONLY=1) before anything is written in
# phase B.  The three modules (s3_paths_wf.py, phase A s3_guard.py, s3_config_wf.py) travel base64-encoded inside the
# script and are executed from memory (types.ModuleType + exec), so nothing is written on 142: no code copy, no byte
# code (-B, PYTHONDONTWRITEBYTECODE), no output file (print-only); the guard refuses any write outside womd_v1, which does
# not exist.  Each module's SHA-256 is printed on 142 from the bytes executed.  S3_RUN=full, S3_SHARD=00008.
# usage: python -I -B make_p5_print_142.py SCRIPTS_DIR PHASE_A_SCRIPTS_DIR OUT_SCRIPT
import base64, hashlib, sys
from pathlib import Path


def main(sd, pad, out):
    mods = [('s3_paths_wf', Path(sd) / 's3_paths_wf.py'), ('s3_guard', Path(pad) / 's3_guard.py'), ('s3_config_wf', Path(sd) / 's3_config_wf.py')]
    lines = ['nvidia-smi -L', 'set -u', 'export LC_ALL=C CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=',
             'export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1', "date '+%F %T %z'",
             'test ! -e /tmp3/thsxw_wf/womd_v1 && echo "womd_v1 absent (expected before phase B writes)"', 'cd /',
             "nice -n 19 /home/thsxw/cl464/venv310/bin/python -I -B - <<'PYEOF'",
             'import base64, hashlib, os, sys, types',
             "os.environ.update(S3_RUN='full', S3_SHARD='00008', S3_PRINT_ONLY='1')",
             'SRC = {}']
    for name, p in mods:
        b = p.read_bytes()
        print('EMBED %s %s %s' % (name, hashlib.sha256(b).hexdigest(), p))
        lines.append("SRC[%r] = %r" % (name, base64.b64encode(b).decode('ascii')))
    lines += ["for name in ('s3_paths_wf', 's3_guard', 's3_config_wf'):",
              '    b = base64.b64decode(SRC[name])',
              "    print('LOADED', name, hashlib.sha256(b).hexdigest(), flush=True)",
              '    m = types.ModuleType(name); sys.modules[name] = m',
              "    exec(compile(b, '<s3:%s.py>' % name, 'exec'), m.__dict__)",
              "sys.modules['s3_config_wf'].audit()",
              'PYEOF', 'echo "python rc=$?"',
              'test ! -e /tmp3/thsxw_wf/womd_v1 && echo "womd_v1 still absent"', "date '+%F %T %z'"]
    with open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    print('SCRIPT %s sha256=%s' % (out, hashlib.sha256(Path(out).read_bytes()).hexdigest()))


if __name__ == '__main__':
    main(*sys.argv[1:4])
