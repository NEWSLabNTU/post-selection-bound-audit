"""Static checks of the pooled-band sources before any digest is taken (research 11, 2026-12-23).  Reads the files,
runs nothing of them.  Per program (bandcore.py + one model part, as receive_band.py concatenates them) and for
validate_band.py: ASCII only, no CR, compiles, no ssh_log refusal pattern (receive_band.DENY / RM copies), no line
'PY'; then a rough name check: every name loaded anywhere that is not a builtin, a module-level name, a parameter, a
local assignment, an import, a comprehension or except target, is printed as UNDEFINED.
usage: python -I -B check_sources.py"""
import ast
import builtins
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b")
RM = re.compile(r"\brm\s+[^;&|\n]*")


def bound_names(tree):
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            names.add(node.name)
        if isinstance(node, ast.FunctionDef):
            a = node.args
            for x in a.posonlyargs + a.args + a.kwonlyargs:
                names.add(x.arg)
            for x in (a.vararg, a.kwarg):
                if x:
                    names.add(x.arg)
        if isinstance(node, ast.Lambda):
            for x in node.args.args:
                names.add(x.arg)
        if isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)):
            names.add(node.id)
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for a in node.names:
                names.add((a.asname or a.name).split('.')[0])
        if isinstance(node, ast.ExceptHandler) and node.name:
            names.add(node.name)
        if isinstance(node, ast.Nonlocal):
            names.update(node.names)
    return names


def check(label, src):
    bad = []
    text = src.decode('ascii', 'replace')
    if any(b > 127 for b in src):
        bad.append('non-ASCII')
    if b'\r' in src:
        bad.append('CR')
    if DENY.search(text) or RM.search(text):
        bad.append('refusal pattern: %s' % [m.group(0) for m in list(DENY.finditer(text)) + list(RM.finditer(text))])
    if '\nPY\n' in text:
        bad.append('PY line')
    try:
        tree = ast.parse(text)
        compile(text, label, 'exec')
    except SyntaxError as e:
        print(label, 'SYNTAX', e)
        return False
    known = bound_names(tree) | set(dir(builtins))
    used = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    undefined = sorted(used - known)
    if undefined:
        bad.append('UNDEFINED %s' % undefined)
    print(label, 'OK' if not bad else 'BAD', '; '.join(bad))
    return not bad


core = (HERE / 'bandcore.py').read_bytes()
ok = True
for part in ('band_dt.py', 'band_ab.py', 'band_wf.py'):
    ok &= check('bandcore.py+' + part, core + b'\n\n' + (HERE / part).read_bytes())
ok &= check('validate_band.py', (HERE / 'validate_band.py').read_bytes())
print('RESULT', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
