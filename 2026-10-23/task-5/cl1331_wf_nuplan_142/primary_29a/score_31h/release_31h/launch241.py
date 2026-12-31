"""WF nuPlan 7b formal join with the reviewed single-lifetime reader."""
from hashlib import sha256
from pathlib import Path
from types import ModuleType, SimpleNamespace
from zipfile import ZipFile
import json
import os
import pickle
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
SYSTEMS = (20261006, 20261007, 20261008)
WRITER = 'a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e'
UPDATED = {
    'wf.lib.wire': '506d88a672db71d191d48c0d3597c4294b7064b4fee85eb958f0fe3ad272a22c',
    'wf.lib.sections': 'a667971f30ae4d3358640b7393b736802bc1c737402c3e2841ac11ec0ed50c44',
    'wf.lib.six': '55c90a77fc40c3920b670b7c9a49da847bd6126cd75862193c4e50bad3695eb2',
    'wf.lib.cal2': '256f509c1967742ffed7526c421146b25d7321b9e65ade997c888b3e839749c1',
    'wf.r2.day_bands': 'd91eb7176272f7fbed52396d4769c62340b104ec1f41b26928c97c8359349efa',
    'wf.r2.postlabel_analysis': '4a79d9cb9ebe474508bd9b13113bbf4d137db841f17c59b6f6395e1cce6309c2',
    'wf.r2.points': '9e486f4e05d504fc7d94657ee3b2c77b495858b415c4cf0a8afd163f47b07e2a',
    'wf.r2.strata': 'dc4f2a5856365b10cac0a0cced846f6d879905c2d81b8dfbc36edbb3bf9035a2',
    'wf.lib.post': 'a4164f3e97039bd2389719b97087bea6bba756a96aff202ca6e8b0c0c31a686d',
    'wf.secondary22.secondary_r2': 'daceae7f5732ab4181aa1846261e53fa96ef02ce16c60e59500cb423cde33424',
    'wf.r2.inpass': 'de4ac471220c13b910f17b1290ea96c2709f9be1188131a184289676a16fd5ae',
    'wf.r2.fullpass': '51b5e438be088d9c66462910bc5e67668baab7df618beb529370eceb96524930',
}
SUPPORT = {
    'projection22': 'a37b5fc9696b3f49d89d165807c6b0c00818f91b99694352ca7076f7d78f54cb',
    'to_stage22': 'f9572557b1c868dcc2a3b556db862d5e84cc8f42f0738f543dc907707c0ba26f',
    'source13': 'c437660405b6e48e7c9d39ed9ec143f095dde54250e4521ba83dadaa0035b0ad',
    'predictions22': 'cc9e3df254954e8965db1dffaa185e50ed16758c6ae0dd29e16066ea84be4e00',
    'retain_r2': 'e8a5d8579900649a059c847a32b35d6cb93682d0ed9b454dcedc249ff0046d50',
    'means': '03a66fadbb18ebf9e183220c25fce364f57d0b51f786395308fe2aa58953d307',
}
LEDGER = {
    "code/wfledger/__init__.py": "1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782",
    "code/wfledger/adapter.py": "21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a",
    "code/wfledger/history.py": "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f",
    "code/wfledger/ledger.py": "8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a",
    "code/wfledger/preflight.py": "bf9ff5ca60316a7da9fd128f114f93cc04af7e3c44f76e0223078ab32c49a3a2",
    "code/wfledger/storage.py": "3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"
}
PROGRAMS = {}


class DigestMismatch(ValueError):
    pass


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(raw):
    return sha256(raw).hexdigest()


def file_sha(path):
    h = sha256()
    with path.open('rb') as f:
        for part in iter(lambda: f.read(1 << 20), b''):
            h.update(part)
    return h.hexdigest()


def checked(path, pin):
    raw = path.read_bytes()
    if digest(raw) != pin:
        raise DigestMismatch
    return raw


