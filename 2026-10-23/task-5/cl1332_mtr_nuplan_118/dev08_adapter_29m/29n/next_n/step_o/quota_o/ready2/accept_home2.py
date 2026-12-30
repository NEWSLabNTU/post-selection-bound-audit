"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[6]
pins={
 "C8700": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_PREP_LIVE_LINKS_29O.md",
  "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
 ],
 "C8701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt",
  "3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637"
 ],
 "C8706": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/P12_HOME_EFFECTIVE_29O.sh",
  "064507542809db0db5c9b89d55912ac5a472ba89db2737b21d1b3e6adf6e5ec8"
 ],
 "C6366": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/capacity_29o.sh",
  "fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C6576": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/HANDOFF_QUOTA_O.md",
  "4ab1c7ed5b9ef71bf105f1671d161e000d73976750daf3d46a449b436967730e"
 ],
 "C6577": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/CLAIMS_HANDOFF_QUOTA_O.txt",
  "ed240286f16c164022e9dc513fc933cf3b62e090f5d38d03e33cf2dce6cc73bc"
 ],
 "C8400": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "C8401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
  "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/accept_home2.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    for k,n,h in (('C8708','PLAN_HOME2.md',sys.argv[2]),('C8709','CLAIMS_PLAN_HOME2.txt',sys.argv[3])):pins[k]=[str((W/n).relative_to(T)),h]
    pair('C8708','C8709')
    pair('C8700','C8701')
    pair('C8400','C8401')
    import ast,types,traceback
    from copy import deepcopy
    from types import SimpleNamespace as NS
    data={k:raw(k) for k in pins if k not in ('C8400','C8401') and not pins[k][0].split('/')[-1].startswith(('PLAN_','CLAIMS_PLAN_'))}
    def mod(k):
        m=types.ModuleType(k)
        exec(compile(data[k],k+'.py','exec',dont_inherit=True),m.__dict__)
        return m
    counts={}
    def yes(tag,value,want):
        eq(tag,value,want)
        key=tag.split('.')[0]
        counts[key]=counts.get(key,0)+1
    def no(tag,why,fn):
        try:fn()
        except ValueError as exc:observed=str(exc)
        else:observed='ACCEPT'
        yes(tag,observed,why)
    def finish():
        for k,b in data.items():eq('post '+k,sha((T/pins[k][0]).read_bytes()),pins[k][1])
        me()
        log('RESULT: PASS')
    def cases():
        import shlex,builtins,errno,ctypes,struct
        text=data['C8706'].decode('ascii')
        yes('A.prefix',text.split('import ctypes')[0]==data['C6366'].decode('ascii').split('import json')[0],True)
        yes('A.LF',(text.endswith("'\n"),'\r' in text,text.count("'")),(True,False,4))
        words=shlex.split('\n'.join(text.splitlines()[6:]))
        yes('A.argv',(len(words),words[0],words[2:4]),(5,'exec',['-IBS','-c']))
        guards={x.targets[0].id:ast.literal_eval(x.value.args[0]) for x in ast.parse(data['C3895']).body
                if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name) and x.targets[0].id in ('DENY','RM')}
        yes('A.guards',{k:re.findall(v,text) for k,v in guards.items()},{'DENY':[],'RM':[]})
        code=compile(words[4],'p12_home','exec',dont_inherit=True)
        def run(ch='ok'):
            calls=[]
            output=[]
            clock=iter([30,33])
            s=NS(st_mode=0o40700,st_ino=71,st_dev=4,st_uid=1000090,st_gid=9 if ch=='gid' else 8)
            def open_fd(p,flags):
                if p!='/home/thsxw' or flags!=15:raise AssertionError('not home')
                calls.append(('open',p))
                return 17
            def room(fd):
                calls.append(('free',fd))
                first=calls.count(('free',fd))==1
                return NS(f_flag=int(ch=='ro'),f_frsize=4096,f_bavail=9 if first else 8,
                          f_blocks=40,f_favail=20 if first else 21,f_files=50)
            uid=1000090
            io=NS(getuid=lambda:uid,geteuid=lambda:uid+int(ch=='uid'),getegid=lambda:8,
                uname=lambda:NS(nodename='newslab-server-241',sysname='Linux',
                  machine='arm' if ch=='arch' else 'x86_64',release='5.13.0' if ch=='kernel' else '5.15.0'),
                path=NS(realpath=lambda p,strict:p,samestat=lambda a,b:ch!='swapped'),
                access=lambda *a,**kw:True,W_OK=2,X_OK=1,O_RDONLY=1,O_DIRECTORY=2,O_CLOEXEC=4,O_NOFOLLOW=8,
                open=open_fd,close=lambda f:calls.append(('close',f)),fstat=lambda f:s,
                fstatvfs=room,stat=lambda p,follow_symlinks:s,ST_RDONLY=1)
            err=[0]
            def fs(fd,buf):
                calls.append(('type',fd))
                struct.pack_into('<Q',buf,0,999 if ch=='other' else 0x58465342 if ch=='xfs' else 0xef53)
                return 0
            def syscall(n,fd,cmd,who,buf):
                command=cmd.value>>8
                kind=cmd.value&255
                calls.append((n.value,fd,command,kind,who.value))
                if n.value!=443 or fd!=17 or kind not in range(3):raise AssertionError('abi')
                if command==0x800005 and who.value==0:
                    if ch=='denied':err[0]=errno.EPERM;return -1
                    if ch=='unsupported':err[0]=errno.EINVAL;return -1
                    if ch=='off' or (kind==2 and ch!='project'):
                        err[0]=errno.ESRCH
                        return -1
                    return 0
                if not(command==0x800007 and (kind,who.value) in ((0,uid),(1,8))):
                    raise AssertionError('outside query')
                if ch=='late-error':err[0]=errno.ESRCH;return -1
                fields=[25,19,1024,0,0,1,0,0,15] if kind==0 else [32,0,512,15,14,2,0,0,15]
                if ch=='mask':fields[-1]=13
                if ch=='zero':fields[2]=60000
                if ch=='uncapped':fields[:2]=[0,0];fields[3:5]=[0,0]
                struct.pack_into('<8QI',buf,0,*fields)
                return 0
            fake=NS(c_long=ctypes.c_long,c_uint=ctypes.c_uint,sizeof=lambda x:8,
                get_errno=lambda:err[0],create_string_buffer=ctypes.create_string_buffer,
                CDLL=lambda *a,**kw:NS(fstatfs=fs,syscall=syscall))
            stubs=dict(ctypes=fake,os=io,time=NS(time_ns=lambda:next(clock)))
            def local(n,*a,**kw):
                if n in stubs:return stubs[n]
                if n not in ('json','struct','stat','sys','errno'):raise AssertionError(n)
                return builtins.__import__(n,*a,**kw)
            env={'__name__':'__main__','__builtins__':dict(vars(builtins),__import__=local,print=output.append)}
            rc=0
            try:exec(code,env)
            except SystemExit as e:rc=e.code
            if len(output)!=1 or (calls and calls[-1]!=('close',17)):raise AssertionError('retention')
            return rc,json.loads(output[0]),calls
        ok,a,ops=run()
        yes('A.request',ops,[('open','/home/thsxw'),('type',17),('free',17),
              (443,17,0x800005,0,0),(443,17,0x800007,0,1000090),(443,17,0x800005,1,0),
              (443,17,0x800007,1,8),(443,17,0x800005,2,0),('free',17),('close',17)])
        yes('B.scope',(ok,a), (0,dict(scope='P12_HOME_29O',interval=[30,33],device=4,inode=71,
            fs='ext-family',free=[32768,20],status=['active','active','inactive_report'],
            account_candidate=[18432,12],policy=None)))
        for k,w in [('off',[32768,20]),('uncapped',[32768,20]),('zero',[0,12]),('xfs',[18432,12]),
                    ('mask',[None,None]),('gid',[None,None]),('project',[None,None]),('other',[None,None])]:
            rc,d,ops=run(k)
            yes('B.'+k,[rc,d['account_candidate'],d['policy']],[0,w,None])
        yes('B.gid-scope',[x for x in run('gid')[2] if len(x)==5 and x[2]==0x800007 and x[3]==1],[])
        yes('B.project-state',run('project')[1]['status'][2],'active_unresolved')
        for key in ('uid','arch','kernel','swapped','ro'):
            yes('C.'+key,run(key)[:2],(1,dict(state='unverified',error='ValueError',errno=None)))
        for key,e in [('denied',errno.EPERM),('unsupported',errno.EINVAL),('late-error',errno.ESRCH)]:
            rc,d,ops=run(key)
            yes('C.'+key,(rc,d,len([x for x in ops if len(x)==5])),
                (1,dict(state='unverified',error=type(OSError(e,'quota_read')).__name__,errno=e),2 if key=='late-error' else 1))
        eq('counts',counts,dict(A=5,B=11,C=8))
        eq('total',sum(counts.values()),24)
    try:cases()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finish()
print('PC-only synthetic. Original output under records.')
