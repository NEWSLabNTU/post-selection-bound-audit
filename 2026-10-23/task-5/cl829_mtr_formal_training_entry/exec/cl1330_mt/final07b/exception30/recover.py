"""No CLI. Sole authenticated 139 parent supplies reviewed modules and pins."""
import os,stat,socket,json,hashlib,pwd
from pathlib import Path
from .gate_pc import RUN,START,FORMAL,PACKAGE,RELEASE,need,sha,canonical as enc,digest
HOME=Path('/home/thsxw')
TOP=HOME/RUN
PREV=HOME/(RUN+'.CL1330')
OUT=HOME/(RUN+'.CL1330_07B')
INPUT=Path('/var/tmp/thsxw_mtr_womd07_139_20261210/full_inputs')
REQUEST='da8b85f01958faee072c379449c568f66dc5c9e2783393e134e87935e2bdb0b7'
DATA='a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390'
SEL='630de8a26781af773940f4c108bb6bab512b44056e968cdc1b889b0d5084b34e'
def identity():
    need(socket.gethostname()=='newslab-server139' and os.getuid()==os.geteuid()==pwd.getpwnam('thsxw').pw_uid)
    need(HOME.resolve(strict=True)==HOME and TOP.resolve(strict=True)==TOP)
def stamp(a):
    return a.st_dev,a.st_ino,a.st_size,a.st_mtime_ns,a.st_ctime_ns
def save(name,raw):
    with (OUT/name).open('xb') as f:
        f.write(raw);f.flush();os.fsync(f.fileno())
    fd=os.open(OUT,os.O_DIRECTORY|os.O_RDONLY)
    try:os.fsync(fd)
    finally:os.close(fd)
    return sha(raw)
PREVIOUS={'START':'bd9b695bc51e120324cf2c15dd631fe5e076ebb7310cd8583a7cf4194c914fbf',
          'HOLD':'c6fa9d5b3e6a81eb934e23d0078de19ca9a4c88e8bb2cccbb26f9e82aeef7157',
          'EXIT':'4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865'}
def validate(authority,approved_sha):
    need(sha(enc(authority))==approved_sha and authority['scope']=='07B_SUPPLEMENT_ONLY')
    need(authority['attempt']=='07B' and authority['previous']==PREVIOUS)
    need(authority['addendum']=='e598714a0e1989d9a1e8c5ee7f40eb5063e218aa7406c820d797a1b62bc98cba')
    need(authority['owner07b']=='55f21567e54dff27e126c3c82848e677be3bf75c6fc360c2a0d0ee0e0e4ff2da')
    need(authority['owner']=='9fd761610c2c28d8e87fc57782c889ccb3f9cf4c5e2a57808cb40ca762b3fe5c' and authority['request']==REQUEST and authority['run']==RUN and authority['review']=='PASS')
    need(all(digest(authority[k]) for k in ('implementation','independent_review')))
    need(authority['independent_review']!='d1281627ba286991ebe00ec132c6058b8341573e3774c5df2e80fac84aa27861')
def prior():
    need(not os.path.lexists(PREV/'SUPPLEMENT') and not os.path.lexists(PREV/'COMMON_STOP'))
    for n,h in PREVIOUS.items():
        p=(HOME/'MT_CL1330_07' if n=='EXIT' else PREV)/n
        need(p.resolve(strict=True)==p and p.is_file() and sha(p.read_bytes())==h)
