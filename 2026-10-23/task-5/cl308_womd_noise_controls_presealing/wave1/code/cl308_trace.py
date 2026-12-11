"""Line tracer for the CL308 stub rehearsal (dispatch item 7): records which lines of this task's modules ran."""
import ast
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def executable_lines(path):
    tree = ast.parse(open(path, encoding='utf-8').read())
    lines = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.stmt) and not isinstance(node, (ast.FunctionDef, ast.ClassDef, ast.Import,
                                                                  ast.ImportFrom)):
            if isinstance(node, ast.Expr) and isinstance(getattr(node, 'value', None), ast.Constant):
                continue                                  # docstrings
            lines.add(node.lineno)
    return lines


class Tracer:
    def __init__(self):
        self.hits = {}

    def _t(self, frame, event, arg):
        f = frame.f_code.co_filename
        if f.startswith(HERE):
            if event in ('call', 'line'):
                self.hits.setdefault(f, set()).add(frame.f_lineno)
            return self._t
        return None

    def dump(self, out):
        sys.settrace(None)
        rec = {}
        for f, hit in sorted(self.hits.items()):
            exe = executable_lines(f)
            rec[os.path.relpath(f, HERE)] = {'executed': sorted(hit & exe), 'not_executed': sorted(exe - hit),
                                             'n_exec': len(exe)}
        with open(out, 'w', encoding='utf-8') as fh:
            json.dump(rec, fh, indent=0, sort_keys=True)


def start():
    t = Tracer()
    sys.settrace(t._t)
    return t
