"""One pre-issue admission, exact existing journals only. No old seat, branch or fallback."""
import os,sys,time,hashlib,json,stat,traceback
from pathlib import Path
D=Path(__file__).resolve().parent
J=D.parent
sys.path[:0]=[str(J),str(J/'code')]
PAIR='a59295af704e99fd7f3d0b16ad7b0cf27c182ce315e209fc84c667aebd14f200'
HOLD='056e3841f7eb91839550bdf7ab7664124c9d2753cd2e4a9a15c78c6e4807e709'
FILES={'B3-source':'22f48ed28015ea93ed30b10921751f3ce81b81bf4aa65a2232a57ee097b4a274',
       'B3-intake':'2d34336151a2aeb1d07c7329765a059fdf9c43d124021c9a37137c3e18469d6d'}
def need(x):
    if not x:raise ValueError('hold')
def meta(p):
    st=p.lstat()
    need(stat.S_ISREG(st.st_mode) and stat.S_IMODE(st.st_mode)==0o600 and st.st_nlink==1 and st.st_uid==os.getuid())
    return st
def intact():
    names=set(os.listdir(J))
    prior={n for n in names if n.startswith('hold24-')}
    if r=='B3-source':
        need(prior=={'hold24-prepared'})
        f=J/'hold24-prepared'
        meta(f)
        need(hashlib.sha256(f.read_bytes()).hexdigest()==HOLD)
    else:need(not prior)
    need(not names.intersection(('draft24','summary24','prepared24','go24','authorized24','halt24')))
    need(('closed24' in names)==(op in ('close','accept')))
    need('DenseTNT-LAB-A-accepted' not in names)
    need(not any(n.startswith('fault-') for n in os.listdir(D)))
    need(not any(n.startswith('DenseTNT-LAB-'+r+'-'+s) for n in names for s in ('failure','fault')))
def mark(n):
    os.mkdir(n,0o700,dir_fd=dd)
    os.fsync(dd)
def until(p,by,ready=False):
    while time.time()<by:
        intact()
        if os.path.lexists(D/'outer.exited'):raise RuntimeError('outer exit')
        if os.path.lexists(p):
            if not ready:
                st=p.lstat()
                need(stat.S_ISDIR(st.st_mode) and st.st_uid==os.getuid())
                return
            # Only read the immutable, nonempty, complete public JSON via snapshot below.
            a=meta(p)
            if a.st_size>0:
                need(a.st_size<=8192)
                with p.open('rb') as f:
                    f.seek(-1,2)
                    if f.read(1)==b'}':return
        time.sleep(.25)
    raise TimeoutError()
def process():
    intact()
    import entry24 as q
    q.site.local_role(r)
    q.folder(dd);q.folder(fd)
    l=q.site.materialize(q.MAN,r,str(J/'code'),str(J))
    u=q.prior(fd,'pair24')
    need(q.ident(u)==FILES[r] and q.ident(u['pair'])==PAIR and time.time()<u['pair']['expiry'])
    limit=u['issue_by']
    tag=q.hand.prefix(r)
    if op in ('admission','prepared','issue'):
        q.unspent(fd,r)
        need(time.time()<limit)
    if op=='admission':
        need(os.environ['TMUX'] and os.environ['TMUX_PANE'] and not os.isatty(0))
        need((D/'outer.start').read_text().split()[:2]==[str(os.getppid()),os.environ['TMUX_PANE']])
        mark('entered')
        z=q.prior(fd,'plan24')
        need(q.ident(z)==u['plan_file'])
        st=dict(session=os.environ['TMUX_PANE'],detached=True,original_register=True,site_pass=True,
                hold=False,valid_through=u['drive']['through'])
        t=dict(z['release'],expiry=u['pair']['expiry'])
        e=dict(z['evidence'],issue_by=limit)
        d=q.inputs.draft(l,z['plan'],st,e,t,pair=u['pair'],drive=u['drive'],pair_pins=q.prior(dd,'permit')['pair_pins'])
        mark('assembled')
        q.dense_drive.bind(d['plan'],d['release'])
        q.parent14.requirements(d,r)
        q.parent14.admit(fd,r,d)
        pin=q.record(dd,'draft',d)
        summary=dict(dossier=pin,release=d['release_pin'],role=r,plan=q.ident(d['plan']),pair=PAIR,
                     parent=l['parent_command'],command=l['command'],pane=st['session'],pid=os.getpid(),
                     outer=os.getppid(),permit=q.ident(q.prior(dd,'permit')))
        q.record(dd,'summary',summary)
        mark('prepared')
        until(D/'authorized',limit)
        need(q.prior(dd,'go')==summary)
        q.unspent(fd,r)
        intact()
        need(time.time()<limit and q.ident(q.prior(dd,'draft'))==pin)
        result=q.site.run_once(q.MAN,str(J),d,pin,d['release_pin'])
        q.record(fd,'closed24',result)
        return
    if op=='prepared':
        until(D/'prepared',min(limit,time.time()+60))
        return q.report(**q.prior(dd,'summary'))
    x=json.loads(sys.argv[3])
    need(x['pair']==PAIR)
    if op=='issue':
        need(q.prior(dd,'summary')==x and q.ident(q.prior(dd,'draft'))==x['dossier'])
        need(q.ident(q.prior(dd,'permit'))==x['permit'] and (D/'prepared').is_dir())
        need(not os.path.lexists(D/'outer.rc'))
        q.record(dd,'go',x)
        mark('authorized')
        until(J/(tag+'ready'),min(limit,time.time()+60),True)
        v=q.hand.snapshot(fd,r,u['pair'])
        return q.report(role=r,receipt=v,pin=q.ident(v))
    if op=='publish':
        need((D/'authorized').is_dir() and not os.path.lexists(D/'outer.rc') and time.time()<limit)
    else:
        need(op in ('close','accept') and (D/'outer.exited').is_dir())
        meta(D/'outer.rc')
        need((D/'outer.rc').read_text().split()[0]=='0')
        meta(J/'closed24');meta(J/(tag+'outer20'))
        if op=='accept':
            need(r==q.I and q.prior(fd,'closed24')==x['records'][r])
            need(x['records'][r]==q.hand.closed(fd,r,u['pair'],q.prior(fd,tag+'outer20')))
    return q.main(fd,r,l,op,x)
if __name__=='__main__':
    os.umask(0o077)
    op,r=sys.argv[1:3]
    fd=os.open(J,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
    dd=os.open(D,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
    try:
        process()
    except BaseException as ex:
        fault=dict(kind=type(ex).__name__,frames=[(Path(f.filename).name,f.name,f.lineno)
                  for f in traceback.extract_tb(ex.__traceback__)],op=op,when=time.time_ns())
        with (D/('fault-'+op)).open('x') as f:
            json.dump(fault,f);f.flush();os.fsync(f.fileno())
        print('HOLD',json.dumps(fault),flush=True)
        raise SystemExit(1)
    finally:
        os.close(dd);os.close(fd)
