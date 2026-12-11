"""CL v0.83.4 (derived from tests_v0833/check_untouched.py): the directories this task must not change (prompt §0, §3),
against the full SHA snapshot taken at the start of this task (evidence/START_SNAPSHOT.sha256, sha256sum format,
relative to T5) and their own bound records:
  cl75_driver_v4    138 files, the erratum ERRATUM_SERIAL_RUN_REPORT_v4_r1.md ad8b49f5... among them;
  cl83_driver_v4_1  (the config b8515647), cl81_c2_resume (the provenance file 3dd2951a), cl83_1_c2_tools,
  cl83_2_c2_tools   with evidence/deploy/attempt_01 (6 files, PRIOR_ATTEMPT), cl83_stage_b,
  cl83_3_c2_tools   with evidence/deploy/attempt_01 (6 files, V833_ATTEMPT) and its three tools, cl83_3_stage_b.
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

DIRS = ('cl75_driver_v4', 'cl83_driver_v4_1', 'cl81_c2_resume', 'cl83_1_c2_tools', 'cl83_2_c2_tools', 'cl83_stage_b', 'cl83_3_c2_tools',
        'cl83_3_stage_b')
BOUND = {'cl75_driver_v4/ERRATUM_SERIAL_RUN_REPORT_v4_r1.md': 'ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016',
         'cl83_driver_v4_1/config/SERIAL_CONFIG_C2_v4_1_DRAFT.json': 'b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f',
         'cl81_c2_resume/SERIAL_CONFIG_C2_DRAFT.json': '3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02',
         'cl83_3_c2_tools/REPORT.md': '76e78c94f6bba6d3d69e3550b89afb8279340f436aff6988bb236770ac548dc9',
         'cl83_3_c2_tools/remote_c2_v4_1.py': 'a74baa8d86fcb4ab26342bb363eb1346246f4c7d2e921e7da98ef5dc66333dda',
         'cl83_3_c2_tools/run_c2_v4_1.py': 'fd78d1d8f92e4bb28f0f721fa54e6044a66bbeb8157b010629f4c5229137b5a8',
         'cl83_3_c2_tools/poll_c2.py': '543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21',
         'cl83_3_c2_tools/PROMPT_CL_v0_83_3_c2_tools_patch_local.md': '78dc6b2772dfd6fc991b4a1649ba715750a259f4a9f4059c60bd22102f30d4f1',
         'cl83_3_c2_tools/APPROVAL_NOTE_CL_v0_83_3.md': 'b5b25c960935cf77cca5e2dc3da83007b847d42fed16f2ab0ed85e5453fcffc3',
         'cl83_3_stage_b/PROMPT_CL_v0_83_3_stage_B_deploy.md': 'b8713da8a3d08cb4dc54c035c70c7ce275d3d7e7b4c04c2bd929752a564f9bc7',
         'cl83_3_stage_b/APPROVAL_NOTE_CL_v0_83_3_stage_B.md': '6ba7c266e76798786cc76f7cff93f57f988151907316e0b17ac354b7a0f4a0f3',
         'cl83_3_stage_b/STAGE_B_REPORT.md': 'c22a1792e8357546d5f2e47087ee5f26672dbb98b4964ae8610900bd85a77039',
         'cl83_3_stage_b/STAGE_B_PROCESS_SCANS.jsonl': 'b7c355d22ff1f6276d0fb0b192b8a3cab4d084a6306022b3b26eb45a3fa91cb9',
         'cl83_2_c2_tools/run_c2_v4_1.py': '6940244a76497206ebbc9db1cc16314a4dd1bbd701cccd27b6a9955af0cd238c',
         **{'cl83_2_c2_tools/evidence/deploy/attempt_01/' + k: v for k, v in R.PRIOR_ATTEMPT.items()},
         **{'cl83_3_c2_tools/evidence/deploy/attempt_01/' + k: v for k, v in R.V833_ATTEMPT.items()}}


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
    for v in ('cl83_2_c2_tools', 'cl83_3_c2_tools'):
        out[v + '_evidence_entries'] = sorted(p.name for p in (T5 / v / 'evidence').iterdir())
        out[v + '_deploy_entries'] = sorted(p.name for p in (T5 / v / 'evidence/deploy').iterdir())
        ok &= out[v + '_deploy_entries'] == ['attempt_01']
    ok &= all(v['ok'] for v in out['bound'].values()) and out['cl75_driver_v4']['is_138_files']
    out['t5_pycache'] = sorted(p.relative_to(T5).as_posix() for p in T5.glob('*/__pycache__')) + \
        sorted(p.relative_to(T5).as_posix() for p in (T5 / 'cl83_4_c2_tools').rglob('__pycache__'))
    ok &= not out['t5_pycache']
    out['ok'] = ok
    print(json.dumps(out, indent=1))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
