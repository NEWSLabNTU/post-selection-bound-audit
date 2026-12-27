"""Test only. The whole PC route on one synthetic host through the programs' own entry points: classify, build, issue, collect of wire08b.py;
issue and collect of both wire.py; the original transport contact08.py with only its ssh call answered by the synthetic host; receive_tail.py main.
Then the altered streams of intake_walk.py. intake_walk2.py ROOT (fresh host with the old order numbers, 08B NOT sent)"""
import sys,os,json,types,time,subprocess,re
rootname=sys.argv[1]
src=open('cases_ocert2.py',encoding='utf-8').read();sys.argv=['x',rootname,'i']
exec(compile(src[:src.index('def later(')],'cases_ocert2.py','exec'))
z3=json.loads((root/'subst3.json').read_bytes());numbers=[(int(a),b) for a,b in z3['numbers']]
X=root/'t5/line/exec/cl1330_mt';TT=X/'tail08';LL=X/'link08prod';LL.mkdir(parents=True)
def put_in(p,b):p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
put_in(LL/'contact08.py',(M/'link08prod/contact08.py').read_bytes())
put_in(root/'t5/cl1330_keyan10/mt/primary30/order_return.py',(E.parents[1]/'cl1330_keyan10/mt/primary30/order_return.py').read_bytes())
for a,b in (('b08','b08_r3'),('original','original'),('ocert08','ocert08_r4'),('ocert07','ocert07_r4')):
    for p in (root/'pc'/a).iterdir():
        if p.is_file():put_in(TT/b/p.name,p.read_bytes())
sub=Sub(root,z3['digests'],numbers)
put_in(TT/'intake/receive_tail.py',sub('receive_tail.py',(TAIL/'intake/receive_tail.py').read_bytes()).replace(b'/usr/bin/python3',posix(root).encode()+b'/bin/python3'))
sends=[]
def ssh(args,input=None,capture_output=None,timeout=None):
    """The far end of the connection: the same bytes go into 'bash -s' of the synthetic host."""
    assert args[0]=='ssh' and args[-2]=='thsxw@10.4.42.139' and args[-1]=='bash --noprofile --norc -s' and timeout==55
    e={k:v for k,v in os.environ.items() if k not in ('PATH','Path')};e['PATH']=str(root/'bin')+';C:\\Program Files\\Git\\usr\\bin'
    for _ in range(3):
      p=RUN([BASH,'--noprofile','--norc','-c','PATH='+posix(root/'bin')+':/usr/bin:/bin; exec bash --noprofile --norc -s'],input=input,capture_output=True,env=e)
      if p.returncode<256:break   # above: this PC could not start the shell at all (out of memory), nothing ran
    sends.append(sha(input));return p
RUN=subprocess.run
def call(path,*args):
    """One command line of a PC program. Gives its exit state and what the transport stored."""
    import io,contextlib,runpy
    before=set(LL.iterdir());out=io.StringIO();old=sys.argv;sys.argv=[str(path),*map(str,args)];keep=dict(sys.modules);path0=list(sys.path);rc=0
    for n in ('install',):sys.modules.pop(n,None)
    subprocess.run=ssh
    try:
        with contextlib.redirect_stdout(out):runpy.run_path(str(path),run_name='__main__')
    except SystemExit as e:rc=e.code
    except Exception as e:rc=type(e).__name__+': '+str(e)[:90]
    finally:subprocess.run=RUN;sys.argv=old;sys.path[:]=path0;[sys.modules.pop(n) for n in set(sys.modules)-set(keep)]
    new={p.suffix[1:]:p for p in set(LL.iterdir())-before};return rc,out.getvalue(),new
bad=0
def line(name,ok,**k):
    global bad;bad+=not ok;print('PASS' if ok else 'FAIL',name,'|',json.dumps(k,sort_keys=True,default=str)[:700],flush=True)
def h(p):return sha(p.read_bytes())
def take(*args):
    rc,out,_=call(TT/'intake/receive_tail.py',*args)
    try:return json.loads(out)
    except ValueError:return dict(state='refused',why=rc)