def software():
    # The original loader authenticates the 29I tree. Publish the eight-arm
    # revisions by their own identities before the importing modules run.
    raw = checked(BASE/'writer29i.py', WRITER)
    w = ModuleType('writer29i')
    w.__file__ = str(BASE/'writer29i.py')
    sys.modules[w.__name__] = w
    exec(compile(raw, w.__file__, 'exec'), vars(w))
    manifest = checked(BASE/'DEPLOY29I.json', w.MANIFEST)
    PROGRAMS.update({'writer29i.py': WRITER, 'DEPLOY29I.json': w.MANIFEST,
                     'launch241.py': file_sha(Path(__file__))})
    plan = json.loads(manifest)
    members = {r['member']: (BASE/r['member']).read_bytes()
               for r in [plan['versions'], *plan['modules']]}
    plan, fixed = w.verify(manifest, members)
    for name in plan['packages']:
        w._publish(name, True)
    roles, lib = {}, SimpleNamespace()
    for row in plan['modules']:
        name, slot = row['module'], row['slot']
        if name in UPDATED:
            path = HERE/('six_r2.py' if name=='wf.lib.six' else name.rsplit('.', 1)[-1]+'.py')
            src = checked(path, UPDATED[name])
        else:
            path = BASE/row['member']
            src = fixed[row['member']]
        # The old reservation, RPC and writer modules hold no scoring code.
        if name in ('file29','connect29','service_link','budget29d_py39',
                    'writer29d_py39','resource29g','host29h'):
            continue
        mod = w._publish(name)
        mod.__file__ = str(path)
        exec(compile(src, mod.__file__, 'exec'), vars(mod))
        PROGRAMS[name] = digest(src)
        roles[row['role']] = mod
        if slot.startswith('lib.'):
            setattr(lib, slot[4:], mod)
    for name, pin in SUPPORT.items():
        path = HERE/(name+'.py')
        mod = w._publish(name)
        mod.__file__ = str(path)
        exec(compile(checked(path, pin), str(path), 'exec'), vars(mod))
        PROGRAMS[name] = pin
        roles[name] = mod
    for name, pin in LEDGER.items():
        checked(ROOT/name, pin)
        PROGRAMS[name] = pin
    sys.path.insert(0, str(ROOT/'code'))
    from wfledger.ledger import Ledger
    return lib, roles, Ledger


def read_package(z, ledger):
    """Inverse of parent_apply241_r3.write_package, with no object unpickling."""
    def decode(x):
        if not isinstance(x, list):
            return x
        kind, val = x
        if kind in ('array','scalar'):
            with z.open(val) as f:
                a = np.lib.format.read_array(f, allow_pickle=False)
            return a if kind == 'array' else a[()]
        if kind == 'dict':
            return {decode(k):decode(v) for k,v in val}
        if kind == 'list':
            return [decode(v) for v in val]
        if kind == 'tuple':
            return tuple(decode(v) for v in val)
        if kind == 'float':
            return float.fromhex(val)
        if kind == 'bytes':
            return bytes.fromhex(val)
        raise ValueError('unknown action encoding')

    result = decode(json.loads(z.read('package.json')))
    # Retain the checked INDEX rows themselves. Avoid a second 5M-action tree.
    with z.open('windows.jsonl') as lines:
        for row in ledger.windows:
            require(json.loads(lines.readline()) == row, 'ZIP and ledger order')
        require(not lines.readline(), 'long ZIP')
    result['windows'] = ledger.windows
    return result


