"""Review 2. Takes one new check out of check_records39 and runs the author's run_records39.py unchanged. A test that is worth
its name must then fail. Usage: mutate_records.py <mutation> <seed folder> <new folder>"""
import inspect
import io
import re
import runpy
import sys
from contextlib import redirect_stdout
from pathlib import Path
H = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
sys.path.insert(0, H)
import check_records39 as K

src = Path(H, 'check_records39.py').read_text('utf-8')


def without(old, new, function):
    """The function once more from its own source, with one piece replaced."""
    text = inspect.getsource(getattr(K, function))
    assert text.count(old) == 1, (function, old)
    exec(compile(text.replace(old, new), 'mutated', 'exec'), K.__dict__)


name = sys.argv[1]
if name == 'rows':                       # the kind and size of the entries of a row are not looked at
    K.described = lambda r, name: True
elif name == 'twice':
    without("if any(len({r[k] for r, _ in rows}) != len(rows) for k in ('sid', 'ix')):", 'if False:', 'journal')
elif name == 'header':                   # only what version 38 asked of the header
    without("""            or (h['menu'], h['unit'], h['dtype'], h['order_slots']) != ('fit29.native.menu(slots,outs)', 'mm', '<f8', '1..m') \\
            or not all(map(digest, (h['source'], h['order'], h['index']))) or not (h['formal'] is None if name == 'F' else digest(h['formal'])):""",
            '            or False:', 'journal')
elif name == 'columns_too':              # the header is not looked at at all, but for its keys
    text = inspect.getsource(K.journal)
    a, b = text.index('    if set(h) != HEAD'), text.index("        bad.append(name + ': columns')")
    exec(compile(text[:a] + '    if False:\n' + text[b:], 'mutated', 'exec'), K.__dict__)
elif name == 'list':
    K.window_list = lambda *a: None
elif name == 'totals':
    K.totals = lambda f: {}
elif name == 'counted':
    without("if not all(map(small, (a['losses'], a['actions'], b['losses'], b['actions'], last), counted(f))):", 'if False:', 'projection')
elif name == 'absent':
    without(" or d['absent'] != P3.ABSENT", '', 'projection')
elif name == 'all_rows_and_header':
    K.described = lambda r, name: True
    text = inspect.getsource(K.journal)
    a, b = text.index('    if set(h) != HEAD'), text.index("        bad.append(name + ': columns')")
    text = text[:a] + '    if False:\n' + text[b:]
    text = text.replace("if any(len({r[k] for r, _ in rows}) != len(rows) for k in ('sid', 'ix')):", 'if False:')
    exec(compile(text, 'mutated', 'exec'), K.__dict__)
elif name != 'none':
    raise SystemExit('which?')
sys.argv = ['run_records39.py', sys.argv[2], sys.argv[3]]
box = io.StringIO()
try:
    with redirect_stdout(box):
        runpy.run_path(H + '/run_records39.py', run_name='__main__')
except SystemExit as e:
    code = e.code
lines = box.getvalue().splitlines()
print('mutation %-20s test exit %s  %s' % (name, code, lines[-1]))
for x in lines:
    if x.startswith('FAIL'):
        print('    the test notices:', x[5:])
