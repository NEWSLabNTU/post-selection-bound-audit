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
    import hashlib
    pin = {'synthetic29l.py':'38cc42d4634098691eacb1398c31e07ab2ac08f3ef31cbd9206b5bfb7be01fc8',
           'adapter29l.py':'8c68e126edbcc8b00b3f0154b284409c3826c0f751add9de5c60c611ba4eab3a'}
    digest = hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
    print(name,'observed',digest,'expected',pin[name])
    assert digest == pin[name]
    hits = [(n.lineno,ast.unparse(n.func)) for n in ast.walk(tree)
            if isinstance(n,ast.Call) and ast.unparse(n.func).split('.')[-1] in danger]
    print(name,len(calls),'literal',sorted(set(calls)&danger),'occurrences',hits)
    # Both calls reach the same reviewed method on the object holding a local dict.
    local = {(67,'self.save'),(76,'self.save')} if name=='adapter29l.py' else set()
    risks = [item for item in hits if item not in local]
    print(name,'expected', [], 'observed', risks)
    assert not risks
