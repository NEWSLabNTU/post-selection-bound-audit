from pathlib import Path
import ast,hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
nodes={x.targets[0].id:x.value for x in ast.parse((D/'pack_g.py').read_bytes()).body
       if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name)}
modules=[(k,(T/p).read_bytes(),h) for k,p,h in ast.literal_eval(nodes['sources'])]
seal=(D/'old_columns.sha').read_text('ascii').strip()
job='modules='+ascii(modules)+'\nseal='+repr(seal)+'\n'+ast.literal_eval(nodes['job'].right)
node=nodes['sh']
data=ast.literal_eval(node.left.left)+job+ast.literal_eval(node.right.func.value).replace('@SHA@',hashlib.sha256(job.encode('ascii')).hexdigest())
pos=[i for i,line in enumerate(data.splitlines(),1) if line=='END_28G_PY']
print('lines',len(data.splitlines()),'marker_count',len(pos),'positions',pos)
