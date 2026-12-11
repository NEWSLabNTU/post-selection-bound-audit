"""CL v0.88.1 closing checks, local and read only outside this directory.  Writes DIFF_tools_v0834_to_v0881.diff and
evidence/final_manifest.json: the unified diffs of the three tools, the stdin SHA of each mode, the full SHA of every file here
(REPORT.md and the manifest itself excepted), and the untouched check: no file or directory outside cl88_1_c2r_tools under task-5
modified after this approval note was saved, no __pycache__ created there or here.  Run after verify_inputs.py."""
import difflib
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
sys.path.insert(0, str(TOOLS))
import run_c2r_v4_1 as R  # noqa: E402

NOTE = TOOLS / 'APPROVAL_NOTE_CL_v0_88_1.md'
PAIRS = (('remote_c2_v4_1.py', 'remote_c2r_v4_1.py'), ('run_c2_v4_1.py', 'run_c2r_v4_1.py'), ('poll_c2.py', 'poll_c2r.py'))
SKIP = {'REPORT.md', 'final_manifest.json'}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    chunks = []
    stats = {}
    for old, new in PAIRS:
        a = (T5 / 'cl83_4_c2_tools' / old).read_text(encoding='utf-8').splitlines(True)
        b = (TOOLS / new).read_text(encoding='utf-8').splitlines(True)
        d = list(difflib.unified_diff(a, b, 'cl83_4_c2_tools/' + old, 'cl88_1_c2r_tools/' + new, n=2))
        chunks += d
        stats[new] = {'added': sum(1 for x in d if x.startswith('+') and not x.startswith('+++')), 'removed': sum(1 for x in d if x.startswith('-') and not x.startswith('---'))}
    (TOOLS / 'DIFF_tools_v0834_to_v0881.diff').write_bytes(''.join(chunks).encode('utf-8'))
    limit = NOTE.stat().st_mtime
    newer, pyc = [], []
    for p in T5.rglob('*'):
        try:
            if TOOLS in p.parents or p == TOOLS:
                if p.name == '__pycache__':
                    pyc.append(str(p.relative_to(T5)))
                continue
            st = p.stat()
        except OSError:
            continue
        if st.st_mtime > limit and not p.is_dir():
            newer.append(str(p.relative_to(T5)))
        if p.name == '__pycache__' and st.st_mtime > limit:
            pyc.append(str(p.relative_to(T5)))
    files = {p.relative_to(TOOLS).as_posix(): {'sha256': sha(p.read_bytes()), 'bytes': p.stat().st_size}
             for p in sorted(TOOLS.rglob('*')) if p.is_file() and p.name not in SKIP}
    out = {'tool_diff_stats': stats, 'stdin_sha256': {m: sha(R.script_for(R.build_payload(m))) for m in R.APPROVALS},
           'remote_targets': {n: {'path': '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/' + n, 'local': str(R.B[k][0].relative_to(TOOLS)), 'sha256': R.B[k][1], 'bytes': R.B[k][0].stat().st_size}
                              for n, k in R.NEW_FILES},
           'untouched': {'modified_after_approval_note_outside_this_dir': newer, 'pycache_created': pyc},
           'local_checks': {'provenance': R.provenance_problems()[0], 'c2r_local': R.c2r_local_problems(), 'history': R.history_problems()[0]}, 'files': files}
    (TOOLS / 'evidence' / 'final_manifest.json').write_bytes(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False).encode('utf-8'))
    print(json.dumps({k: out[k] for k in ('tool_diff_stats', 'stdin_sha256', 'remote_targets', 'untouched', 'local_checks')}, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