docs=root/'t5/docs';docs.mkdir()
for n,b in zip(('ruling','review','request'),K.documents()):put_in(docs/n,b)
W8=TT/'b08_r3/wire08b.py'
# 08B
rc,out,new=call(W8,'classify','t1');saved=new['out'];seen_=[l for l in saved.read_bytes().splitlines(True) if l.startswith(b'{')];s=json.loads(seen_[0]);line('classify',rc==0 and s['row']=='RESOURCE_MARGIN',rc=rc,row=s['row'])
rc,out,_=call(W8,'listing');names=out.strip();tk,impl=K.ticket(s);line('listing',rc==0 and names==impl)
put_in(docs/'ticket',tk);args=[names,docs/'ticket',sha(tk),docs/'ruling',docs/'review',docs/'request',saved]
rc,out,new=call(W8,'build',*args);n0=len(sends);line('build sends nothing',rc==0 and not new,out=out);built=out.split()[1]
rc,out,new=call(W8,'collect',names,sha(tk),'c0');r=take('08b','c0',h(new['out']),h(new['status']),names,sha(tk));line('collect before the issue',r['state']=='NOT_SENT',r=r)
rc,out,new=call(W8,'issue',*args);line('issue 08B',rc==0 and sends[-1]==built and (TT/'b08_r3/dispatch08b.sh').exists(),rc=rc,tail=out[-60:])
rc,out,new2=call(W8,'issue',*args);line('second issue refused',rc not in (0,None) and sends[-1]==built and not new2,rc=rc)
rc,out,new=call(W8,'collect',names,sha(tk),'c1');o8,s8=h(new['out']),h(new['status']);r=take('08b','c1',o8,s8,names,sha(tk));line('intake 08B',r['state']=='SEALED' and r['peak_mm']['all64']<20,r=r)
r=take('08b','c1',o8,s8,names,'1'*64);line('intake 08B under another ticket',r['state']=='refused',r=r)
r=take('08b','c1','1'*64,s8,names,sha(tk));line('intake 08B with another stream digest',r['state']=='refused',r=r)
# the certificates
def grant_file(s,name,**k):
    g=R.grant(s,**k);b=enc(g);put_in(docs/name,b);return docs/name,sha(b),g['package']
put_in(docs/'ruling_cert',R.RULING)
for s in ('08','07'):
    P_=TT/('ocert'+s+'_r4');path,pin,package=grant_file(s,'grant'+s)
    rc,out,new=call(P_/'wire.py','collect',package,path,pin,s,'c0');line(s+' collect before the issue',rc==1 and b'' != new['err'].read_bytes(),rc=rc,err=new['err'].read_bytes()[-80:])
    n0=len(sends);rc,out,new=call(P_/'wire.py','issue',package,path,pin,docs/'ruling');line(s+' issue with another ruling refused on the PC',rc not in (0,None) and len(sends)==n0,rc=rc)
    if s=='08':
        c=Change();card(free=8191)(c);(root/'no_job').write_bytes(b'')
        rc,out,new=call(P_/'wire.py','issue',package,path,pin,docs/'ruling_cert');os.remove(root/'no_job');line(s+' issue',rc==0 and (P_/'dispatch_cert08.sh').exists(),rc=rc,tail=out[-60:])
        rc,out,new=call(P_/'wire.py','collect',package,path,pin,s,'c1');r=take('cert',s,'c1',h(new['out']),h(new['status']),path,pin);line(s+' delivered, not begun: refused, collect again',r['state']=='refused',r=r)
        p=job('08');waits('08');rc,out,new=call(P_/'wire.py','collect',package,path,pin,s,'c2');r=take('cert',s,'c2',h(new['out']),h(new['status']),path,pin);line(s+' waits for the card',r['state']=='WAITING' and r['last_wait']['free']==8191,r=r)
        c.back();p.communicate(timeout=90)
    else:rc,out,new=call(P_/'wire.py','issue',package,path,pin,docs/'ruling_cert');line(s+' issue',rc==0 and (P_/'dispatch_cert07.sh').exists(),rc=rc,tail=out[-60:])
    rc,out,new=call(P_/'wire.py','collect',package,path,pin,s,'c3');o,t=h(new['out']),h(new['status']);r=take('cert',s,'c3',o,t,path,pin);line(s+' intake closed',r['state']=='CLOSED',rc=rc,r=r)
    r=take('cert',s,'c3',o,'1'*64,path,pin);line(s+' intake with another status digest',r['state']=='refused',r=r)
    n0=len(sends);rc,out,new=call(P_/'wire.py','issue',package,path,pin,docs/'ruling_cert');line(s+' second issue refused on the PC',rc not in (0,None) and len(sends)==n0,rc=rc)
# a supervisor that was killed: job folder ended, the number's own folder without an end
b=NEW['08'];os.rename(b/'EXIT',root/'EXIT_kept');path,pin,package=grant_file('08','grant08b');q=CODE['08']/'EXIT'
os.chmod(q,0o600);old=q.read_bytes();q.write_bytes(b'137\n');P_=TT/'ocert08_r4'
rc,out,new=call(P_/'wire.py','collect',package,path,pin,'08','c4');r=take('cert','08','c4',h(new['out']),h(new['status']),path,pin);line('08 killed after its start',r['state']=='STOPPED_WITHOUT_RECORD',r=r)
q.write_bytes(old);rc,out,new=call(P_/'wire.py','collect',package,path,pin,'08','c5');r=take('cert','08','c5',h(new['out']),h(new['status']),path,pin);line('08 ends while it is read',r['state']=='refused' and 'collect again' in str(r['why']),r=r)
os.rename(root/'EXIT_kept',b/'EXIT')
print('failures',bad,'sends',len(sends));sys.exit(bool(bad))
