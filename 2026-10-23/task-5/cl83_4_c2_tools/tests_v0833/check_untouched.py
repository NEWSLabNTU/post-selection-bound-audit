"""CL v0.83.3: the directories this task must not change (prompt §0, §3), against the full SHA snapshot taken at the
start of this task (evidence/START_SNAPSHOT.sha256, sha256sum format, relative to T5) and their own bound records:
  cl75_driver_v4    138 files, the erratum ERRATUM_SERIAL_RUN_REPORT_v4_r1.md ad8b49f5... among them;
  cl83_driver_v4_1, cl81_c2_resume, cl83_1_c2_tools, cl83_stage_b;
  cl83_2_c2_tools   with evidence/deploy/attempt_01 (its 6 files against the SHAs bound in prompt §0 / the runner).
Every directory: identical to the snapshot (same file set, same bytes), no __pycache__.
argv: <START_SNAPSHOT.sha256>"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(TOOLS))
import run_c2_v4_1 as R  # noqa: E402

DIRS = ('cl75_driver_v4', 'cl83_driver_v4_1', 'cl81_c2_resume', 'cl83_1_c2_tools', 'cl83_2_c2_tools', 'cl83_stage_b')
BOUND = {'cl75_driver_v4/ERRATUM_SERIAL_RUN_REPORT_v4_r1.md': 'ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016',
         'cl83_2_c2_tools/REPORT.md': 'd77ed128c28d58e9f0ed38ccf9685a3c73040bd9978382808f9c86a871bf8cbc',
         'cl83_2_c2_tools/remote_c2_v4_1.py': '98b5b31dc78b7c80a648ed3ffd9d3bdec25520e511edc4a8de9892804e44d907',
         'cl83_2_c2_tools/run_c2_v4_1.py': '6940244a76497206ebbc9db1cc16314a4dd1bbd701cccd27b6a9955af0cd238c',
         'cl83_2_c2_tools/poll_c2.py': '543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21',
         'cl83_stage_b/STAGE_B_REPORT.md': '01a31cd619d2b0da970f870c631c9884c0ac7e2543c6cce35e53e84a6e6b903d',
         'cl83_stage_b/STAGE_B_process_scan_pre_deploy.jsonl': 'ca1b65e475caff46d237b46613232b784d26964fa5a0eaada209482d06092ee3',
         'cl83_1_c2_tools/REPORT.md': '29e6b165bbf28a46a2fc765dc659ccf235476c541bfcfccbe2f85279ea472f2f',
         **{'cl83_2_c2_tools/evidence/deploy/attempt_01/' + k: v for k, v in R.PRIOR_ATTEMPT.items()}}


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main(argv):
    snap = {}
    for line in Path(argv[1]).read_text(encoding='utf-8').splitlines():
        h, p = line.split(' ', 1)
        snap[p.lstrip('*').strip()] = h
    out, ok = {}, True
    for d in DIRS:
        now = {p.relative_to(T5).as_posix(): sha(p) for p in sorted((T5 / d).rglob('*')) if p.is_file()}
        old = {k: v for k, v in snap.items() if k.startswith(d + '/')}
        pyc = sorted(p.relative_to(T5).as_posix() for p in (T5 / d).rglob('__pycache__'))
        r = {'files_now': len(now), 'files_in_start_snapshot': len(old), 'identical': now == old,
             'changed': sorted(k for k in old if k in now and now[k] != old[k]), 'missing': sorted(set(old) - set(now)),
             'new': sorted(set(now) - set(old)), 'pycache': pyc}
        ok &= r['identical'] and not pyc
        out[d] = r
    out['bound'] = {k: {'sha256': sha(T5 / k), 'ok': sha(T5 / k) == v} for k, v in BOUND.items()}
    out['cl75_driver_v4']['is_138_files'] = out['cl75_driver_v4']['files_now'] == 138
    out['cl83_2_c2_tools_evidence_entries'] = sorted(p.name for p in (T5 / 'cl83_2_c2_tools/evidence').iterdir())
    out['cl83_2_c2_tools_deploy_entries'] = sorted(p.name for p in (T5 / 'cl83_2_c2_tools/evidence/deploy').iterdir())
    ok &= all(v['ok'] for v in out['bound'].values()) and out['cl75_driver_v4']['is_138_files']
    ok &= out['cl83_2_c2_tools_deploy_entries'] == ['attempt_01']
    out['t5_pycache'] = sorted(p.relative_to(T5).as_posix() for p in T5.glob('*/__pycache__')) + \
        sorted(p.relative_to(T5).as_posix() for p in (T5 / 'cl83_3_c2_tools').rglob('__pycache__'))
    ok &= not out['t5_pycache']
    out['ok'] = ok
    print(json.dumps(out, indent=1))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
