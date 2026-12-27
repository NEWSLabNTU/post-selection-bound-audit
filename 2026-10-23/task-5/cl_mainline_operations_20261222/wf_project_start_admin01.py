"""Audit this stage's local administrative launch evidence only. Never invokes a stage."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import sys, json, hashlib, re
assert __debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode
M=Path(__file__).resolve().parent
T=M.parent
D=T/'cl1330_keyan10/wf/approval22/preflight13/project_pc02/issue_WF7B241_PROJECT_A01'
k='WF7B241_PROJECT_A01'
H=lambda b:hashlib.sha256(b).hexdigest()
def equal(field,observed,expected):
    print(field,'observed',observed,'expected',expected)
    assert type(observed)==type(expected) and observed==expected
def read(p,h):
    b=p.read_bytes()
    equal(p.name,H(b),h)
    return b
def run(n,request,meta,stdout):
    assert n.isdigit() and str(int(n))==n and int(n)>10474
    L=T/('cl131_post_seed2_tools/phase_b/ssh_log/'+n+'_10.4.42.241')
    src=M/'wf_admin_review_01.py'
    helper={'__name__':'prior_admin','__file__':str(src)}
    exec(compile(read(src,'da9abad8fd53adb6a7a498899f15ff9a172c106a135687bc37347240e60206ab'),str(src),'exec'),helper)
    dec,pack=helper['decode'],helper['packed']
    g=dec(read(D/'order.json','b4bb6f33a99854a927279996caa41d54e5dc94090bee6c2273c76a200359df2e'))
    q=dec(read(D/'permit.json','d0352aca8c6a6e960d0eed392f9ba7ea027247f5286154242ffb626ac6a1a924'))
    b=dec(read(D/'budget.json','be572629d5fafe579ee9e63ad2a97699130734933cbfc59dc2d956fbe7717e90'))
    old=dec(read(T/'cl1330_keyan10/wf/approval22/preflight13/compare01/issue_WF7B241_COMPARE_A01/accepted.json','96e4d917dfbf870517b06b219cbb14afde6d3878db44fa94966ec974bfab96c1'))
    assert old['receipt']['checked']['pass'] is True and old['terminal']['n']==10474
    assert q['truth_join'] is False and g['truth_join'] is False
    assert g['issue']==k and q['phase']==g['phase']==b['stage']=='project'
    assert g['grant_sha256']=='0f73c8c101f64202653595bd721045e7c83ba97f76a6369f56650919a2db3479' and g['review_sha256']=='6d079d6b3c7816af6494404ae03cfd50742bee3a9c3ec605b38d906e0634c4ac' and g['signed_at']==q['signed_at']=='2026-12-22T14:53:03+08:00'
    assert g['permit']=='d0352aca8c6a6e960d0eed392f9ba7ea027247f5286154242ffb626ac6a1a924' and g['s05_sha256']=='be572629d5fafe579ee9e63ad2a97699130734933cbfc59dc2d956fbe7717e90'
    assert q['accepted_comparison']==g['accepted_comparison']==old['receipt']['checked']['comparison_sha256']=='c99b16cf901f57f763a41c4ba82d71d888a9843109b2ced27bb0a64f285f9e50'
    assert q['prior']=={'build':g['build_done_sha256'],'compare':old['receipt']['done']}
    assert g['log_sha256']==g['compare_accepted_sha256']=='96e4d917dfbf870517b06b219cbb14afde6d3878db44fa94966ec974bfab96c1'
    m=json.loads(read(L/'meta.json',meta))
    x=dict(n=int(n),meta=meta,request=request,stdout=stdout,start=m['start'],end=m['end'],rc=0)
    a=helper['log'](D,x,'start.sh')
    equal('status',a['status'],'STARTED')
    assert a['issue']==k==a['began']['session'] and a['began']['pid']>1
    assert a['order']==a['began']['order']=='b4bb6f33a99854a927279996caa41d54e5dc94090bee6c2273c76a200359df2e'
    assert a['placement']==helper['pin'](a['began']['placement'])
    helper['pin'](a['spent'])
    equal('access',a['access'],H(pack(dict(inventory=g['inventory'],phase='project',permit=g['permit']))+b'\n'))
    assert old['receipt']['ended_ns']<g['not_before_ns']<=a['began']['began_ns']<g['expires_ns']
    assert a['space']['sufficient'] is True
    print('time',datetime.fromtimestamp(a['began']['began_ns']//10**9,timezone(timedelta(hours=8))).isoformat())
    print('authorized start only. No conclusion about completion, transmission, model use or scoring.')
if __name__=='__main__':run(*sys.argv[1:])