def open_group(Ledger):
    done = json.loads((ROOT/'apply.done.json').read_bytes())
    require(done['phase']=='apply' and done['status']=='PASS', 'apply completion')
    seal_pin = done['private']['staged']
    seal = json.loads(checked(STAGE/'sealed.json', seal_pin))
    require(seal['status']=='STAGED_PRIVATE' and seal['issue']==APPLY
            and seal['grant']==done['private']['grant'] and seal['permit']==done['permit']
            and tuple(r[0] for r in seal['pins'])==SYSTEMS, 'application group')
    day = checked(STAGE/'day.json', seal['day'])
    packs, books = {}, {}
    for seed, index_sha, package_sha in seal['pins']:
        print('STAGE ledger',seed,flush=True)
        path = STAGE/('s%d.zip'%seed)
        book = books[seed] = Ledger(ROOT/('s%d'%seed), index_sha)
        require(book.header['packing']=='formal', 'formal ledger required')
        with path.open('rb') as f:
            h = sha256()
            for block in iter(lambda:f.read(1 << 20), b''):
                h.update(block)
            if h.hexdigest()!=package_sha:
                raise DigestMismatch
            f.seek(0)
            with ZipFile(f) as z:
                p = packs[seed] = read_package(z, book)
        require(p['system']==seed and p['ledger_sha']==index_sha, 'package identity')
    return seal_pin, packs, day, books


def coverage():
    bind = json.loads(checked(ROOT/'compare.done.json',COMPARE))['private']['comparison']
    require(bind['path']==str(ROOT/'comparison.json'), 'comparison location')
    comp = json.loads(checked(ROOT/'comparison.json',bind['sha256']))
    right = comp['right']
    require(right['path']==str(ROOT/'actual.json'), 'coverage location')
    left = comp['left']
    require(left['path']==str(ROOT/'expected.json'), 'reference location')
    expected = json.loads(checked(ROOT/'expected.json',left['sha256']))
    # port241.audit saved reference241.reference's first return in locked order.
    # Its (key, sid, start) is a lossless projection of the four reference fields.
    # projection22.project checks their original authenticated identity.
    rows = []
    for v in expected:
        rec,t,who = json.loads(v['key'])
        require(who=='ego','reference target')
        rows.append(dict(recording_id=rec,actual_anchor_timestamp_us=t,
                         start_token=v['sid'],start_timestamp_us=v['start']))
    return comp, json.loads(checked(ROOT/'actual.json',right['sha256'])), rows, bind['sha256']


READER = {
    "ho7b_join_reader.py": "e0839712c4903cbac6d68dc09974bba038a839ebfdcc3b022b518279926f99b5",
    "cl131/__init__.py": "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126",
    "cl131/common.py": "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa",
    "cl131/cache_build.py": "b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3",
    "cl131/native_rows.py": "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa",
    "cl131/semantics.py": "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"
}
N_WINDOWS = 4817


def reader_code():
    for name,pin in READER.items():
        checked(HERE/name,pin)
    PROGRAMS.update(READER)
    sys.path.insert(0,str(HERE))
    import ho7b_join_reader as reader
    from cl131.common import window_id
    return reader,window_id


def encode(value):
    return json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()


def write_private(path,raw):
    with path.open('xb') as f:
        f.write(raw)
        f.flush()
        os.fchmod(f.fileno(),0o400)
        os.fsync(f.fileno())


def label_keys(ordered,window_id):
    keys=[]
    for key in ordered:
        recording,anchor,who=json.loads(key)
        require(type(recording) is str and type(anchor) is int and who=='ego','composite key')
        keys.append(window_id(recording,anchor,who))
    require(len(set(keys))==len(keys),'label key collision')
    return tuple(keys)


def normalized(traj,bits,n):
    require(traj.ndim==3 and traj.shape[:2]==(n,30) and traj.shape[2]>=2
            and traj.dtype.kind in 'iuf','target axes')
    require(bits.shape==(n,30) and bits.dtype.kind in 'biuf' and
            ((bits==0)|(bits==1)).all(),'nonbinary target mask')
    xy=np.asarray(traj[:,:,:2],dtype=np.float64)
    valid=np.asarray(bits,dtype=np.bool_)
    xy.setflags(write=False)
    valid.setflags(write=False)
    return xy,valid


