import ast
from pathlib import Path
root = Path(__file__).resolve().parent
def report(label,items,bad):
    print(label,'count',len(items),'observed',bad,'expected',[],flush=True)
    assert not bad
ops = [x.split()[0] for x in (root/'ops.txt').read_text('utf8').splitlines() if x and not x.startswith('#')]
allowed = set('Get-Content Select-Object Test-Path Select-String Get-FileHash apply_patch New-Item ForEach-Object Tee-Object python Write-Output exit'.split())
report('manual.command.heads',ops,sorted(set(ops)-allowed))
for name in ('ratio29.py','synthetic29.py'):
    code = ast.parse((root/name).read_text('utf8'))
    calls = [ast.unparse(c.func).split('.')[-1] for c in ast.walk(code) if isinstance(c,ast.Call)]
    blocked = set('open exec eval compile run load save system popen Popen socket connect unlink rename mkdir write_bytes write_text rmtree read_text read_bytes remove replace_path'.split())
    report(name,calls,sorted(set(calls)&blocked))
