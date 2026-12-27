from pathlib import Path
import os, re, datetime as dt, hashlib, json, subprocess, sys
T=Path('D:/Codex/2026-10-23/task-5').resolve(strict=True)
assert T==Path.cwd() and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and __debug__
H=lambda b:hashlib.sha256(b).hexdigest()
def take(p,pin):
 assert p.resolve(strict=True).is_relative_to(T) and not p.is_symlink()
 data=p.read_bytes()
 assert H(data)==pin,p
 return data
import ast
allocation=take(T/'cl_mainline_operations_20261222/WF7B_PROJECTION_ESTIMATE_01.json','61e308a39754b019818a7837de347ccb2b3fe1c3350d3a8d8097850223efc8dd')
def need(x):
 if not x:raise ValueError('HOLD')
def pure(p,h,name):
 n=next(n for n in ast.parse(take(T/p,h)).body if isinstance(n,ast.FunctionDef) and n.name==name)
 env=dict(need=need,obj=json.loads,pack=lambda v:json.dumps(v,separators=(',',':'),sort_keys=True,allow_nan=False).encode('ascii'),CAP=128*1024**3,STAGES=('project',))
 exec(compile(ast.Module(body=[n],type_ignores=[]),p,'exec'),env)
 return env[name]
parse=pure('cl1330_keyan10/wf/approval22/preflight13/project_pc01/project_desk.py','f272b754431741fb2de20e04a7d505627685363c0381d7ff4c5b7369c73a3409','budget_fields')
limits=pure('wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split/pc22/sources/site241/parent241_pc02/project_pc01/meter_project.py','b01b6ede4c1d2bee688dbdd99134999a75bd3e7885552ef0d4bf13d94fae25ca','limits')
v=parse(allocation)
b=v['budget']
G=2**30
g=dict(phase='project',s05_limit_bytes=128*G,required_free_bytes=24*G,required_inodes=8192)
assert limits('project',b,g)==(24*G,8192)
assert (v['screen_bytes'],v['screen_inodes'])==(27*G,112288)
for dim in ('bytes','inodes'):
 try:limits('project',dict(b,**{'unreflected_'+dim:1}),g)
 except ValueError:continue
 raise AssertionError('stale order')
print('PC terms match',H(allocation),len(allocation), 'unreflected change rejected x2')
for width in (4,8):
 row=885*width+21
 fixed=4817*(384*30*(29*width+1)+8+32*row)
 print('conditional payload',width,'byte reals, scalar index 8 bytes, fixed',fixed,'plus',row,'bytes per outside candidate')
print('No archive, metadata, padding, cache or temporary overhead in payload examples. Not an allocation bound.')