def recover(*,authority,approved_sha):
    from .project import project
    from . import readback30 as entry
    from .aggregate30 import Census
    census=Census()
    identity()
    validate(authority,approved_sha)
    prior()
    os.umask(0o077)
    OUT.mkdir(mode=0o700)
    phase='reserve'
    ordinal=None
    try:
        save('START',enc(authority))
        states={}; pins={}
        def get(p,pin=None):
            need(p not in states and p.resolve(strict=True)==p)
            with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
                a=os.fstat(f.fileno())
                need(stat.S_ISREG(a.st_mode) and a.st_uid==os.getuid() and a.st_nlink==1)
                raw=f.read()
                need(len(raw)==a.st_size and stamp(a)==stamp(os.fstat(f.fileno()))==stamp(p.lstat()))
            states[p]=stamp(a)
            pins[str(p)]=sha(raw)
            need(pin is None or pins[str(p)]==pin)
            return raw
        def obj(p,pin=None):return json.loads(get(p,pin))
        phase='original'
        need(get(TOP/'EXIT')==b'1\n' and obj(TOP/'HOLD')==dict(category='ValueError',parent=2496744))
        ce=obj(TOP/'certificate_produce.exit')
        need(ce==dict(begin=1797432512156898319,end=1797721878215374232,
          log='9d96778b6cc4907fd6bfdaef27e2281a17bec3e94595cded27174b401a4b0536',pid=4126006,rc=1,stage='certificate_produce'))
        start=obj(TOP/'START.json',START)
        need(start['run']==RUN and start['package']==PACKAGE and sha(enc(start['release']))==RELEASE)
        formal=obj(TOP/'formal.json',FORMAL)
        need([v['rc'] for v in formal['stages']]==[0,0] and formal['counts']==[5858,3150786])
        paths=start['site']['plan']['paths']
        hot=Path(paths['hot'])
        need(hot in (TOP/'hot',Path('/var/tmp')/RUN) and Path(paths['cold'])==TOP/'cold' and Path(paths['audit'])==TOP/'audit')
        F,C,D=hot/'formal',TOP/'cold/certificate',TOP/'audit/diagnostics'
        missing=[TOP/'CLOSED.json',TOP/'certificate.json',TOP/'audit/comparison.json',C/'RUNTIME_END.json',C/'READBACK.json']
        def stable():
            need(not any(os.path.lexists(p) for p in missing+[TOP/'COMMON_STOP',OUT/'COMMON_STOP']))
        stable()
        phase='indices'
        items=obj(INPUT/'INPUT.json',DATA)['windows']
        chosen=obj(INPUT/'SELECTION.json',SEL)['windows']
        ids=[w['window_id'] for w in chosen]
        need(len(set(ids))==len(ids)==5858 and ids==[i['meta']['window_id'] for i in items])
        names=['w/'+sha(i.encode())[:24]+'.npz' for i in ids]
        need(len(set(names))==5858)
        arms=[]
        for folder in (F,C):
            fp=formal['pins'] if folder==F else {}
            run,head=[obj(folder/n,fp.get(n)) for n in ('RUN_IDENTITY.json','HEADER.json')]
            rows=[json.loads(line) for line in get(folder/'LEDGER.jsonl',fp.get('LEDGER.jsonl')).splitlines()]
            need([r['file'] for r in rows]==names and [r['window_id'] for r in rows]==ids)
            need(run['model']==head['model'] and run['model']['seed']==20261007 and run['model']['matmul_precision']=='highest')
            need(run['input_sha256']==head['cache_header_sha256']==DATA and run['selection_sha256']==SEL)
            need(run['launch_code']==head['code'] and run['s4b']['verdict']=='pass')
            need(run['bound_formal_pins']==(None if folder==F else formal['pins']))
            need({p.name for p in (folder/'w').iterdir()}=={n[2:] for n in names})
            arms.append((run,head,rows))
        (a,fh,fr),(b,ch,cr)=arms
        need({k:v for k,v in a.items() if k not in ('started_utc','bound_formal_pins')}==
             {k:v for k,v in b.items() if k not in ('started_utc','bound_formal_pins')})
        need(digest(a['launch_code']['entry.py']))
        rd=obj(F/'READBACK.json',formal['pins']['READBACK.json'])
        need(rd['model']==fh['model'] and rd['packing']=='formal' and rd['labels_read'] is False)
        for v,w in zip(rd['windows'],chosen,strict=True):
            need((v['window_id'],v['actions'],v['batches'])==(w['window_id'],w['n_actions'],w['formal_batches']))
        need({p.name for p in D.iterdir()}=={f'{k:04}.json' for k in range(5858)})
        phase='one_pass'
        def stream():
            nonlocal ordinal
            for k,n in enumerate(names):
                ordinal=k
                stable()
                yield get(F/n,fr[k]['sha256']),get(C/n,cr[k]['sha256']),get(D/f'{k:04}.json')
        z=project(entry,items,chosen,fh,ch,fr,cr,stream(),census)
        phase='seal'
        stable()
        for p,s in states.items():need(p.resolve(strict=True)==p and stamp(p.lstat())==s)
        counts=z['census']['counts']['all']
        need(counts[:7]==[3150786]+[z['summary'][k][3] for k in ('winner','ordered','all64')]+[z['summary'][k] for k in ('winner_changes','order_changes','set_changes')])
        z['private_sha']=save('C_projection',enc(dict(model=ch['model'],packing='certificate',labels_read=False,windows=z.pop('private_C'))))
        z['fingerprints']=save('fingerprints',enc(pins))
        z.update(original_start=START,formal=FORMAL,authority=approved_sha,run=RUN,
                 failed_exit=pins[str(TOP/'certificate_produce.exit')],hold=pins[str(TOP/'HOLD')])
        stable()
        prior()
        z.update(attempt='07B',previous=PREVIOUS)
        return save('SUPPLEMENT',enc(z))
    except BaseException as exc:
        tb=exc.__traceback__
        trace=[]
        while tb is not None:
            name=Path(tb.tb_frame.f_code.co_filename).name
            if name in ('recover.py','project.py','readback30.py','downstream.py','metrics.py','ordered_review.py','aggregate30.py','evidence.py','receipt.py','pair139.py'):
                trace.append([name,tb.tb_lineno])
            tb=tb.tb_next
        category=type(exc).__name__
        if category not in ('ValueError','TypeError','KeyError','IndexError','Reject','OSError','PermissionError','FileNotFoundError','MemoryError'):category='other'
        save('HOLD',enc(dict(phase=phase,ordinal=ordinal,category=category,trace=trace[-6:])))
        raise RuntimeError('supplement held') from None
