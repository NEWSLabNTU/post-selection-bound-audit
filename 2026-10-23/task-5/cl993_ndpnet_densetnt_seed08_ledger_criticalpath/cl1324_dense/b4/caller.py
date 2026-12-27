"""241-only B4. Authenticated prepare, independently pinned issue, administrative close."""
import sys,os,time,traceback,json
from pathlib import Path
D=Path(__file__).resolve().parent
J=D.parent
sys.path[:0]=[str(D),str(J),str(J/'code')]
from registry_ab import folder,prior,write_once,I,B
from binding14 import prefix,closed
from profile13 import ident,pinned,need
import b4site24 as entry
def marker(n):
    os.mkdir(n,0o700,dir_fd=dd)
    os.fsync(dd)
def wait(n,by):
    while time.time()<by:
        names=set(os.listdir(dd))
        need(not any(x.startswith('fault-') or x in ('outer.rc','outer.exited') for x in names))
        if n in names:
            need((D/n).is_dir() and not (D/n).is_symlink())
            return
        time.sleep(.25)
    raise TimeoutError()
def untouched():
    need(not any(n.startswith(prefix(B)) or n in ('DenseTNT-CL1312-B4','B4-accepted24') for n in os.listdir(fd)))
def main():
    folder(fd);folder(dd)
    entry.site.local_role(B)
    cfg=prior(dd,'permit')
    a=prior(fd,'DenseTNT-LAB-A-accepted')
    need(ident(a)==cfg['accepted'] and a['summary']['no_hold'] is True)
    need(a['pins']=={'B3-source':'06a1d30f78f20a791188cc2063601bb9479197f3345d179095f5965686b64879',
                     'B3-intake':'22c1e20ff56b924c2aa373af98b59fabf3cbf2cc6ff0a7328249a6d49ab16a5a'})
    need(ident(prior(fd,'closed24'))==a['pins'][I])
    need(cfg['scope']=='bd2ff27090fe307373d23dc80e9b610658a18d33d0bcf765da11e5c3f3a843f0')
    need(cfg['adapter_review']=='7eb27e49e5d6c48cc497c7105274a5ae0c8060321f6f3634429afc3231300924')
    for h in ('review','resolution','accepted','caller'):pinned(cfg[h])
    need(not any(n.startswith('fault-') for n in os.listdir(dd)))
    if op=='admit':
        untouched()
        need((D/'outer.start').read_text().split()[:2]==[str(os.getppid()),os.environ['TMUX_PANE']])
        need(not os.isatty(0) and cfg['issue_by']<cfg['expiry'])
        rec=entry.prepare(fd,cfg['accepted'],cfg['review'],ident(cfg),cfg['issue_by'],cfg['expiry'])
        rec.update(pid=os.getpid(),pane=os.environ['TMUX_PANE'],outer=os.getppid())
        write_once(dd,'summary',rec)
        marker('prepared')
        wait('authorized',cfg['issue_by'])
        need(prior(dd,'go')==rec and time.time()<cfg['issue_by'])
        untouched()
        entry.issue(fd,rec)
        return
    if op=='prepared':
        wait('prepared',min(time.time()+55,cfg['issue_by']))
        print('PREPARED',json.dumps(prior(dd,'summary'),sort_keys=True))
        return
    if op=='issue':
        untouched()
        rec=prior(dd,'summary')
        need(ident(rec)==sys.argv[2] and rec['authority']==ident(cfg))
        need(ident(prior(fd,'B4-draft24'))==rec['dossier'])
        need(time.time()<cfg['issue_by'] and not os.path.lexists(D/'outer.rc'))
        write_once(dd,'go',rec)
        marker('authorized')
        print('GO',ident(rec))
        return
    need(op=='terminal' and (D/'outer.exited').is_dir())
    need((D/'outer.rc').read_text().split()[0]=='0')
    outer=prior(fd,prefix(B)+'outer20')
    x=closed(fd,B,None,outer)
    v=prior(fd,'B4-accepted24')
    need(v==dict(exit=ident(x),close=x['result'],accepted=ident(a)))
    print('B4_CLOSED',ident(v),v['close'],x['rc'],outer['rc'])
if __name__=='__main__':
    op=sys.argv[1]
    fd=os.open(J,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    dd=os.open(D,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:main()
    except BaseException as ex:
        info=dict(kind=type(ex).__name__,op=op,when=time.time_ns(),
                  frames=[[Path(t.filename).name,t.name,t.lineno] for t in traceback.extract_tb(ex.__traceback__)])
        write_once(dd,'fault-'+op,info)
        print('HOLD',info)
        raise SystemExit(1)
    finally:os.close(dd);os.close(fd)
