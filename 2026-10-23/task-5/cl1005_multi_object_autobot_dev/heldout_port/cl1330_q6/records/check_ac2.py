"""Use only PC program files, extract desktop syntax checks with invented records."""
from pathlib import Path
import sys,hashlib,ast
own=Path(__file__).resolve().parent
src=(own/'check_ac.py').read_text()
exec(src.split('test=(root/')[0])
ac2=sources('ac2','29eb27333abf6faf8acdbd9e46715c0de14264a542bb57f272f6c805c992f416')
assert set(ac2)-set(ac)=={'wire30.py'} and [n for n,v in ac.items() if ac2[n]!=v]==['site_bootstrap.py']
patch=''.join(''.join(difflib.unified_diff(prev.get(k,'').splitlines(True),v.splitlines(True),fromfile='a/'+k,tofile='b/'+k)) for k,v in sorted(ac2.items())).encode()
assert patch==(orig/'ac2.diff').read_bytes()
print('AC2 prior supply review retained. Only bootstrap and wire changed.',sha(patch))
sys.path.insert(0,str(orig/'ac2'))
import ho_reader as R, config30 as C
L=R.AccessLog
def need(ok):
    if not ok:raise ValueError
tm='2026-01-01 01:02:03 +0800'
pin=sha(b'invented')
def row(i,p):
    return f'- 第 {i} 条前半 | PC 时刻 {tm} | 241 时刻 {tm} | 放行单 {pin} | 读取器 {pin} | 封存清单 {C.PRE} | 目的 {p}'
start=row(2,R.PURPOSE_HELDOUT)
for name,z in [('AC',ac),('AC2',ac2)]:
    fn,=[n for n in ast.parse(z['site_bootstrap.py']).body if getattr(n,'name',None)=='desktop']
    ns=dict(sha=sha,need=need)
    exec(compile(ast.Module([fn],[]),'desktop','exec'),ns)
    for count,rc in [(4817,0),(0,4)]:
        b=(L.HEAD+'\n'+row(1,R.PURPOSE_FIRST)+f'\n- 第 1 条后半 | 读取窗数 {count} | 退出码 {rc} | 241 时刻 {tm}\n').encode()
        try:
            ns['desktop'](b,b+start.encode()+b'\n',start,dict(release_sha256=pin,shared_log_start_line_sha256=sha(start.encode())),{'ho_reader.py':pin})
            ok=True
        except ValueError:ok=False
        print(name,'desktop syntax only',count,rc,'accepted',ok)
print('First-entry provenance requires an external authenticated prefix check before claim. No journal or run invoked.')

