"""CL307 rehearsal-only line coverage of the CL307 sources (enabled by CL307_COV=1; never in the formal run).

Records (file basename, line) pairs executed in this process for files whose basename starts with 'cl307_' and writes
STAND-IN_coverage_<role>.json (line numbers only) into DIR at exit.  Lines run only inside forked pool workers are not
recorded (workers leave with os._exit); the report says so.
"""
import atexit
import json
import os
import sys
import threading

_HITS = {}


def _tracer(frame, event, arg):
    fn = frame.f_code.co_filename
    b = os.path.basename(fn)
    if not b.startswith('cl307_') or b == 'cl307_cov.py':
        return None
    s = _HITS.setdefault(b, set())
    s.add(frame.f_lineno)

    def local(fr, ev, a):
        if ev == 'line':
            s.add(fr.f_lineno)
        return local
    return local


def start(role, out_dir):
    if os.environ.get('CL307_COV') != '1':
        return False
    path = os.path.join(out_dir, 'STAND-IN_coverage_%s.json' % role)

    def dump():
        try:
            with open(path, 'x', encoding='utf-8') as f:
                json.dump({k: sorted(v) for k, v in _HITS.items()}, f)
        except OSError:
            pass
    atexit.register(dump)
    sys.settrace(_tracer)
    threading.settrace(_tracer)
    caller = sys._getframe(1)                    # the already running main() frame: trace its remaining lines too
    b = os.path.basename(caller.f_code.co_filename)
    if b.startswith('cl307_'):
        s = _HITS.setdefault(b, set())

        def local(fr, ev, a):
            if ev == 'line':
                s.add(fr.f_lineno)
            return local
        caller.f_trace = local
    start.dump = dump
    return True
