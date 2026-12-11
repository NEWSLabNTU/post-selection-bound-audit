"""Create a versioned runner with a fresh process for each GPU scope."""
import ast
import difflib
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
source = ROOT/'cl807_wayformer_noise_production/code/run_cl807.py'
target = source.with_name('run_cl807_r2.py')
expected = '1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057'
raw = source.read_bytes()
if sha256(raw).hexdigest()!=expected:
    raise ValueError('original runner changed')
original = raw.decode('utf-8')
tree = ast.parse(original)
cls = next(x for x in tree.body if isinstance(x,ast.ClassDef) and x.name=='Run')
lines = original.splitlines(keepends=True)

def scope_method(name, renamed):
    node = next(x for x in cls.body if isinstance(x,ast.FunctionDef) and x.name==name)
    loop = next(x for x in node.body if isinstance(x,ast.For))
    imports = ''.join(lines[node.lineno:loop.lineno-1])
    body = ''.join(line[4:] if line.startswith('    ') else line for line in lines[loop.lineno:loop.end_lineno])
    replacement = f'    def {renamed}(self, scope):\n'+imports+body
    replacement += f'\n    def {name}(self):\n        self.scope_children("{renamed.replace("_", "-")}")\n'
    return node,replacement

changes = [scope_method('zero_gate','zero_scope'),scope_method('access_gates','access_scope')]
for node,replacement in sorted(changes,key=lambda item:item[0].lineno,reverse=True):
    lines[node.lineno-1:node.end_lineno] = [replacement]
candidate = ''.join(lines)
anchor = '    def zero_scope(self, scope):\n'
helper = '''    def scope_children(self, phase):
        command = [sys.executable, '-B', str(Path(__file__)), str(self.root), self.args.wave_sha, phase]
        for scope in ('rehearsal', 'production'):
            subprocess.run(command + [scope], check=True)

'''
if candidate.count(anchor)!=1:
    raise ValueError('scope method anchor differs')
candidate=candidate.replace(anchor,helper+anchor)
anchor="    child = sub.add_parser('share')\n"
candidate=candidate.replace(anchor,"    for phase in ('zero-scope', 'access-scope'):\n        scoped = sub.add_parser(phase)\n        scoped.add_argument('scope', choices=('rehearsal', 'production'))\n"+anchor)
anchor="    elif args.op == 'rehearsal':\n"
candidate=candidate.replace(anchor,"    elif args.op == 'zero-scope':\n        run.zero_scope(args.scope)\n    elif args.op == 'access-scope':\n        run.access_scope(args.scope)\n"+anchor)
ast.parse(candidate)
with target.open('xb') as handle:
    handle.write(candidate.encode('utf-8'))
diff = source.parents[1]/'records/RUN_CL807_SCOPE_PROCESS_R1_TO_R2.diff'
with diff.open('x',encoding='utf-8',newline='\n') as handle:
    handle.write(''.join(difflib.unified_diff(original.splitlines(True),candidate.splitlines(True),
                     fromfile=source.name,tofile=target.name)))
print('CL807_SCOPE_RUNNER',target.name,sha256(target.read_bytes()).hexdigest())