def one_target(batch,i):
    y,bits=batch[0][i],batch[1][i]
    reason=None
    if not bits.all():
        reason='mask'
    elif not np.isfinite(y).all():
        reason='nonfinite'
    return y if reason is None else None,bits,reason


def identity(path):
    import stat
    info=path.lstat()
    require(stat.S_ISREG(info.st_mode) and stat.S_IMODE(info.st_mode)==0o400
            and info.st_uid==os.geteuid() and info.st_nlink==1,'private seal')
    return [info.st_dev,info.st_ino,info.st_size,info.st_mtime_ns,info.st_ctime_ns,file_sha(path)]


def targets(out,reader,binding,src,keys,origin,resume):
    # Bind both the ordered crosswalk and the entire scored software set. The
    # resume branch never constructs a reader or touches a source/cache path.
    n=len(keys)
    audit=out/'access.md'
    copy=out/'labels.npz'
    seal=out/'labels.seal'
    context=digest(encode([origin,keys,PROGRAMS,src,binding.approval_sha256,
                           binding.a1_manifest_sha256,binding.heldout_h5_sha256]))
    log=reader.AccessLog(audit)
    if resume:
        identity(seal)
        saved=json.loads(seal.read_bytes())
        require(saved==dict(batch=context,count=n,copy=identity(copy),access=identity(audit)),
                'receipt or label copy mismatch')
        require(log._entries()==([1],[1]),'missing access record')
        with np.load(copy,allow_pickle=False) as z:
            require(z.files==['trajectory','mask'],'label copy members')
            return normalized(z['trajectory'],z['mask'],n)

    require(not any(os.path.lexists(p) for p in (copy,seal,audit)),'prior access')
    count=0
    status=1
    try:
        r=reader.LabelReader.heldout(**src,keys=keys,binding=binding,
                                     approval_sha256=binding.approval_sha256,access_log=log)
        try:
            require(tuple(r._groups)==keys and len(set(r._groups.values()))==n,'label group order')
            with r:
                traj,bits=r.read(keys)
                require(r.windows_read==n,'short read')
                batch=normalized(traj,bits,n)
        finally:
            count=r.windows_read
        status=0
    finally:
        if log.entry is not None:
            log.finish(count,status)
    os.chmod(audit,0o400)
    with copy.open('xb') as f:
        np.savez(f,trajectory=traj,mask=bits)
        f.flush()
        os.fchmod(f.fileno(),0o400)
        os.fsync(f.fileno())
    write_private(seal,encode(dict(batch=context,count=n,copy=identity(copy),access=identity(audit))))
    d=os.open(out,os.O_RDONLY|os.O_DIRECTORY)
    try:
        os.fsync(d)
    finally:
        os.close(d)
    return batch


