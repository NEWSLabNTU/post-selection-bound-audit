"""Which lines of the program run, and which of them after the labels of a seed are open. Test only; PC, python 3.12 (sys.monitoring).
As the module of a made-up release it stands in front of hooks41.py (args.inner) and writes args.trace/<step>_<pid>.json when the process ends:
{"before": [[file, line], ...], "after": [...]}. "after" begins where the label source is scanned; in the joint step everything is after.
As a program: trace47.py <out.json> <script> <its arguments ...> runs one acceptance program by itself; all its lines are after."""
import atexit
import importlib.util
import json
import os
import runpy
import sys
from pathlib import Path

CODE = os.path.normcase(str(Path(__file__).resolve().parent.parent / 'code')) + os.sep
SEEN, STATE = dict(before=set(), after=set()), ['before']


def watch(out):
    m = sys.monitoring
    m.use_tool_id(3, 'trace47')

    def line(code, n):
        f = os.path.normcase(os.path.abspath(code.co_filename)) if code.co_filename.endswith('.py') else ''
        if f.startswith(CODE):
            SEEN[STATE[0]].add((f[len(CODE):].replace('\\', '/'), n))
        return m.DISABLE
    m.register_callback(3, m.events.LINE, line)
    m.set_events(3, m.events.LINE)
    atexit.register(lambda: Path(out).write_text(json.dumps({k: sorted(v) for k, v in SEEN.items()}), 'utf-8'))


def opened():
    if STATE[0] == 'before':
        STATE[0] = 'after'
        sys.monitoring.restart_events()


def files(doc, step):
    a = doc['rehearsal']['args']
    if a.get('trace'):
        watch(Path(a['trace']) / ('%s_%d.json' % (step, os.getpid())))
        if step == 'joint':
            opened()
        else:
            import labels41
            for kind in (labels41.MadeUp, labels41.Converted):
                def scan(self, rows, right=kind.scan):
                    opened()
                    return right(self, rows)
                kind.scan = scan
    spec = importlib.util.spec_from_file_location('hooks41_inner', a['inner'])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.files(doc, step)


if __name__ == '__main__':
    out, script = sys.argv[1:3]
    sys.argv = sys.argv[2:]
    sys.path.insert(0, str(Path(script).resolve().parent))
    STATE[0] = 'after'
    watch(out)
    runpy.run_path(script, run_name='__main__')
