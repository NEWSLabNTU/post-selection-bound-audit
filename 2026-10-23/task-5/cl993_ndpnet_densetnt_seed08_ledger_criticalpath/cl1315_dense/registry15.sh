set -eu
date -Is
/usr/bin/python3 -IBS - <<'PY'
"""Only the named B1 reservation and binding, prior B1 ticket and issue timestamp. No state poll."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import stat, os, pwd, socket, hashlib, json, re
host='newslab-118-server'
assert socket.gethostname()==host and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
attempt='DT-B1-CL1307-a01'
reg=Path('/home/thsxw/.dot_issue_DT-B1-CL1307-a01')
base=Path('/home/thsxw/dense_B1_cl1306')
roots=[str(base),'/mnt/renegade/thsxw/dense_B1_cl1306']
R='499e87257d232886a342b88a1233a7d639c3a1781148d60ee62ae6a28c5f135d'
B='02c6306ffc41c221728e22bf7eb81eaabcbe23df3d5135d6d2cca2b3f0866593'
M='0ff830ded961471952a148495457f842ded9479114652290241253afd2f2df03'
O='b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5'
Q='ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec'
C='1412aca1fed041ae1fe40b8029863bcf222bec63a224334782c004237e92abb0'
V='f94750d43a691acc692213555508a001a49ad3037659ee48b6ce24770c64fd04'
A='e33353dc9183b3a29f549bade952bb91ad9c30c187a465b94870ac9d52a71bc0'
CMD='4ebb1d6d8e654cc481b3810797a8ba3c1ffcd346f831219de70e333230933cf4'
py='/home/thsxw/cl820/cl823/venv/bin/python'
tz=timezone(timedelta(hours=8))
def sha(x):return hashlib.sha256(x).hexdigest()
def read(p,pin):
    st=p.lstat()
    assert p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and st.st_nlink==1
    assert not st.st_mode & 0o022 and 0<st.st_size<=1048576
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        data=f.read(st.st_size+1)
        assert os.path.samestat(st,os.fstat(f.fileno())) and len(data)==st.st_size
    if pin:assert sha(data)==pin
    return data,st.st_mtime_ns
def unique(pairs):
    assert len(pairs)==len(dict(pairs))
    return dict(pairs)
def doc(p,pin):
    raw,mt=read(p,pin)
    d=json.loads(raw,object_pairs_hook=unique)
    assert isinstance(d,dict)
    return d,mt
def iso(x):
    if isinstance(x,(int,float)):return datetime.fromtimestamp(x,tz)
    if isinstance(x,str):
        try:
            d=datetime.fromisoformat(x.replace('Z','+00:00'))
            if d.tzinfo:return d.astimezone(tz)
        except ValueError:pass
def stamp(x):return x.isoformat() if x else 'UNKNOWN'
def align(d,names,val):
    vs=[d[k] for k in names if k in d]
    if not vs:return 'ABSENT'
    return 'MATCH' if all(x==val for x in vs) else 'DIFFERENT'
def main():
    assert reg.resolve(strict=True)==reg and reg.is_dir() and reg.stat().st_uid==os.getuid()
    r,rm=doc(reg/'reservation.json',R)
    b,bm=doc(reg/'binding.json',B)
    print('reservation_sha',R,'binding_sha',B,'both_match',True,flush=True)
    print('attempt',r.get('attempt')==attempt,b.get('attempt')==attempt,'reserved',r.get('status')=='reserved','registry',b.get('registry')==R,flush=True)
    print('reservation',*[k+'='+align(r,[k],v) for k,v in [('review',V),('owner',O),('instruction',Q),('request',Q),('claims',C),('manifest',M),('host',host)]],flush=True)
    print('binding',*[k+'='+align(b,[k],v) for k,v in [('review',V),('owner',O),('request',Q),('claims',C),('manifest',M),('host',host),('interpreter',py),('shell','/bin/bash')]],flush=True)
    for name,d in [('reservation',r),('binding',b)]:
        print(name,'root',align(d,['root'],roots[0]),'both_roots',align(d,['roots'],roots),'wave',align(d,['wave','seeds'],[20261006,20261007,20261008]))
    th=b.get('ticket')
    assert type(th)==str and re.fullmatch('[0-9a-f]{64}',th)
    argv=['/bin/bash',str(base/'package/issue.sh'),'B1','initial',M,th]
    args=sha(('\n'.join(['160898']+argv[2:])+'\n').encode())==A
    cmd=sha(b''.join(a.encode()+b'\0' for a in argv))==CMD
    print('original_arguments_pin',args,'original_live_command_pin',cmd,'binding_argv',b.get('argv')==argv,'binding_cmdsha',b.get('cmdsha')==CMD,flush=True)
    assert args and cmd
    t,tm=doc(base/(th+'.json'),th)
    print('ticket_digest',True,'registry',t['registry']==R,'scope',t['id']==attempt and t['manifest']==M and t['wave']==[20261006,20261007,20261008] and t['released'] is True,
        'owner_request_claims_review',(t['owner'],t['request'],t['claims'],t['review'])==(O,Q,C,V),'deadline_equal',b.get('deadline')==t['deadline'])
    for ref,field in [('no_prior','no_prior'),('site_admission','admission'),('admission','admission'),('quota','quota_evidence'),('quota_evidence','quota_evidence'),('evidence','evidence'),('joblog','joblog'),('totals','totals'),('roots','roots')]:
        print(ref,'vs_ticket_'+field,align(b,[ref],t[field]))
    print('no_prior_handback',align(r,['no_prior_handback'],t['no_prior']),'reservation_no_prior',align(r,['no_prior'],t['no_prior']))
    rt=iso(r.get('at',r.get('reserved_at')))
    bt=iso(b.get('at',b.get('bound_at')))
    issue_raw,_=read(base/'issue-initial/time',None)
    issue=iso(issue_raw.decode().strip())
    start=iso('2026-12-17T14:29:59.589080+08:00')
    deadline=iso(t['deadline'])
    print('reservation_at',stamp(rt),'binding_at',stamp(bt),'issue_at',stamp(issue),'start_at',stamp(start),'deadline',stamp(deadline),'issue_time_sha',sha(issue_raw))
    print('mtime_only',*[stamp(iso(x/1e9)) for x in (rm,tm,bm)])
    print('reservation_issue_start_deadline',rt<=issue<=start<=deadline if rt and issue else 'UNKNOWN',
        'binding_explicit_order',rt<=bt<=start if rt and bt else 'UNKNOWN',
        'mtime_order_to_start',rm<=tm<=bm<=int(start.timestamp()*1e9),
        'binding_mtime_before_issue_second',bm<int(issue.timestamp()*1e9) if issue else 'UNKNOWN')
try:main()
except Exception as e:
    import sys
    print('HOLD',type(e).__name__,sys.exc_info()[2].tb_lineno)
    raise SystemExit(1)
PY
date -Is
