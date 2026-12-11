"""Native controller call graph with a temporary Linux journal handle and crash injection only."""
import test_support as TS
import contextlib
import fcntl
import os
from pathlib import Path
import sys

task=Path(os.environ['CL286_TEST_LOCAL_TASK'])
assert any(task.resolve().is_relative_to(root) for root in
           ((TS.TASK/'amendment04_work').resolve(),Path('/tmp/cl286_amendment04_tests')))
sys.path.insert(0,str(task/'amendment04'))
import cl286_controller as CT

@contextlib.contextmanager
def exclusive(path):
    with Path(path).open('r+b') as stream:
        fcntl.flock(stream,fcntl.LOCK_EX)
        yield stream

CT.exclusive_writer=exclusive
original_record=CT.local_record
def record(path,value):
    if os.environ.get('CL286_TEST_SCENARIO')=='proof_crash' and Path(path).name.endswith('.ack_confirmed.json'):
        control=Path(os.environ['CL286_TEST_CONTROL_DIR'])
        if not (control/'crashed').exists():
            (control/'crashed').write_text('remote ack already persisted, local confirmation not written\n')
            os._exit(79)
    return original_record(path,value)
CT.local_record=record

if __name__=='__main__':raise SystemExit(CT.main())
