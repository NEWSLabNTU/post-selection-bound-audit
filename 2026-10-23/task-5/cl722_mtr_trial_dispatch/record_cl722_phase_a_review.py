"""Keep the Phase A revisions and a narrowly scoped remote-command scan."""
import difflib
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
LOG = HERE.parent / 'cl447_wayformer_train_h5_build/remote/ssh142_log'


def revision_diff():
    pairs = (
        ('finalize_trial_bindings.py', 'finalize_trial_bindings_r2.py'),
        ('finalize_trial_bindings_r2.py', 'finalize_trial_bindings_r3.py'),
        ('trial_guard.py', 'trial_guard_r3.py'),
        ('trial_run.py', 'trial_run_r2.py'),
        ('trial_run_r2.py', 'trial_run_r3.py'),
        ('trial_run_r3.py', 'trial_run_r4.py'),
        ('trial_segment.sh', 'trial_segment_r2.sh'),
        ('trial_segment_r2.sh', 'trial_segment_r3.sh'),
        ('trial_segment_r3.sh', 'trial_segment_r4.sh'),
        (None, 'trial_formal_config.py'),
        (None, 'trial_import_route_r4.py'),
    )
    output = HERE / 'CL722_PHASE_A_REVIEW_REVISIONS_20261128.patch'
    with output.open('x', encoding='utf-8', newline='\n') as target:
        for old, new in pairs:
            baseline = [] if old is None else (HERE / old).read_text(encoding='utf-8').splitlines(keepends=True)
            edited = (HERE / new).read_text(encoding='utf-8').splitlines(keepends=True)
            target.writelines(difflib.unified_diff(baseline, edited, fromfile=old or '/dev/null', tofile=new))
    print(f'REVISION_DIFFS pairs={len(pairs)} path={output.name}')


def scan():
    requests = [LOG / f'{number:04}_10.2.15.142' / 'request.txt' for number in range(61, 68)]
    decoded = [HERE / name for name in (
        'finalize_trial_bindings_r3.py', 'trial_guard_r3.py', 'trial_run_r3.py', 'trial_segment_r3.sh',
        'trial_run_r4.py', 'trial_segment_r4.sh', 'trial_import_route_r4.py', 'check_142_trial_imports_r4.py',
    )]
    candidates = re.compile(r'(?m)(?:^\s*(?:rm|mv|kill|pkill|killall|sudo)\s|\b(?:unlink|rmtree)\s*\()')
    results = []
    scanned = requests + decoded
    for path in scanned:
        text = path.read_text(encoding='utf-8')
        for line_number, line in enumerate(text.splitlines(), 1):
            if candidates.search(line):
                results.append(f'{path.relative_to(HERE.parent)}:{line_number}: {line.strip()}')
    output = HERE / 'CL722_PHASE_A_COMMAND_SCAN_20261128.txt'
    with output.open('x', encoding='utf-8', newline='\n') as target:
        print('SOURCE Codex tool-call record plus the exact request bodies and decoded upload sources.', file=target)
        for path in scanned:
            print(f'SCANNED {path.relative_to(HERE.parent)}', file=target)
        for line in results:
            print(f'CANDIDATE {line}', file=target)
        print(f'CL722_PHASE_A_SCAN files={len(scanned)} destructive_command_candidates={len(results)}', file=target)
        print('Manual: setsid started the task-owned smoke and timeout bounded that task process.', file=target)
        print('Manual: earlier relay, agent cleanup and preparation are covered by the prior stop and review records.', file=target)
        print('Scan excludes runtime third-party library bodies and source code merely read as evidence.', file=target)
    print(f'CL722_PHASE_A_SCAN files={len(scanned)} destructive_command_candidates={len(results)}')


if __name__ == '__main__':
    revision_diff()
    scan()
