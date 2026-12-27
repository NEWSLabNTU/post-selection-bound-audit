"""Independent PC review for accepted projection receipts. No opening data or device use."""
from pathlib import Path
from datetime import datetime
import hashlib,json,sys,io,zipfile,re
assert __debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode
M=Path(__file__).resolve().parent
T=M.parent
D=T/'cl1330_keyan10/wf/approval22/preflight13/project_pc02/issue_WF7B241_PROJECT_A01'
A=T/'cl1330_keyan10/wf/approval22/preflight13/compare01/issue_WF7B241_COMPARE_A01/'
def exact(p,h):
    raw=p.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==h
    return raw
ns={'__file__':str(M/'wf_admin_review_01.py'),'__name__':'pc_review'}
exec(compile(exact(M/'wf_admin_review_01.py','da9abad8fd53adb6a7a498899f15ff9a172c106a135687bc37347240e60206ab'),'wf_admin_review_01.py','exec'),ns)
dec,H,pack,pin,log=[ns[k] for k in ('decode','H','packed','pin','log')]
item='f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6'
inv='7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'
parent='959697f1bd04e1649253dad370de71a2a2042953fac4e313d4c70ab0109f38b3'
def manifest_link(done,z,m):
    assert set(z)=={'windows','actions','cache_sha256','projection_sha256','common_sha256','comparison_sha256','preflight_sha256'}
    assert z['windows']==4817 and type(z['actions'])==int and z['actions']>=4817
    for k,h in z.items():
        if k.endswith('_sha256'):pin(h)
    assert pin(m)!=z['cache_sha256']
    return H(pack(dict(item13=item,inventory=inv,stage='project',origin=241,target=142,done=pin(done),project=z,members=m,prior=[])))
def review(order,received,cmp):
    prev=dec(exact(A/'accepted.json',cmp))
    assert prev['order']==parent and prev['receipt']['checked']['pass'] is True
    d=dec(exact(D/'accepted.json',received))
    assert d['order']==pin(order) and d['send_history_permit'] is d['truth_join'] is False
    g=dec(exact(D/'order.json',order))
    assert g['issue']=='WF7B241_PROJECT_A01' and g['phase']=='project' and g['inventory']==inv and g['item13_sha256']==item
    assert g['compare_order']==parent and g['compare_accepted_sha256']==cmp
    assert g['accepted_comparison']==prev['receipt']['checked']['comparison_sha256']
    assert g['compare_done_sha256']==prev['receipt']['done'] and g['truth_join'] is False
    perm=dec(exact(D/'permit.json',pin(g['permit'])))
    assert perm['prior']=={'build':g['build_done_sha256'],'compare':g['compare_done_sha256']}
    assert perm['accepted_comparison']==g['accepted_comparison'] and perm['phase']=='project' and perm['truth_join'] is False
    bud=dec(exact(D/'budget.json',pin(g['s05_sha256'])))
    assert bud==dec(exact(M/'WF7B_PROJECTION_ESTIMATE_01.json','61e308a39754b019818a7837de347ccb2b3fe1c3350d3a8d8097850223efc8dd'))['budget']
    assert prev['terminal']['n']<d['begin']['n']<d['ready']['n']<d['terminal']['n']
    b,r,e=[log(D,d[key],filename+'.sh') for key,filename in (('begin','start'),('ready','status'),('terminal','collect'))]
    assert [u['status'] for u in (b,r,e)]==['STARTED','READY','COMPLETE']
    assert all(b[k]==r[k]==e[k] for k in ('issue','order','began','access','spent'))
    assert b['order']==b['began']['order']==order and g['issue']==b['issue']==b['began']['session']
    assert b['placement']==r['placement']==b['began']['placement']
    assert b['access']==H(pack(dict(inventory=inv,phase='project',permit=g['permit']))+b'\n')
    assert prev['receipt']['ended_ns']<g['not_before_ns']<=b['began']['began_ns']<g['expires_ns']
    assert e['ended_ns']>=b['began']['began_ns'] and e['wait_rc']==0 and e['samples']>=2
    assert e==d['receipt'] and e['receipt_sha256']==r['receipt_sha256']==H(pack({k:v for k,v in e.items() if k!='receipt_sha256'}))
    for key in ('spent','access','done','pending','summary_sha256','trace_sha256','exit_sha256'):pin(e[key])
    assert (D/'ready.json').read_bytes()==pack(dict(begin=d['begin'],ready=d['ready']))
    assert (D/'accept.reserved').read_bytes()==pack(dict(order=order,receipt=e['receipt_sha256'],n=d['terminal']['n']))
    c=e['checked']
    assert set(c)=={'project_pin','batch_sha256','pass','manifest_sha256'} and c['pass'] is True
    pin(c['batch_sha256'])
    assert c['project_pin']['comparison_sha256']==g['accepted_comparison']
    link=manifest_link(e['done'],c['project_pin'],c['manifest_sha256'])
    print('accepted',received,'done',e['done'],'order',order)
    print('start_ns',b['began']['began_ns'],'end_ns',e['ended_ns'],'wait',e['wait_rc'],'samples',e['samples'])
    print('checked',c)
    print('history link from committed administrative digests',link,'not a transfer permit')
def example():
    raw=exact(T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split/pc22/sources/site241/first22_r3/COLD.zip','14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa')
    with zipfile.ZipFile(io.BytesIO(raw)) as z:src=z.read('code/split.py')
    n={}
    assert H(src)=='7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3'
    exec(compile(src,'split.py','exec'),n)
    ix={'schema':'cl787-history-v1','K':31,'slots':32,'windows':[]}
    expected={}
    for i in range(4817):
        k={'recording_id':'fixture','anchor_us':i,'center_id':'ego'}
        wid=H(pack(k))
        h=H(('record-'+str(i)).encode('ascii'))
        ix['windows'].append(dict(key=k,window_id=wid,shard_sha256=h))
        expected['cache/'+wid+'.npz']=h
    test=H(pack(ix));expected['cache/INDEX.json']=test
    members=n['cache_members'](ix,test)
    assert expected==members and len(members)==4818
    z={'windows':4817,'actions':4817,'cache_sha256':test}
    z.update({k+'_sha256':H(k.encode('ascii')) for k in ('projection','common','comparison','preflight')})
    done=H(b'fixture done')
    assert n['handoff_link'](item,inv,'project',done,z,members,[])==manifest_link(done,z,H(pack(expected)))
    try:manifest_link(done,z,test)
    except AssertionError:pass
    else:raise AssertionError()
    print('SYNTHETIC: 4817 fixture identities / 4818 manifest entries / handoff_link identical to frozen split / index substitution refused. No station, cache, input, order, or transfer.')
if __name__=='__main__':
    if len(sys.argv)==1:example()
    else:review(*sys.argv[1:])
