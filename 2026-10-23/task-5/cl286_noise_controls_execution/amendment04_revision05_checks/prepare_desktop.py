# -*- coding: utf-8 -*-
from pathlib import Path
import ast, difflib, hashlib, json

C = Path(__file__).resolve().parent
T = C.parent
path = T / 'amendment04/tests/revision04_install.py'
old = path.read_text(encoding='utf-8')
negative = '''def negative(text, helper, commands, kind):
    assert kind in ('conflicting_verifier', 'wrong_pinned_digest')
    ctx = fixture(helper, kind, commands)
    task = Path(ctx['task'])
    guard = preserved(ctx)
    transform = None
    if kind == 'conflicting_verifier':
        stable = task / 'release_tools/verify_release_revision01.py'
        stable.parent.mkdir()
        stable.write_bytes(b'different verifier; do not overwrite\\n')
    else:
        transform = lambda a: a[:4] + ['0' * 64] + a[5:]
    before = state(task.parent)
    result = run_program(text, ctx, arguments=transform)
    eq(kind, 'installation rejected', result.returncode != 0, True)
    message = 'reviewed verifier SHA differs' if kind == 'conflicting_verifier' else 'release inputs SHA'
    eq(kind, 'rejection reason recorded', message in result.stderr.decode('utf-8', errors='replace'), True)
    eq(kind, 'no mutation anywhere under fixture site', state(task.parent), before)
    eq(kind, 'no installation history created', (task / 'installation_history').exists(), False)
    verify_preserved(kind, ctx, guard)
'''
cases = '''def run_cases():
    text = PROCEDURE.read_text(encoding='utf-8')
    spec = importlib.util.spec_from_file_location('runtime_revision03_authorized', Path(__file__).with_name('revision03_runtime_root.py'))
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    commands = helper.documented_commands(text)
    for kind in ('conflicting_verifier', 'wrong_pinned_digest'):
        negative(text, helper, commands, kind)
    result = subprocess.run([sys.executable, '-B', str(Path(__file__).with_name('revision03_runtime_root.py'))], capture_output=True)
    (ROOT / 'runtime_recovery.stdout.txt').write_bytes(result.stdout)
    (ROOT / 'runtime_recovery.stderr.txt').write_bytes(result.stderr)
    eq('local controller recovery', 'authorized recovery test succeeds', result.returncode, 0)
    recovery = json.loads((ROOT / 'runtime_recovery/results.json').read_bytes())
    eq('local controller recovery', 'all prior local recovery requirements pass', recovery['passed'], True)
    CHECKS.extend(dict(item, case='local/' + item['case']) for item in recovery['assertions'])
'''
tree = ast.parse(old)
lines = old.splitlines(keepends=True)
for node in sorted([n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ('negative','run_cases')], key=lambda n:n.lineno, reverse=True):
    lines[node.lineno-1:node.end_lineno] = [(negative if node.name == 'negative' else cases)]
new = ''.join(lines)
new = new.replace("    assert all(p.name == 'previous_attempts' for p in ROOT.iterdir()), 'archive prior fixture attempt before retry'", "    assert not (ROOT / 'remaining_results.json').exists(), 'remaining evidence already exists'")
new = new.replace("                  local_controller_zero_open_only=True)", "                  local_controller_zero_open_only=True,\n                  not_run_link_cases=[dict(case=name, reason='Revision 05 explicitly removes symbolic-link cases: WinError 1314 requires elevation; no junction substitute') for name in ('dangling_pending_link', 'supplied_root_link', 'supplied_ancestor_link')],\n                  additional_link_probe_removed='release_root_link was an extra unrun link probe; removed with link tests',\n                  earlier_251_assertions_not_rerun=True)")
new = new.replace("put(ROOT / 'results.json', result)", "put(ROOT / 'remaining_results.json', result)")
ast.parse(new)
assert 'symlink_to(' not in new
path.write_bytes(new.encode('utf-8'))
(C / 'REVISION04_INSTALL.diff').write_bytes(''.join(difflib.unified_diff(old.splitlines(keepends=True),new.splitlines(keepends=True),fromfile='revision04',tofile='revision05_remaining_only')).encode())
procedure = T / 'RELEASE_PROCEDURE_AMENDMENT_04.md'
previous = (C / 'RELEASE_PROCEDURE_BEFORE.md').read_bytes()
rules = '''**修订 05 操作员规则（本节后文的重装条件受这两条进一步限制）。**

1. 安装只做一次，在正式预检之前，且服务器上不存在本任务的远端运行。已有分离运行正在等待时，没有新派发不得重新安装；即使冻结与绑定完全相同也不例外。
2. 安装前操作员列出六个目标（amendment04、amendment04_authority、CODE_FREEZE_CL286_AMENDMENT_04.md、BINDINGS_CL286_TRUTH_v3.json、amendment04_deploy.tar、RELEASE_INPUTS.json），逐项记录存在性与属性，确认没有链接或 junction；在任务根执行 `dir /AL` 须显示没有此类项目，并保存完整列举结果。路径防护仍保留，链接案例因本机需要提升权限而不运行；不以 junction 替代测试。

'''.encode('utf-8')
marker = '## 运行位置与安装\n\n'.encode('utf-8')
assert previous.count(marker) == 1
updated = previous.replace(marker,marker+rules,1)
assert updated.replace(rules,b'',1)==previous
procedure.write_bytes(updated)
(C / 'ADDED_OPERATOR_RULES.md').write_bytes(rules)
(C / 'RELEASE_PROCEDURE.diff').write_bytes(''.join(difflib.unified_diff(previous.decode().splitlines(keepends=True),updated.decode().splitlines(keepends=True),fromfile='bd4cb00c/RELEASE_PROCEDURE_AMENDMENT_04.md',tofile='revision05/RELEASE_PROCEDURE_AMENDMENT_04.md')).encode())
print(json.dumps(dict(procedure_sha256=hashlib.sha256(updated).hexdigest(),only_added_two_operator_rules=True,test_sha256=hashlib.sha256(new.encode()).hexdigest())))