def reader_check(out,reader,window_id):
    """Same reader, cache format, close, seal and scoring handoff. No ledger or scoring."""
    import h5py
    n=7
    ordered=[json.dumps(['standin',1000000+i,'ego'],separators=(',',':')) for i in range(n)]
    keys=label_keys(ordered,window_id)
    h5=out/'fixture.h5'
    missing={0,3,5}
    write_private(out/'HEADER.json',b'{}')
    rows=[]
    with h5py.File(h5,'x') as f:
        for i,key in enumerate(keys):
            group='test_%d'%(n-i)
            g=f.create_group(group)
            t=np.zeros((80,4),np.float32)
            t[:,0]=i
            m=np.ones(80,np.uint8)
            if i in missing:
                m[{0:0,3:11,5:29}[i]]=0
            g.create_dataset('center_gt_trajs',data=t)
            g.create_dataset('center_gt_trajs_mask',data=m)
            meta=encode(dict(window_id=key,h5_group=group))
            name='meta%d.json'%i
            write_private(out/name,meta)
            rows.append(encode(dict(window_id=key,meta_file=name,meta_sha256=digest(meta))))
    idx=out/'WINDOWS.jsonl'
    write_private(idx,b'\n'.join(rows)+b'\n')
    approval=out/'standin.txt'
    release=out/'standin.release'
    write_private(approval,b'synthetic only')
    pin=file_sha(approval)
    binding=reader.Binding(pin,pin,file_sha(h5),'',pin,pin,standin_root=out)
    write_private(release,('synthetic only\nseal_manifest_sha256: %s\nheldout_h5_sha256: %s\n'
                           %(pin,binding.heldout_h5_sha256)).encode())
    src=dict(h5_path=str(h5),cache_dir=str(out),cache_windows_sha256=file_sha(idx),
             approval_path=str(approval),release_path=str(release),release_sha256=file_sha(release),
             pc_time=reader.AccessLog.now_241())
    batch=targets(out,reader,binding,src,keys,'standin',False)
    for i in range(n):
        y,bits,why=one_target(batch,i)
        require((batch[0][i,:,0]==i).all() and (why=='mask')==(i in missing)
                and (y is None)==(i in missing) and int(bits.sum())==30-int(i in missing),
                'missing or displaced target')
    print('STAGE reader_closed 7/7 key_order PASS valid_bits PASS',flush=True)
    print('STAGE missing 3/7 first_missing PASS retained 7/7',flush=True)


def put(path, obj):
    with path.open('xb') as f:
        pickle.dump(obj, f, protocol=5)
        f.flush()
        os.fsync(f.fileno())
    return file_sha(path)


def projections(out,roles,books,meta,reference_rows,actual,comparison_sha,training,training_sha):
    p = roles['projection22']
    a13 = roles['source13']
    roster = json.loads(checked(ROOT/'roster.json',meta['roster']))
    raw = checked(INPUTS/'exposure_ho7b.json',p.SOURCE)
    attrs = checked(INPUTS/'window_attributes.csv',p.ATTR)
    system_keys = []
    for s in SYSTEMS:
        keys = [w['key'] for w in books[s].windows]
        system_keys.append([p.wire([k['recording_id'],k['anchor_us'],k['center_id']]).decode()
                            for k in keys])
    blob,info = roles['to_stage22'].stage(p,roles['exposure'],exposure_bytes=raw,
        attribute_bytes=attrs,roster=roster,reference_rows=reference_rows,observed=actual,
        meta=meta,system_keys=system_keys,comparison_sha=comparison_sha)
    nodes = a13.bind(roster,raw,training,roster_sha256=meta['roster'],
                     training_projection_sha256=training_sha)
    status = a13.graph_status(nodes,roles['join_stats'].connected_blocks)
    # The two projections stay private on 241. Use the very same buffers in Host.
    for name,data in (('exposure.json',blob),('dates.json',a13.encode(nodes)),
                      ('projections.json',a13.encode(dict(exposure=info['stage_sha'],
                       dates=status['projection_sha256'],training=training_sha,
                       comparison=comparison_sha,roster=meta['roster'])))):
        if (out/name).exists():
            checked(out/name,digest(data))
        else:
            write_private(out/name,data)
    return blob,info['stage_sha'],nodes


