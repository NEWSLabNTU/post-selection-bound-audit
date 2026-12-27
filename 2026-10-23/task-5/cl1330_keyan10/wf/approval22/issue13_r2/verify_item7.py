"""No real inputs. Exercise the original item 7 alignment fixture on the current module."""
from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[3]
p=T/'cl1328_wf_origin/nuplan_item7_pc22/synthetic22.py'
H=lambda b:hashlib.sha256(b).hexdigest()
src=p.read_bytes()
assert not __import__('sys').flags.optimize
assert H(src)=='0a3783359ee9745069f78f12f9a10217358a37fa3e90c3f3cae497c15501dfb9'
old="api=load(d.parents[1]/'cl1330_keyan10/wf/approval22/addenda/exposure22.py','f94e1496db262c5da49f5e1532567ca4519e07ef3308187756d713cd8cd3fbcc')"
new="api=load(d.parents[1]/'cl1330_keyan10/wf/approval22/addenda/exposure_r2.py','585f2397b415137682ef28c75fd2198ab0a430b273a5cd76ccfed3bbd64e7302')"
assert src.count(old.encode())==1
env={'__file__':str(p),'__name__':'fixture_only'}
exec(compile(src.replace(old.encode(),new.encode()),str(p),'exec'),env)
assert env['api'].FLAGS==env['p'].FLAGS
assert env['api'].LEVELS==env['p'].TIERS
print('PASS PC-only _project -> _join -> exposure_r2.stage -> verify. Origin pins and real all-eligible gate not exercised.')
