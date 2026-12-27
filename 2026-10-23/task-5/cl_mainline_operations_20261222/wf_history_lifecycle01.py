"""Local review of history_service_pc01. Use only the pinned memory fixture."""
import ast
import hashlib
import json
import re
import threading
from contextlib import contextmanager
from pathlib import Path
from types import ModuleType, SimpleNamespace

assert __debug__
T = Path(__file__).resolve().parents[1]
P = T/'cl1330_keyan10/wf/approval22/history_service_pc01'
def sha(b):
    return hashlib.sha256(b).hexdigest()
doc = (P/'HISTORY_PC_r3.md').read_bytes()
review = (P/'CLAIMS_HISTORY_PC_r3.txt').read_bytes()
assert sha(doc) == '9be826fb51bd1104fede067ba10b7d074c84ae1229caf1cc26fc6bc3560ce2b6'
assert sha(review) == '36392694eb44eac5cc24cedb53d030d49921b712002bb52e3a5479074e6eb122'
assert review.decode('utf-8-sig').splitlines()[-1] == 'RESULT: PASS'
paths,raw = {},{}
for row in doc.decode('utf-8-sig').splitlines():
    if not re.match(r'^C\d+ \| ',row):
        continue
    tag,typ,name,*rest=row.split(' | ')
    i=int(tag[1:])
    assert i == len(paths)+1 and name.startswith('T5\\')
    f=T/name[3:]
    assert f.resolve(strict=True)==f and T in f.parents
    paths[i]=f
    if typ=='sha':
        raw[i]=f.read_bytes()
        assert [sha(raw[i])]==rest,tag
    else:
        assert typ=='line' and i==36 and f==paths[35]
        num,cond=rest
        assert cond.startswith('contains ') and json.loads(cond[9:]) in raw[35].decode('utf-8-sig').splitlines()[int(num)-1]
assert len(paths)==40 and len(raw)==39
print('HISTORY_PC_r3 bytes MATCH. 39 digests, 1 line. Local memory test only.')
F=ModuleType('offline_fixture')
F.__file__=str(paths[6])
exec(compile(raw[6],F.__file__,'exec',dont_inherit=True),vars(F))

def check_capacity():
    # Extract only the pinned, single comparison. No host imports, stat calls or opens.
    tree=ast.parse(raw[16])
    node,=[n for n in ast.walk(tree) if isinstance(n,ast.Expr) and n.lineno==156]
    assert isinstance(node.value,ast.Call) and node.value.func.id=='need'
    test=compile(ast.Module(body=[node],type_ignores=[]),str(paths[16]),'exec')
    def actual(p):
        try:
            exec(test,{'need':F.H.need,'stat':SimpleNamespace(f_bavail=4,f_frsize=2,f_favail=3),'permit':p})
        except KeyError as ex:
            return ex.args[0]
        except ValueError:
            return 'low'
        return 'ok'
    b=F.World()
    p=b.order().check_permit(241,b.stores[241]['permit'])
    assert actual(p)=='required_free_bytes'
    assert actual(dict(p,required_free_bytes=8))=='required_inodes'
    assert [actual(dict(p,required_free_bytes=x,required_inodes=y)) for x,y in ((8,3),(9,3),(8,4))]==['ok','low','low']
    print('241 fixture passes Order. phase L156 missing required_free_bytes then required_inodes. Exact capacity accepted, each single shortage rejected.')

def check_count():
    b=F.World()
    p=b.a['project_pin']
    idx={'bindings':{'projection_sha256':p['projection_sha256'],'window_manifest_sha256':p['common_sha256']},'windows':[{}]}
    def project(n):
        return F.S.projection142(idx,p['cache_sha256'],dict(p,actions=n),{'sha256':p['common_sha256']},{'sha256':p['preflight_sha256']})['actions']
    assert [project(n) for n in (32,33)]==[32,33]
    print('projection142 in isolation returns the supplied actions field for both positive pins. No upstream validation simulated here.')

class Late(F.World):
    def __init__(self,late,guard):
        super().__init__()
        self.late,self.guard=late,guard
        self.pc_exit=threading.Event()
        self.asked=threading.Event()
        self.ok=set()
    @contextmanager
    def claim_once(self,h,oid,issue,until):
        with super().claim_once(h,oid,issue,until) as port:
            if h=='pc' and self.guard:
                original=port.authenticated_terminal
                def independent(oid,host,tag,u):
                    self.asked.set()
                    self.wait(lambda:host in self.ok)
                    return original(oid,host,tag,u)
                port.authenticated_terminal=independent
            yield port
            if h==self.late:
                assert (self.asked if self.guard else self.pc_exit).wait(5)
                assert h in self.term and self.exit[h]==0
                raise ValueError('synthetic supervisor exit')

def run(late,guard):
    b=Late(late,guard)
    results,errors={},{}
    registrar=F.H.Registrar(b.order(),b,b)
    def task(h):
        try:
            if h=='pc':
                results[h]=F.J.relay_one(registrar,b.spec)
            else:
                results[h]=F.H.supervise(b.order(),h,b,b)
                with b.cv:
                    b.ok.add(h)
                    b.cv.notify_all()
        except BaseException as ex:
            errors[h]=ex
            b.hold(b.oid,h)
        finally:
            if h=='pc':
                b.pc_exit.set()
    workers=[threading.Thread(target=task,args=(h,)) for h in (241,142,'pc')]
    for w in workers:w.start()
    for w in workers:w.join(7)
    assert not any(w.is_alive() for w in workers)
    assert b.exit=={241:0,142:0}
    saved='reconciled' in b.stores['pc']
    returned=results.get('pc')==b.tag
    assert all(isinstance(ex,ValueError) for ex in errors.values()),errors
    if late is None:
        assert b.ok=={241,142} and not errors and not b.stop and saved and returned
    else:
        assert b.stop and str(errors[late])=='synthetic supervisor exit'
        assert late not in b.ok and late in b.term
        if guard:
            assert 'pc' in errors and 'pc' not in results and not saved
        else:
            assert saved and returned and 'pc' not in errors
    print('require_supervisor_success=%s late_failure=%s PC_returned_success=%s reconciled=%s final_hold=%s'%(guard,late,returned,saved,b.stop))

if __name__=='__main__':
    check_capacity()
    check_count()
    for guard in (False,True):
        for late in (None,241,142):
            run(late,guard)
    print('Expected outcomes verified. Child-only mock exits, no real process, host, input, permission or service.')