def finish(lib, roles, host, cap, out, seal_pin, day):
    packs = host.main.packages
    first = packs[SYSTEMS[0]]
    roster = tuple(lib.wire.header(r,w) for r,w in
                   zip(first['metadata']['rows'],first['windows']))
    primary = None
    def commit(result):
        nonlocal primary
        primary = put(out/'primary.pickle',result)
        put(out/'cg.pickle',dict(package=seal_pin,primary=primary,
            columns=('top1_ade_mm','pw_ade_mm','min6_ade_mm','top1_fde_mm'),
            diagnostic='CG_S',values=host.main.cg,
            gates={s:{name:{field:packs[s]['private'][name][field]
                             for field in ('acted','score')}
                      for name in roles['inpass'].CG} for s in SYSTEMS}))
        print('STAGE primary_committed',flush=True)
        print('STAGE',result['S3']['status'],flush=True)
        for arm in ('S-CG(F0)','S-CG_S'):
            entries = result['bands']['tables'][arm]
            print('STAGE',arm,'summarized' if all(e['point'] is not None
                for e in entries.values()) else 'unavailable',flush=True)
        return primary

    writer = lib.wire.Batch(lib,roster,lambda r: r is primary and primary is not None)
    # The signed transfer branch reports unavailable scale for its bins when
    # the original development scale has not been released. Never estimate it here.
    prior, extra = writer.run(cap,host,prior=lib.joint,post=lib.post,daily3=lib.daily3,
        means=roles['means'],day_bytes=day,day_sha=digest(day),key_sha=lib.flow.keys(packs),
        open_means=lambda s,m:(out/('mean-%d-%s.bin'%(s,m))).open('x+b'),
        link=lib.link,sections=lib.sections,six=lib.six,ret=roles['retain_r2'],
        core=lib.core,join=lib.join,sec=lib.bands.v2,scale=None,
        open_new=lambda name:(out/(name+'.bin')).open('x+b'),
        package_sha=seal_pin,primary_sha=lambda receipt:receipt,
        adapter=lib.bands.v2,choice=lib.choice,commit=commit,
        predictions=roles['predictions22'],after_host=lib.after)
    retention = prior[1].get('retention',{})
    print('STAGE arm_mm',retention.get('arm_mm',{}).get('status','unavailable'),flush=True)
    put(out/'prior.pickle',(prior[0][0][1],prior[0][1],prior[1]))
    for kind in ('forced','bilateral'):
        put(out/(kind+'.pickle'),{'label':extra['label'],kind:extra[kind]})
    for name,value in (*prior[1].items(),*extra.items()):
        if isinstance(value,dict) and value.get('status')=='unavailable':
            print('STAGE',name,'unavailable',flush=True)


