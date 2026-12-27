# Only print local auxiliary's exact process invocation and original raw output. No experiment or authority check.
import ast,sys,subprocess,hashlib
from pathlib import Path
p=Path(__file__).with_name('main_scope27.py')
s=p.read_bytes()
print('diagnostic observed',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'expected',sys.argv[1])
print('caller observed',hashlib.sha256(s).hexdigest(),'expected','7f99bc07c73d7b456f2b8d737d5ea62e13ad15cdeb951b07be07aaa3c7c131d4')
cmd=next(ast.literal_eval(n.value) for n in ast.parse(s).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='cmd')
argv=['powershell.exe','-NoProfile','-NonInteractive','-Command',cmd]
print(argv)
x=subprocess.run(argv,capture_output=True)
print('raw exit', x.returncode)
print('raw stdout',x.stdout)
print('raw stderr',x.stderr)
print('post observed',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'expected',sys.argv[1])
