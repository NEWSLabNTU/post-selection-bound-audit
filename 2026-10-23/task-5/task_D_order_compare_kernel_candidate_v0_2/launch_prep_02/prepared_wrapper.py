"""Prepared, not executed, wrapper for a separately authorized future launch.

It records the unchanged validation entry and handles a pre-output failure without
assuming that the case directory exists. This file performs no work unless called
with ``--execute``. It never creates or alters approval semantics.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
APPROVAL = HERE / 'APPROVAL_ASCII.json'
TRANSPORT = HERE / 'TRANSPORT_ASCII.json'
OUTPUT = ROOT / 'execution_02'

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def case_summary(path):
    path = Path(path)
    if not path.exists():
        return {'state': 'NOT_REACHED', 'case_directories': []}
    return {'state': 'PRESENT',
            'case_directories': [p.name for p in sorted(path.iterdir()) if p.is_dir()]}

def prior_failure_summary(execution):
    execution = Path(execution)
    exit_record = json.loads((execution / 'ENTRY_EXIT.json').read_text(encoding='utf-8'))
    stderr = execution / 'entry.stderr'
    result = {'entry_exit': exit_record, 'entry_stderr_sha256': sha(stderr),
              'entry_stderr_bytes': stderr.stat().st_size}
    result.update(case_summary(execution / 'cases'))
    return result

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--execute', action='store_true')
    args = parser.parse_args()
    if not args.execute:
        parser.error('separate future authorization required: --execute not supplied')
    if OUTPUT.exists():
        raise FileExistsError('new execution_02 required')
    argv = [sys.executable, '-B', '-S', str(ROOT / 'validation_entry.py'),
            '--approval', str(APPROVAL), '--transport', str(TRANSPORT),
            '--output', str(OUTPUT / 'cases')]
    OUTPUT.mkdir(parents=False)
    started = time.time_ns()
    child = subprocess.Popen(argv, cwd=str(ROOT), stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, close_fds=True,
        creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
    out, err = child.communicate(timeout=615)
    (OUTPUT / 'entry.stdout').write_bytes(out)
    (OUTPUT / 'entry.stderr').write_bytes(err)
    summary = {'entry_exit': child.returncode, 'started_ns': started,
               'finished_ns': time.time_ns(), 'stdout_sha256': hashlib.sha256(out).hexdigest(),
               'stderr_sha256': hashlib.sha256(err).hexdigest(), 'no_retry': True}
    summary.update(case_summary(OUTPUT / 'cases'))
    (OUTPUT / 'SUMMARY.json').write_text(json.dumps(summary, indent=2), encoding='ascii')
    print(json.dumps(summary))
    return child.returncode

if __name__ == '__main__':
    raise SystemExit(main())