def run(out,reader,window_id,resume):
    results=out/'results'
    results.mkdir(mode=0o700,exist_ok=resume)
    require(not results.is_symlink() and not any(results.iterdir()),'partial or complete result')
    # Pair the fixed CL999C H5 with the CL999D Windows index (C40–43).
    # projection22 checks the crosswalk. WF actual.group never enters CL131.
    src=dict(h5_path=os.environ['WF_CL999C_H5_PATH'],cache_dir=str(INPUTS.parent/'cache'),
             cache_windows_sha256=os.environ['WF_CL999D_WINDOWS_SHA256'],
             approval_path=os.environ['WF_APPROVAL_PATH'],
             release_path=os.environ['WF_RELEASE_PATH'],release_sha256=os.environ['WF_RELEASE_SHA256'])
    if resume:
        # Keep the PC time of the original opening, never the restart time.
        audit=out/'access.md'
        identity(audit)
        lines=audit.read_text(encoding='utf-8').splitlines()
        require(len(lines)==3 and lines[0]==reader.AccessLog.HEAD,'access log')
        start=reader.AccessLog.FIRST.fullmatch(lines[1])
        end=reader.AccessLog.SECOND.fullmatch(lines[2])
        require(start and end and end.groups()[:3]==('1',str(N_WINDOWS),'0'),'incomplete read')
        src['pc_time']=start.group(2)
    else:
        src['pc_time']=os.environ['WF_PC_TIME']
    approved=os.environ['WF_APPROVAL_SHA256']
    training=TRAINING
    lib, roles, Ledger = software()
    inventory=encode(PROGRAMS)
    if resume:
        checked(out/'programs.json',digest(inventory))
    else:
        write_private(out/'programs.json',inventory)
    print('STAGE inputs',flush=True)
    training_bytes = checked(Path(training[0]),training[1])
    comparison, actual, rows, comparison_sha = coverage()
    seal_pin, packs, day, books = open_group(Ledger)
    print('STAGE exposure_dates',flush=True)
    ex,ex_sha,roster = projections(out,roles,books,packs[SYSTEMS[0]]['metadata'],rows,
                                   actual,comparison_sha,training_bytes,training[1])
    del training_bytes
    cap = lib.post.Capture(roles['p7'])
    host = roles['host'].Host(day,digest(day),packs,comparison=comparison,actual=actual,
        roster=roster,exposure_bytes=ex,exposure_sha=ex_sha,exposure=roles['exposure'],
        p7_module=cap,same_pass=roles['s3'],isolation=roles['iso'],
        core=roles['cl485_core'],report=roles['report474'])
    n = host.main.n
    require(n==N_WINDOWS and all(tuple(r['key'] for r in packs[s]['metadata']['rows'])
            ==host.main.keys for s in SYSTEMS),'coverage order')
    keys=label_keys(host.main.keys,window_id)
    origin=[APPLY,seal_pin,comparison_sha,ex_sha,training[1],digest(day)]
    # The input H5 is shared. Approval and staged actions belong to this WF run.
    common=reader.REAL
    binding=reader.Binding(approved,seal_pin,common.heldout_h5_sha256,
                           common.dev_h5_path,common.dev_h5_sha256,common.dev_cache_windows_sha256)
    batch=targets(out,reader,binding,src,keys,origin,resume)
    print('STAGE', 'sealed_resume' if resume else 'reader_closed', '%d/%d'%(n,n),flush=True)
    print('STAGE predictions 0/%d'%n,flush=True)
    for i,key in enumerate(host.main.keys):
        pred = {s:books[s].read_predictions(books[s].windows[i]) for s in SYSTEMS}
        y,mask,reason=one_target(batch,i)
        cap.push(host,key,pred,y,reason is None,mask30=mask,reason=reason)
        if (i+1)%250==0 or i+1==n:
            print('STAGE predictions %d/%d'%(i+1,n),flush=True)
    print('STAGE finish',flush=True)
    finish(lib,roles,host,cap,results,seal_pin,day)
    print('STAGE score_complete %d/%d'%(host.main.next,n),flush=True)


def main():
    import argparse
    p = argparse.ArgumentParser()
    import fcntl
    import stat
    global ROOT,BASE,STAGE,INPUTS,TRAINING,COMPARE,APPLY
    mode=p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--reader-check',action='store_true')
    mode.add_argument('--real',action='store_true')
    mode.add_argument('--resume',action='store_true')
    args=p.parse_args()
    os.umask(0o077)
    reader,window_id=reader_code()
    PROGRAMS['launch241.py']=file_sha(Path(__file__))
    if args.reader_check:
        out=HERE/'standin'
        out.mkdir(mode=0o700)
        reader_check(out,reader,window_id)
        return
    ROOT=Path(os.environ['WF_ROOT']).resolve(strict=True)
    BASE=Path(os.environ['WF_BASE']).resolve(strict=True)
    INPUTS=Path(os.environ['WF_INPUTS']).resolve(strict=True)
    STAGE=ROOT/'apply.private'
    TRAINING=(ROOT/'a13_training_projection.json',os.environ['WF_TRAINING_SHA256'])
    COMPARE=os.environ['WF_COMPARE_SHA256']
    APPLY=os.environ['WF_APPLY']
    out=ROOT/'join.private'
    if args.real:
        out.mkdir(mode=0o700)
    fd=os.open(out,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        info=os.fstat(fd)
        require(info.st_uid==os.geteuid() and stat.S_IMODE(info.st_mode)==0o700,'private directory')
        run(out,reader,window_id,args.resume)
    finally:
        os.close(fd)


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        frame = exc.__traceback__
        while frame.tb_next:
            frame = frame.tb_next
        print('STOP',type(exc).__name__,Path(frame.tb_frame.f_code.co_filename).name,
              frame.tb_lineno,flush=True)
        sys.exit(1)
