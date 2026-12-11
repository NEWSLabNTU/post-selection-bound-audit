"""Constructed package, ledgers and truth source for the complete production call chain."""
import contextlib
import functools
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
from types import SimpleNamespace

import numpy as np

HERE = Path(__file__).resolve().parents[1]
TASK = HERE.parent
WORKSPACE = TASK.parent
sys.path.insert(0, str(HERE))
import cl286_analysis as A
from cl286_roles import Roles
from cl286_runtime import csv_rows, digest, load, save_new, write_json
import cl286_truth as T


def dump(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')


def lines(path, values):
    save_new(path, ''.join(json.dumps(v) + '\n' for v in values))


def archive(path, arrays, side=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    if side is not None:
        arrays = dict(arrays, side_json=np.frombuffer(json.dumps(side).encode(), dtype=np.uint8))
    np.savez_compressed(path, **arrays)


def predictions(errors, modes):
    traj = np.zeros((len(errors), 6, 30, 2), dtype=np.float32)
    traj[:,:,: ,0] = np.asarray(errors)[:,None,None]
    probs = np.eye(6, dtype=np.float32)[modes]
    return dict(traj=traj, probs=probs, top1=np.asarray(modes,dtype=np.int16))


def ledger(path, idx, seed_index, orig, small, positive_count=6):
    rows = []
    dump(path / 'HEADER.json', {'split':'synthetic','store':'xy30'})
    for i, item in enumerate(idx):
        wid = item['window_id']
        positive = i < positive_count
        cand = ['x|y'] if positive else []
        k = 14 if positive else 1
        kinds = [(0,-1,-1)] + [(1,s,-1) for s in range(1,k+1)] + [(2,s,0) for s in range(1,k+1) if positive]
        gains, modes = [], []
        for kind,slot,ci in kinds:
            gain, mode = 0., 0
            if kind == 1:
                gain = .25
            if kind == 2:
                if orig:
                    gain = {seed_index+1:4.,(seed_index+1)%3+1:2.,(seed_index+2)%3+1:1.}.get(slot,-.25)
                else:
                    gain = 2. if slot == 4 else 1.5 if slot == seed_index+1 else .5 if slot <= 3 else -.25
                mode = int(slot == 4 and i < small)
            gains.append(gain)
            modes.append(mode)
        arrays = predictions([8-g for g in gains],modes)
        arrays.update(a_type=np.array([x[0] for x in kinds],dtype=np.int8),o_slot=np.array([x[1] for x in kinds],dtype=np.int16),i_index=np.array([x[2] for x in kinds],dtype=np.int32))
        name = f'w/{i}.npz'
        side = dict(window_id=wid, slot_ids=['ego']+[f'o{s}' for s in range(1,k+1)]+[None]*(14-k), cand_ids=cand)
        archive(path / name, arrays, side)
        rows.append(dict(window_id=wid,file=name,sha256=digest(path/name),n_actions=len(kinds)))
    lines(path / 'LEDGER.jsonl', rows)


def make_inputs(base, fault='', windows=7, replaceable=6):
    common = base / 'common'
    cache, data = base/'cache', base/'data'
    common.mkdir()
    city, list783 = common/'city.csv', common/'783.csv'
    save_new(city,'vehicle_day,city\nD0,boston\nD1,boston\n')
    save_new(list783,'recording_id,actual_anchor_timestamp_us\n')
    save_new(common/'privacy.txt','Synthetic acceptance fixture. The three groups may contain six fixture windows each.\n')
    save_new(common/'u32.csv','item,stratum,metric,stat,value,n_windows\ncommon support (L_w >= 32): H^(n),n=32,Top-1 ADE,day-equal mean,,0\n')
    wids = [f'w{i}' if windows == 7 else f'w{i:04d}' for i in range(windows)]
    idx = []
    dump(cache/'HEADER.json', {'split':'synthetic'})
    for i,wid in enumerate(wids):
        k, candidates = (14,['x|y']) if i<replaceable else (1,[])
        slots = ['ego'] + [f'o{s}' for s in range(1,k+1)] + [None]*(14-k)
        meta = dict(window_id=wid,recording_id=f'R{i%2}',vehicle_day=f'D{i%2}',ego_speed_t0_mps=1.,
                    N_w=k+len(candidates),slot_ids=slots,cand_ids=candidates,feat_ids=slots[1:k+1]+candidates)
        dump(cache/(wid+'.json'),meta)
        distances=np.arange(k+len(candidates),dtype=float)
        if fault=='boundary four' and i>=4 and candidates:
            distances[-1]=np.nan
        archive(cache/(wid+'.npz'),dict(feat_dist_t0_m=distances,feat_cur_valid=np.isfinite(distances)))
        idx.append(dict(window_id=wid,meta_file=wid+'.json',npz_file=wid+'.npz',meta_sha256=digest(cache/(wid+'.json')),npz_sha256=digest(cache/(wid+'.npz'))))
    lines(cache/'WINDOWS.jsonl',idx)
    save_new(common/'MEMORY_ONLY', 'synthetic stat-only placeholder; not an HDF5 file\n')
    dump(common/'timing.jsonl',dict(epoch=1,batch_idx=0,batch_s=1,before_batch_s=0,end_s=__import__('time').monotonic()))
    dump(common/'finished.json',dict(terminal_state='finished',fixture=True))
    # append newline, as emitted by the real timing logger
    with (common/'timing.jsonl').open('a') as stream:
        stream.write('\n')
    p = dict(run=str(base/'run'),data=str(data),cache=str(cache),cl131_root=str(WORKSPACE/'cl131_post_seed2_tools/tools'),
             desc=str(WORKSPACE/'cl152_seed2_oracle_descriptives/cl152_desc.py'),
             desc_wrap=str(WORKSPACE/'cl167_seed3_scoring_and_descriptives/cl167_wrap.py'),
             forward=str(TASK/'stageB/code/cl286_forward.py'),wrap=str(HERE/'vendor/wrap_cl168.py'),cross=str(HERE/'vendor/cl168_cross.py'),
             stat=str(WORKSPACE/'cl162_policy_pipeline_code/code/inputs/stat_inference.py'),city=str(city),list783=str(list783),
             scorer=str(WORKSPACE/'cl100_f3_scorer'),h5=str(common/'MEMORY_ONLY'))
    for k in ('desc','stat','city','scorer'):
        p['cross_'+k] = p[k]
    p['cross_scorer'] = os.environ['CL286_CROSS_SCORER']
    cfg = dict(paths=p,city_sha256=digest(city),free_bytes=0,windows=windows,replaceable=replaceable,split='synthetic',
               h5_sha256=hashlib.sha256(b'in-memory truth').hexdigest(),dependencies={p[k]:digest(p[k]) for k in ('desc','cross','stat','forward')},
               documents={}, input_sha256={})
    cfg['gate_v'] = {'path':str(common/'V.json'),'sha256':''}
    cfg['training_watch'] = dict(path=str(common/'timing.jsonl'),end_record=str(common/'finished.json'))
    cfg['transport'] = dict(poll_seconds=.05, reconnect_seconds=.05, ack_wait_hours=.02, heartbeat_seconds=.1)
    dump(common/'V.json',{'passed':True,'unequal_shards':0})
    cfg['gate_v']['sha256']=digest(common/'V.json')
    cfg['gates']={str(common/'V.json'):cfg['gate_v']['sha256']}
    cfg['cache_header_sha256']=digest(cache/'HEADER.json')
    cfg['ledger_headers']={}
    binding = {'fault':fault,'seeds':{},'files':{},'cross_permitted':{'authority':'policy','rho_D':[6,6],'st':[6,6],'ts':[6,6]}}
    if fault=='cross barred':
        binding['cross_permitted']['rho_D']=[7,7]
    if fault=='cross unknown':
        del binding['cross_permitted']
    bind_file = lambda key,x: binding['files'].update({key:{'path':str(x),'sha256':digest(x)}})
    bind_file('policy',common/'privacy.txt')
    for f in ('HEADER.json','WINDOWS.jsonl'):
        bind_file('cache/'+f,cache/f)
    bind_file('u32',common/'u32.csv')
    raw = Roles(cfg,binding)
    truth_table = {w:(np.zeros((30,2)),np.ones(30,dtype=bool)) for w in wids}
    for j,s in enumerate(A.SEEDS):
        src = base/'orig'/s
        ledger(src/'ledger',idx,j,True,replaceable,replaceable)
        cfg['ledger_headers'][s]=digest(src/'ledger/HEADER.json')
        for f in ('HEADER.json','LEDGER.jsonl'):
            bind_file(s+f,src/'ledger'/f)
        raw.SC.score_ledger(str(src/'ledger'),str(cache),raw.SC.DictTruth('synthetic',truth_table),p['scorer'],str(src/'score'))
        actions,windows = src/'score/actions.csv',src/'score/windows.csv'
        rows=list(csv_rows(windows))
        for row in rows:
            for k in ('H_w_mm', 'max_G_del_mm'):
                row[k]=float(row[k]) if k=='H_w_mm' or int(row['L_w']) else 0.
        h=raw.D.agg(raw.ES,rows,'H_w_mm')['total']
        if fault=='reconcile' and j==0:
            h+=1.
        hd=raw.D.agg(raw.ES,rows,'max_G_del_mm')['total']
        t1=src/'T1_B1.csv'
        save_new(t1,'item,metric,stratum,stat,value\nH (oracle headroom),Top-1 ADE,all,day-equal mean,'+str(h)+'\nH^del (policy-legal deletion oracle),Top-1 ADE,all,day-equal mean,'+str(hd)+'\n')
        unlock=src/'unlock.json'
        dump(unlock,{})
        sums=src/'expected.txt'
        save_new(sums,''.join(f'{digest(f)}  {f}\n' for f in (actions,windows)))
        binding['seeds'][s] = dict(ledger=str(src/'ledger'),actions=str(actions),windows=str(windows),t1=str(t1),
            unlock=str(unlock),support_windows=str(windows),u32=str(common/'u32.csv'),actions_spec=f'list::{sums}::{actions}',windows_spec=f'list::{sums}::{windows}')
        cfg['input_sha256'][s]={k:digest(binding['seeds'][s][k]) for k in ('actions','windows','t1','unlock','u32')}
        for f in (actions,windows,t1,unlock,sums):
            bind_file(s+f.name,f)
        for ai,e in enumerate(A.EPS):
            limit = {'four':4,'three':3}.get(fault,replaceable)
            ledger(data/'N2'/s/str(ai)/'ledger',idx,j,False,limit,replaceable)
        for method in A.METHODS:
            for ai,amp in enumerate(raw.F.AMPS[method]):
                d=data/method/s/str(ai)
                dump(d/'HEADER.json',dict(seed=s,method=method,a=ai,amplitude=amp))
                search=[]
                for i,wid in enumerate(wids[:replaceable]):
                    side=dict(window_id=wid,seed=s,method=method,a=ai,w=i,k=14,L_w=1)
                    f=f'w/{i}.npz'
                    archive(d/f,predictions([5. if method=='N1' else 7.5]*14,[0]*14),side)
                    search.append(dict(window_id=wid,file=f,sha256=digest(d/f)))
                lines(d/'INDEX.jsonl',search)
    for key, (s,t) in zip(('p12','p13','p23'),[(0,1),(0,2),(1,2)]):
        a,b=(binding['seeds'][A.SEEDS[i]] for i in (s,t))
        rows,_=raw.X.process(a['actions'],b['actions'],raw.X.read_windows(a['windows']),raw.X.read_windows(b['windows']))
        f=common/(key+'.csv')
        raw.X.write_csv(str(f),rows,raw.X.WINDOW_COLUMNS)
        binding[key]=str(f)
        bind_file(key,f)
        cfg['input_sha256'][key]=digest(f)
    seal=[]
    size=0
    for f in sorted(data.rglob('*')):
        if f.is_file():
            name=f.relative_to(data)
            method,s,ai=name.parts[:3]
            length=f.stat().st_size
            size+=length
            seal.append(f'{digest(f)}  {length}  {s}  {method}  {ai}  {raw.F.AMPS[method][int(ai)]}  {name.as_posix()}')
    sf=common/'seal.txt'
    save_new(sf,'\n'.join(seal)+'\n')
    bind_file('seal',sf)
    cfg['seal_totals']=[len(seal),size]
    cfg['input_sha256']['seal']=digest(sf)
    binding['seal']=str(sf)
    root=base/'package'
    root.mkdir()
    for name in ('cl286_analysis.py','cl286_runtime.py','cl286_truth.py','cl286_roles.py','cl286_controller.py','cl286_preflight.py'):
        shutil.copyfile(HERE/name,root/name)
    dump(root/'config.json',cfg)
    dump(root/'manifest.json',{f.name:digest(f) for f in root.iterdir()})
    freeze=base/'signed.md'
    import tarfile
    tar=base/'amendment04_deploy.tar'
    with tarfile.open(tar,'w') as bundle:
        for path in sorted(root.iterdir()):
            bundle.add(path,arcname=path.name)
    save_new(freeze,'Synthetic fixture\n\u0060\u0060\u0060json\n'+json.dumps({'manifest_sha256':digest(root/'manifest.json'),'package_sha256':digest(tar)})+'\n\u0060\u0060\u0060\n')
    binding['freeze_sha256']=digest(freeze)
    bf=base/'bindings.json'
    dump(bf,binding)
    return (str(freeze),digest(freeze),str(bf),digest(bf),str(root)),cfg,binding


class MemoryRoles(Roles):
    def __init__(self, cfg, binding):
        if binding['fault']=='shadow import':
            from cl131 import scoring
            original=scoring.__file__
            scoring.__file__=str(Path(original).with_name('unbound_scoring.py'))
            try:
                super().__init__(cfg,binding)
            finally:
                scoring.__file__=original
            raise AssertionError('shadow import passed')
        super().__init__(cfg,binding)
        fail = binding['fault']
        dest = Path(self.cache).parent/'events.txt'
        def event(word):
            with dest.open('a',encoding='utf-8') as stream:
                stream.write(word+'\n')
        class MemoryTruth:
            def __init__(inner, *args):
                if args[0]!='synthetic' or args[1]!=cfg['paths']['h5']:
                    raise AssertionError('fixture attempted live truth')
                inner.gate=self.common.check_split('synthetic','scoring')
                event('open')
                inner.f=SimpleNamespace(close=lambda: event('close'))
            def synthetic_identity(inner):
                event('identity')
                return 'bad' if fail=='h5 identity' else cfg['h5_sha256']
            def get(inner,wid):
                event('get '+wid)
                inner.pair=(np.zeros((30,2)),np.ones(30,dtype=bool))
                self.latest=inner.pair
                return inner.pair
        self.factory=MemoryTruth
        orig=self.C.load_cl152
        def desc(path):
            d=orig(path)
            d.load_city_map=functools.partial(d.load_city_map,want=cfg['city_sha256'])
            d.load_783=functools.partial(d.load_783,want=digest(self.paths['list783']))
            write=d.write_csv
            def watched(*a):
                event('description writer')
                return write(*a)
            d.write_csv=watched
            return d
        self.C.load_cl152=desc
        wm=self.W.main
        self.W.main=lambda args: wm(args,_test_common={'city_csv':cfg['city_sha256']})
        load_original=self.W.load_original
        def cross(path):
            x=load_original(path)
            main=x.main
            def wrapped(*args):
                event('cross writer')
                rc=main(*args)
                if fail=='wrapper rc':
                    return 3
                if fail=='m mismatch':
                    x.M_MM+=1
                return rc
            x.main=wrapped
            return x
        self.W.load_original=cross

    def search(self, seed, access, windows):
        original=A.score_draws
        def counted(es, formal, noise, gt, mask):
            if gt is not self.latest[0] or mask is not self.latest[1]:
                raise AssertionError('eight-share truth/mask reuse')
            with (Path(self.cache).parent/'events.txt').open('a',encoding='utf-8') as stream:
                stream.write('draw '+access.record['last_window']+'\n')
            return original(es,formal,noise,gt,mask)
        A.score_draws=counted
        try:
            return super().search(seed,access,windows)
        finally:
            A.score_draws=original
