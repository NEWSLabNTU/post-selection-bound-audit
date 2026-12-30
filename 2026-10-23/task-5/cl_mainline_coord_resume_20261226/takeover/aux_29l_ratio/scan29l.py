from pathlib import Path
import ast
# Manual command heads from /root/native_ratio 29L session, through the new run.
heads = """Get-FileHash ForEach-Object Get-Content Get-Content Get-Content Test-Path
Select-String Select-String
apply_patch apply_patch New-Item Select-Object Get-FileHash Select-Object
apply_patch apply_patch Get-FileHash ForEach-Object Tee-Object
python Tee-Object Write-Output Get-FileHash ForEach-Object exit""".split()
allow = set('Get-FileHash ForEach-Object Get-Content Test-Path Select-String apply_patch New-Item Select-Object Tee-Object python Write-Output exit'.split())
print('manual.heads',len(heads),'expected', [], 'observed',sorted(set(heads)-allow))
assert not set(heads)-allow
for name in ('synthetic29l.py','adapter29l.py'):
    tree = ast.parse(Path(__file__).with_name(name).read_text(encoding='utf-8'))
    calls = [ast.unparse(n.func).split('.')[-1] for n in ast.walk(tree) if isinstance(n,ast.Call)]
    danger = set('open read_bytes read_text write_bytes write_text connect unlink remove popen Popen system run eval exec socket save load rmtree rename mkdir'.split())
    print(name,len(calls),'expected', [], 'observed', sorted(set(calls)&danger))
    assert not set(calls)&danger
