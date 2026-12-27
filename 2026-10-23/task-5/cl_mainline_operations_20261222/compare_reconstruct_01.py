from pathlib import Path
import json,hashlib,datetime,sys
H=lambda b:hashlib.sha256(b).hexdigest()
pack=lambda a:json.dumps(a,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
console=Path(__file__).resolve().parent
base=console.parent / 'cl1330_keyan10/wf/approval22/preflight13'
d=base/'build01/issue_WF7B241_BUILD_A01'
prior=(d/'order.json').read_bytes()
assert H(prior)=='26ffa7bcb4ad0206b18ed043b24a0584a491353e0baa33f6cc928c65cc2bddd8'
g=json.loads(prior)
v=json.loads((d/'permit.json').read_bytes())
assert H(pack(v))==g['permit'] and v['truth_join'] is False
acc=(d/'accepted.json').read_bytes()
a=json.loads(acc)
assert a['order']==H(prior) and a['compare_permit'] is False
accepted=a['receipt']
assert accepted['status']=='COMPLETE' and accepted['wait_rc']==0
signed,reviewfile,grantfile=sys.argv[1:]
stamp=datetime.datetime.fromisoformat(signed)
assert stamp.utcoffset()==datetime.timedelta(hours=8) and stamp.microsecond==0
t=int(stamp.timestamp())*10**9
assert t>accepted['ended_ns']
def doc(name):
    body=(console/(name+'.md')).read_bytes()
    proof=(console/('CLAIMS_'+name+'.txt')).read_text('utf-8').splitlines()
    assert H(acc).encode() in body and proof[-1]=='RESULT: PASS' and 'draft sha256 after fill: '+H(body) in proof
    return H(body)
budget=dict(stage='compare',dev=2065,interval_ms=10000,limit_bytes=128<<30,added_bytes=64<<20,added_inodes=64,unreflected_bytes=0,unreflected_inodes=0)
for m in (g,v):
    assert m['owner']=='Mainline-01a278fd-delegated-WF7B241' and m['phase']=='build'
    m.update(phase='compare',signed_at=signed,required_free_bytes=64<<20,required_inodes=64)
v['prior']={'build':accepted['done']}
g.update(issue='WF7B241_COMPARE_A01',not_before_ns=t,expires_ns=t+7200000000000,
    grant_sha256=doc(grantfile),review_sha256=doc(reviewfile),log_sha256=H(acc),
    permit=H(pack(v)),s05_sha256=H(pack(budget)),screen_bytes=37648072704,screen_inodes=104182,
    prior_launcher=g['launcher'],prior_finish=g['finish'],launcher='119a8056d6e1ce924eb9d7a78173b08a1e760b6d7ae0ae19c72f28a16c69bfaa',
    finish='d5c36fe67840b87fcb15d2b9e8dada0fd62afe9b1fc46f87f2bb9f50214a6dac',
    build_order=H(prior),build_accepted_sha256=H(acc),build_exit_sha256=accepted['exit_sha256'],
    build_done_sha256=accepted['done'],build_receipt_sha256=accepted['receipt_sha256'],
    joint_seal_sha256=H((console/'WF7B_JOINT_SEAL_20261222.json').read_bytes()))
assert not (base/'compare01/issue_WF7B241_COMPARE_A01').exists()
print('PC only',signed,doc(grantfile),doc(reviewfile),H(acc))
print('order',H(pack(g)),'permit',H(pack(v)),'budget',H(pack(budget)))
