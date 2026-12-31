"""WF nuPlan 7b formal join. This release exposes only the synthetic target source."""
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
ROOT = Path('/home/thsxw/wf_nuplan_7b_241_a01')
BASE = Path('/home/thsxw/p09_host_29n_a01/software')
STAGE = ROOT / 'apply.private'
SYSTEMS = (20261006, 20261007, 20261008)
APPLY = 'P09_APPLY_31H01'
WRITER = 'a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e'
UPDATED = {
    'wf.r2.postlabel_analysis': '053568ddddfda0df59f4c1c26c2e281a425fb71a92e06607c3ed8192092b4ae8',
    'wf.r2.inpass': 'de4ac471220c13b910f17b1290ea96c2709f9be1188131a184289676a16fd5ae',
    'wf.r2.fullpass': '51b5e438be088d9c66462910bc5e67668baab7df618beb529370eceb96524930',
}
SUPPORT = {
    'predictions22': 'cc9e3df254954e8965db1dffaa185e50ed16758c6ae0dd29e16066ea84be4e00',
    'retain_r2': 'a9a0e3a2401b76de9c680980f522511d24882e16412e599fdabf98874b62e4a9',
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
COMPARE = '2c339edafb3c05c2ad28ccd50f9ef56736e1b03589aa44de698b29dce0940bd3'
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
    # The original loader authenticates the 29I tree. Publish the three CG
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
            path = HERE/(name.rsplit('.', 1)[-1]+'.py')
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
    return comp, json.loads(checked(ROOT/'actual.json',right['sha256']))


def synthetic(i):
    # Deterministic, finite 30-frame targets independent of every input record.
    t = np.arange(1,31,dtype=np.float64)/10
    x = (2. + (i%37)*0.4)*t + ((i%9)-4)*0.125*t*t
    y = ((i%11)-5)*0.1*t + ((i%7)-3)*0.04*t*t
    return np.column_stack((x,y)), np.ones(30, dtype=np.bool_)


def put(path, obj):
    with path.open('xb') as f:
        pickle.dump(obj, f, protocol=5)
        f.flush()
        os.fsync(f.fileno())
    return file_sha(path)


def vehicle_days(meta, dates, graph):
    records = json.loads(checked(ROOT/'roster.json',meta['roster']))['recordings']
    days = {}
    for rec in records:
        d = rec['vehicle_day']
        fields = {k:rec[k] for k in ('city','vehicle','date')}
        require(days.setdefault(d,fields)==fields,'roster disagreement')
    _, blocks = graph.connected_blocks({k:(r['vehicle'],r['date']) for k,r in days.items()})
    for d,r in days.items():
        r.update(block=blocks[d],date_seen_dev=dates[d]['date_seen_dev'],
                 date_seen_training=dates[d]['date_seen_training'])
    return days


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
            diagnostic='CG_S',values=host.main.cg))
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
    put(out/'prior.pickle',(prior[0][0][1],prior[0][1],prior[1]))
    for kind in ('forced','bilateral'):
        put(out/(kind+'.pickle'),{'label':extra['label'],kind:extra[kind]})
    for name,value in (*prior[1].items(),*extra.items()):
        if isinstance(value,dict) and value.get('status')=='unavailable':
            print('STAGE',name,'unavailable',flush=True)


def run(out, exposure, dates, target):
    lib, roles, Ledger = software()
    with (out/'programs.json').open('x',encoding='ascii') as f:
        json.dump(PROGRAMS,f,sort_keys=True,indent=2)
    print('STAGE inputs',flush=True)
    comparison, actual = coverage()
    ex = checked(Path(exposure[0]),exposure[1])
    flags = json.loads(checked(Path(dates[0]),dates[1]))
    seal_pin, packs, day, books = open_group(Ledger)
    roster = vehicle_days(packs[SYSTEMS[0]]['metadata'],flags,roles['join_stats'])
    cap = lib.post.Capture(roles['p7'])
    host = roles['host'].Host(day,digest(day),packs,comparison=comparison,actual=actual,
        roster=roster,exposure_bytes=ex,exposure_sha=exposure[1],exposure=roles['exposure'],
        p7_module=cap,same_pass=roles['s3'],isolation=roles['iso'],
        core=roles['cl485_core'],report=roles['report474'])
    n = host.main.n
    print('STAGE predictions 0/%d'%n,flush=True)
    for i,key in enumerate(host.main.keys):
        pred = {s:books[s].read_predictions(books[s].windows[i]) for s in SYSTEMS}
        y, mask = target(i)
        cap.push(host,key,pred,y,True,mask30=mask)
        if (i+1)%250==0 or i+1==n:
            print('STAGE predictions %d/%d'%(i+1,n),flush=True)
    print('STAGE finish',flush=True)
    finish(lib,roles,host,cap,out,seal_pin,day)
    print('STAGE synthetic_complete %d/%d'%(host.main.next,n),flush=True)


def main():
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument('--synthetic',type=Path,required=True)
    p.add_argument('--exposure',nargs=2,metavar=('PROJECTION','SHA256'),required=True)
    p.add_argument('--dates',nargs=2,metavar=('DAY_FLAGS','SHA256'),required=True)
    args = p.parse_args()
    os.umask(0o077)
    out = args.synthetic
    out.mkdir(mode=0o700)
    run(out,args.exposure,args.dates,synthetic)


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
