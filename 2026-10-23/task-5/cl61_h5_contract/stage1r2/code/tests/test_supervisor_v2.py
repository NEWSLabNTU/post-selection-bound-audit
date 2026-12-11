"""Local test of supervisor.py v2: reap() records the worker's wait4 rusage and a summary of other reaped
processes; the rest of the file is byte-identical to stage 0 except the receipt schema and the two receipt
fields (checked by diff below).  os.wait4 is faked (Windows test host); the real call runs only on Linux."""
import difflib
import json
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.modules.setdefault('resource', types.ModuleType('resource'))  # Windows test host only
import supervisor as S  # noqa: E402

S0 = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\code\supervisor.py')


def ru(maxrss):
    return types.SimpleNamespace(ru_maxrss=maxrss, ru_utime=1.5, ru_stime=0.25, ru_minflt=10, ru_majflt=0,
                                 ru_inblock=8, ru_oublock=16)


def main():
    out = {}
    events = [(41, 0, ru(1000)), (7, 0, ru(5_000_000)), (42, 9, ru(3000)), (0, 0, None)]
    S.os.WNOHANG = getattr(S.os, 'WNOHANG', 1)  # Windows test host only
    S.os.wait4 = lambda pid, options: events.pop(0)
    S.os.waitstatus_to_exitcode = lambda status: 0 if status == 0 else -status
    state = {'worker_exit': None}
    S.reap(7, state)
    assert state['worker_exit'] == 0 and state['worker_rusage']['ru_maxrss_kib'] == 5_000_000
    assert state['other_reaped'] == {'count': 2, 'max_ru_maxrss_kib': 3000}
    out['reap_records_worker_rusage'] = state['worker_rusage']
    out['reap_other_summary'] = state['other_reaped']

    def raise_child(pid, options):
        raise ChildProcessError
    S.os.wait4 = raise_child
    state2 = {'worker_exit': None}
    S.reap(7, state2)
    assert 'worker_rusage' not in state2
    out['no_children_returns'] = True

    v1 = S0.read_text(encoding='utf-8').splitlines()
    v2 = (HERE.parent / 'supervisor.py').read_text(encoding='utf-8').splitlines()
    changed = [l for l in difflib.unified_diff(v1, v2, lineterm='', n=0) if l[:1] in '+-' and not l.startswith(('+++', '---'))]
    removed = [l for l in changed if l.startswith('-')]
    assert removed == ["-            pid, status = os.waitpid(-1, os.WNOHANG)",
                       "-    receipt = {'schema': 'cl61-supervisor-receipt-v1', 'plan_path': plan_path,",
                       "-                   worker_stdout=tail(out_path), worker_stderr=tail(err_path), sampled=peak)"], removed
    out['diff_vs_stage0'] = {'removed_lines': len(removed), 'added_lines': len(changed) - len(removed)}
    out['status'] = 'PASS'
    print(json.dumps(out, sort_keys=True))


if __name__ == '__main__':
    main()
