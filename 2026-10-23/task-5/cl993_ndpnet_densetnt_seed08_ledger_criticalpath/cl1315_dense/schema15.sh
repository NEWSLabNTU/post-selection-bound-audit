set -eu
date -Is
/usr/bin/python3 -IBS - <<'PY'
"""Two pinned administrative documents only. No ticket or payload."""
import hashlib,json,os,stat,pwd,socket,re,datetime as dt
from pathlib import Path
assert socket.gethostname()=='newslab-118-server' and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
root=Path('/home/thsxw/.dot_issue_DT-B1-CL1307-a01')
expected='DT-B1-CL1307-a01'
pins={'reservation':'499e87257d232886a342b88a1233a7d639c3a1781148d60ee62ae6a28c5f135d',
      'binding':'02c6306ffc41c221728e22bf7eb81eaabcbe23df3d5135d6d2cca2b3f0866593'}
def unique(pairs):
    assert len(dict(pairs))==len(pairs)
    return dict(pairs)
def doc(k):
    p=root/(k+'.json')
    s=p.lstat()
    assert p.resolve(strict=True)==p and stat.S_ISREG(s.st_mode) and s.st_uid==os.getuid() and s.st_nlink==1 and 0<s.st_size<=1048576
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        b=f.read(s.st_size+1)
        assert len(b)==s.st_size and os.path.samestat(s,os.fstat(f.fileno()))
    assert hashlib.sha256(b).hexdigest()==pins[k]
    d=json.loads(b,object_pairs_hook=unique)
    assert isinstance(d,dict)
    return d
def timefmt(v):
    z=dt.timezone(dt.timedelta(hours=8))
    try:
        if isinstance(v,str) and re.fullmatch(r'2026-12-1[67][ T].{5,30}',v):
            a=dt.datetime.fromisoformat(v.replace('Z','+00:00'))
            return a.astimezone(z).isoformat() if a.tzinfo else a.isoformat()+' TZ_UNSPECIFIED'
        if type(v) in (float,int):
            for g in [1,1000,10**6,10**9]:
                if 1797350400<=v/g<1797552000:return dt.datetime.fromtimestamp(v/g,z).isoformat()
    except (ValueError,OverflowError):pass
    return 'UNRESOLVED'
def safe(k):
    return re.fullmatch('[A-Za-z][A-Za-z0-9_]{0,39}',k) and not re.search('secret|cred|pass|token|auth|cookie|private|key|cert|[0-9a-f]{14}',k,re.I)
def walk(d,pre='',depth=0):
    print(pre+'fields',sorted(k for k in d if safe(k)),'withheld',sum(not safe(k) for k in d))
    for k,v in d.items():
        if not safe(k):continue
        key=pre+k
        low=k.lower()
        if isinstance(v,dict):
            if depth<2:walk(v,key+'.',depth+1)
            continue
        if v==expected or low in ('id','run','run_id','runid','attempt','attempt_id','attemptid','job_id','case_id','task_id','issue_id','attempt_name') or (type(v)==str and re.fullmatch('DT-B[12]-CL1307-a[0-9]{2}',v)):
            print(key,'exact_attempt',expected if v==expected else 'NO_EXACT_MATCH')
        if re.search(r'status|state|reserv|bound|issued|binding|phase|stage|consum|locked|mode|event|action|kind|prior|once|unique',low) or (type(v)==str and v.lower() in ('reserved','bound','issued','failed','closed','consumed')):
            if type(v)==bool or (type(v)==str and v.lower() in ('reserved','reservation','reserve','bind','binding','bound','final','finalized','active','pending','consumed','issued','issuing','closed','failed','cancelled','revoked','held','locked','completed','preissue','pre_issue','initial','b1','single','unused','used','ready','registered','pre_registered','preregistered')):
                print(key,'explicit_state_or_flag',v)
            elif low in ('status','state','reserved','phase','stage','bound','issued'):print(key,'state_UNRESOLVED')
        if re.search('time|date|deadline|epoch|_at|stamp|^at$|^ts$|_ts$|unix|creat|reserv|bound|issued|expir|when|^utc|^taipei',low) or (isinstance(v,str) and re.match('2026-12-1[67][ T]',v)):
            a=timefmt(v)
            if a!='UNRESOLVED': print(key,'administrative_time',a)
        if isinstance(v,list) and expected in v:print(key,'contains_attempt',expected)
        if low in ('py','python','executable','interpreter','python_path'):print(key,'matches_interpreter_path',v=='/home/thsxw/cl820/cl823/venv/bin/python')
        if low in ('bash','shell'):print(key,'matches_shell_path',v=='/bin/bash')
def main():
    records={k:doc(k) for k in pins}
    for k,v in records.items():
        print(k,'sha_match',pins[k])
        print(k,'literal_presence',[(f,f in v) for f in ('attempt','status','at','reserved_at','bound_at')])
        walk(v,k+'.')
try:main()
except Exception as e:
    print('HOLD',type(e).__name__)
    raise SystemExit(1)
PY
date -Is
