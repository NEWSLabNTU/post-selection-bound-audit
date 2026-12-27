"""Read only past administrative receipts. No new order, permits, service, keys or station.
The comparison below is limited to prior bindings for this history leg.
"""
import hashlib
import json
from copy import deepcopy
from pathlib import Path

T=Path(__file__).resolve().parents[1]
A=T/'cl1330_keyan10/wf/approval22'
P=A/'preflight13'
HERE=Path(__file__).resolve().parent
SHA={
    'build':'e48846467da04b2989b7c3cba5794ed85ffb37f2814fd5b58e31eb3f794b502f',
    'compare':'96e4d917dfbf870517b06b219cbb14afde6d3878db44fa94966ec974bfab96c1',
    'project':'40aebfdd4a37941bb3a55d81360f90754b6b458ab47f3be008c1fc413fd5b801',
}
ORDER='b4bb6f33a99854a927279996caa41d54e5dc94090bee6c2273c76a200359df2e'
PERMIT='d0352aca8c6a6e960d0eed392f9ba7ea027247f5286154242ffb626ac6a1a924'
ITEM='f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6'
INV='7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'
LINK='3980196cabfc2c78a7863559203c2250b8b3042d0309ec8b6d1aa5aa3f48473f'

def check(ok):
    if not ok:
        raise ValueError('historical binding mismatch')

def enc(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')

def sha(b):
    return hashlib.sha256(b).hexdigest()

def exact(path,pin):
    check(path.resolve(strict=True)==path and T in path.parents)
    raw=path.read_bytes()
    check(sha(raw)==pin)
    return raw

def obj(path,pin):
    raw=exact(path,pin)
    x=json.loads(raw)
    check(raw==enc(x))
    return x

def evidence():
    exact(HERE/'WF7B_ITEM13_20261222_r2.md',ITEM)
    exact(P/'install01/FUTURE_INVENTORY.proposal.json',INV)
    admin=exact(A/'link_pc01/history_project_admin01.txt','a944c186c320c1f8fc5447118e3cbff387dc5880104782e53afbb49b8c55e81b')
    check(admin.decode('utf-8-sig').splitlines()[3]=='link '+LINK+' send_history_permit False truth_join False')
    root=P/'project_pc02/issue_WF7B241_PROJECT_A01'
    order=obj(root/'order.json',ORDER)
    permit=obj(root/'permit.json',PERMIT)
    check(order['permit']==PERMIT and order['truth_join'] is permit['truth_join'] is False)
    check(order['phase']==permit['phase']=='project')
    check(order['inventory']==permit['inventory_sha256']==INV)
    check(order['item13_sha256']==permit['item13_sha256']==ITEM)
    prior,proof={},{}
    for k,folder,nxt in [('build','build01','compare'),('compare','compare01','project'),('project','project_pc02','send_history')]:
        name='WF7B241_'+k.upper()+'_A01'
        x=obj(P/folder/('issue_'+name)/'accepted.json',SHA[k])
        r=x['receipt']
        check(x[nxt+'_permit'] is x['truth_join'] is False)
        check(all(enc(x[a]['rc'])==b'0' for a in ('begin','ready','terminal')))
        check(r['status']=='COMPLETE' and r['issue']==name and enc(r['wait_rc'])==b'0')
        check(r['began']['order']==r['order']==x['order'])
        if k=='project':
            check(x['order']==ORDER and permit['prior']==prior)
        else:
            check(order[k+'_accepted_sha256']==SHA[k])
            for f in ('done','exit_sha256','order','receipt_sha256'):
                check(order[k+'_'+('done_sha256' if f=='done' else f)]==r[f])
        prior[k]=r['done']
        proof[k]=r['checked']
    check(proof['build']['types'] is proof['build']['visualization'] is True)
    c,t=proof['compare'],proof['project']
    p=t['project_pin']
    check(c['pass'] is t['pass'] is True)
    check(c['windows']==p['windows']==4817 and c['bits_checked']==30*p['windows'] and p['actions']==4975485)
    check(c['comparison_sha256']==p['comparison_sha256']==order['accepted_comparison']==permit['accepted_comparison'])
    check(len(p)==7 and t['manifest_sha256']!=p['cache_sha256'])
    m=dict(item13=ITEM,inventory=INV,stage='project',origin=241,target=142,done=prior['project'],
           project=p,members=t['manifest_sha256'],prior=[])
    check(sha(enc(m))==LINK)
    return dict(accepted_sha256=SHA['project'],prior=prior,project_pin=p,manifest_sha256=t['manifest_sha256'],
                spec=dict(item13_sha256=ITEM,inventory_sha256=INV,stage='project',sender=241,receiver=142,
                          link=LINK,files=p['windows']+1))

def check_prior(fields,expected):
    # Version-independent subset, to be compared separately from independent authority.
    check(type(fields) is dict and type(fields['spec']) is dict)
    got={k:fields[k] for k in expected if k!='spec'}
    got['spec']={k:fields['spec'][k] for k in expected['spec']}
    check(enc(got)==enc(expected))

if __name__=='__main__':
    e=evidence()
    check_prior(deepcopy(e),e)
    print('Three completed phases and prior bindings MATCH. 4817 windows, 144510 bits, 4975485 projected actions, 4818 members.')
    print('Independent digest matches recorded history link. No transmit or truth authority in project receipt.')
    wrong=[('accepted_sha256',e['prior']['project']),('manifest_sha256',e['project_pin']['cache_sha256']),
           ('spec.link',e['manifest_sha256']),('spec.files',4817),('spec.sender',142),('spec.receiver',241),
           ('spec.item13_sha256',INV),('spec.inventory_sha256',ITEM),('spec.stage','s20261006')]
    wrong+=[('prior.'+k,SHA[k]) for k in ('build','compare','project')]
    wrong+=[('project_pin.'+k,v+1 if type(v) is int else ORDER) for k,v in e['project_pin'].items()]
    for key,val in wrong:
        x=deepcopy(e)
        fields=key.split('.')
        target=x if len(fields)==1 else x[fields[0]]
        target[fields[-1]]=val
        try:check_prior(x,e)
        except ValueError:continue
        raise AssertionError(key)
    print('Rejected',len(wrong),'substitutions before any use. Administrative comparison only.')
