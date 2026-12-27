"""One bounded administrative projection. No label, checkpoint or forward."""
import os,json,stat,pwd,socket
from pathlib import Path
from .recover import HOME,REQUEST
from .gate_pc import canonical as enc,sha,digest,need
from .aggregate30 import Census
import downstream,metrics,numpy as np
F=HOME/'cl1284_mtr06_gpu0/formal'
C=HOME/'cl1286_mtr06_gpu0/certificate'
I=HOME/'mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209'
D=HOME/'cl1286_mtr06_gpu0.CL1330'
def audit(*,authority,approved_sha):
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==pwd.getpwnam('thsxw').pw_uid)
    need(sha(enc(authority))==approved_sha and authority['scope']=='06_CAUSE_ONLY')
    need(authority['request']==REQUEST and authority['owner']=='9fd761610c2c28d8e87fc57782c889ccb3f9cf4c5e2a57808cb40ca762b3fe5c')
    need(authority['review']=='PASS' and all(digest(authority[k]) for k in ('implementation','independent_review')))
    os.umask(0o077)
    need(HOME.resolve(strict=True)==HOME)
    D.mkdir(mode=0o700)
    def save(n,obj):
        raw=enc(obj)
        with (D/n).open('xb') as f:
            f.write(raw);f.flush();os.fsync(f.fileno())
        fd=os.open(D,os.O_RDONLY|os.O_DIRECTORY)
        try:os.fsync(fd)
        finally:os.close(fd)
        return sha(raw)
    pins={};states={}
    def get(p):
        need(p not in states and p.resolve(strict=True)==p)
        with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
            a=os.fstat(f.fileno())
            need(stat.S_ISREG(a.st_mode) and a.st_uid==os.getuid())
            raw=f.read()
            need(len(raw)==a.st_size and os.path.samestat(a,p.lstat()))
        states[p]=a;pins[str(p)]=sha(raw)
        return raw
    phase='reserve'
    try:
        save('START',authority)
        phase='metadata'
        items,chosen=[json.loads(get(I/n))['windows'] for n in ('INPUT.json','SELECTION.json')]
        ids=[w['window_id'] for w in chosen]
        need(len(ids)==len(set(ids))==5858 and ids==[i['meta']['window_id'] for i in items])
        arms=[]
        for r,role,tag,src in [(F,'formal','F','8289da8cbabb0eeb109626ecaba59f35ca877e2a3879ee5791d1a0aa0cb085da'),
                               (C,'certificate','C','7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1')]:
            need(get(r.parent/'EXIT.txt').split()[:2]==[b'EXIT',b'0'])
            log=get(r.parent/'run.log').decode().splitlines()
            need(log[-1].startswith(tag+'_VERIFIED ') and log.count('READBACK_PASS '+role+' 5858 3150786')==1)
            def bound(p):
                raw=get(p)
                need(log.count(sha(raw)+'  '+str(p))==1)
                return raw
            names=['RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json']
            rb,hb,lb,rd=[bound(r/n) for n in names]
            run,h,rd=map(json.loads,(rb,hb,rd))
            rows=[json.loads(l) for l in lb.splitlines()]
            need(h['model']==run['model']==rd['model'] and h['model']['seed']==20261006 and h['model']['matmul_precision']=='highest')
            need(h['code']==run['launch_code'] and h['code']['produce'+('84' if r==F else '86')+'.py']==src)
            need(h['packing']==rd['packing']==role and h['batch_size']==(128 if r==F else 1) and rd['labels_read'] is False)
            need(run['input_sha256']==h['cache_header_sha256']==pins[str(I/'INPUT.json')] and run['selection_sha256']==pins[str(I/'SELECTION.json')])
            need(h['window_order']==ids==[a['window_id'] for a in rows])
            for a,w in zip(rd['windows'],chosen,strict=True):
                need(a['window_id']==w['window_id'] and a['actions']==w['n_actions'])
                need(a['batches']==(w['formal_batches'] if r==F else [1]*w['n_actions']))
            arms.append((h,rows))
        need(json.loads(bound(C.parent/'formal_pins.json'))=={n:pins[str(F/n)] for n in names})
        summary=json.loads(bound(C.parent/'comparison.json'))['all_windows']
        (fh,fr),(ch,cr)=arms
        need(fh['model']==ch['model'])
        starts=[int(l.split()[1]) for l in log if l.startswith('FIRST_NEW ')]
        need(starts==sorted(set(starts)) and all(0<=i<5858 for i in starts))
        cuts=[i for i in starts if i]
        segments=None
        if cuts:segments=['at' if k in cuts else 'before' if k<cuts[0] else 'after' for k in range(5858)]
        audit=Census(segments)
        rows=[]
        phase='stream'
        for k,(item,w,f,c) in enumerate(zip(items,chosen,fr,cr,strict=True)):
            need(not os.path.lexists(D/'COMMON_STOP'))
            n='w/'+sha(ids[k].encode())[:24]+'.npz'
            need(f['file']==c['file']==n)
            x,u=downstream.read_shard(get(F/n),f,item,w,fh)
            y,v=downstream.read_shard(get(C/n),c,item,w,ch)
            for a in (x,y):metrics.schema(a,w['n_actions'])
            need(all(u[t]==v[t] for t in ('tensor_sha256','post_ids','fixed_window_fields_sha256')))
            need(all(np.array_equal(x[t],y[t]) for t in ('a_type','o_slot','i_index','w_center_objects_world','w_map_center','w_track_index_to_predict')))
            g=metrics.compare(x,y)
            diag=json.loads(get(C.parent/'diagnostics'/f'{k:04}.json'))
            need(diag['k']==k and diag['counts']==g and diag['above1']==metrics.outliers(x,y))
            rows.append(g)
            audit.push(k,item,w,x,u,y,v)
        phase='totals'
        z=audit.finish()
        need(metrics.total(rows)==summary and summary['winner_changes']==3)
        need(z['counts']['all'][:7]==[3150786]+[summary[k][3] for k in ('winner','ordered','all64')]+[summary[k] for k in ('winner_changes','order_changes','set_changes')])
        for p,a in states.items():
            b=p.lstat()
            need(os.path.samestat(a,b) and (a.st_size,a.st_mtime_ns,a.st_ctime_ns)==(b.st_size,b.st_mtime_ns,b.st_ctime_ns))
        return save('CAUSE',dict(authority=approved_sha,census=z,breaks=cuts,fingerprints=save('fingerprints',pins),release=False))
    except BaseException:
        save('HOLD',dict(phase=phase))
        raise RuntimeError('cause held') from None
