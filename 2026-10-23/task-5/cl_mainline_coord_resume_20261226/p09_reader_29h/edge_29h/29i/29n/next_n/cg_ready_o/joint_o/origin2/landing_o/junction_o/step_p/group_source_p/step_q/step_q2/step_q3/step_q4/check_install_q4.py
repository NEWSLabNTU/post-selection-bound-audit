"""New package and root checks only. No installation or service start."""
import ast
from pathlib import Path
import hashlib,sys
here=Path(__file__).resolve().parent
owner=here.parents[16]/'cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3'
sys.path[:0]=[str(here),str(owner)]
if hashlib.sha256((owner/'routes_q3.py').read_bytes()).hexdigest()!='de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec':
    raise ValueError('source')
import routes_q3 as routes
import install_independent_q4 as q


def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise AssertionError(k)


def reject(k,fn,why):
    try:fn()
    except (RuntimeError,ValueError) as exc:got=str(exc)
    else:got='accepted'
    check(k,got,why)


def main():
    code={n:(owner/'oversight'/n).read_bytes() for n in q.PINS}
    manifest,blobs=q.check_set(code)
    check('only addition',tuple(blobs),routes.EXTRA)
    check('pin',routes.digest(manifest),routes.SUP_INDEX)
    extra=dict(code)
    extra['host_q2.py']=b'fiction'
    reject('host addition',lambda:q.check_set(extra),'independent software')
    other=dict(code)
    other['live_q2.py']=(owner/'program'/'live_q2.py').read_bytes()
    reject('owner entry',lambda:q.check_set(other),'independent software')
    roots=(q.ROOT,'/example/only/no-access')
    check('independent root',q._tree(routes,roots,roots).as_posix(),roots[1])
    reject('different observation',lambda:q._tree(routes,roots,(roots[0],roots[1]+'2')),'root binding')
    bad=(q.ROOT,q.ROOT+'/extra')
    reject('nested',lambda:q._tree(routes,bad,bad),'separate roots')
    wrong=('/example/program',roots[1])
    reject('unapproved primary',lambda:q._tree(routes,wrong,wrong),'independent software')
    t=ast.parse((here/'install_independent_q4.py').read_bytes())
    entries={n.name:n for n in t.body if isinstance(n,ast.FunctionDef)}
    calls=lambda fn:[ast.unparse(n.func) for n in ast.walk(entries[fn]) if isinstance(n,ast.Call)]
    check('read-only branch',sorted(calls('verify')),sorted(['_tree','host.read_image','_join',
          '_identity','dst.lstat','need','type']))
    check('one mkdir',calls('install').count('os.mkdir'),1)
    check('no overwrite','os.O_EXCL' in ast.unparse(entries['install']),True)
    check('receipt on readback',set(['routes.read_addition','routes.concordance','_report']).issubset(
          calls('_join')),True)
    print('INSTALLER CONTRACT ONLY',flush=True)


if __name__=='__main__':main()
