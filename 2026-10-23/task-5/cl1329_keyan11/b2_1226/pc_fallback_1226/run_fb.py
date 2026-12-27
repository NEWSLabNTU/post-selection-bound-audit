"""Future private-domain adapter. No envelope, no reads. No station or submission client."""
import os, sys, stat, hashlib, json, io
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import numpy as np
import columns as co
from fallback import SEEDS,PUBLIC,cell,need,digest,registered,Stop

INPUT=Path('/home/thsxw/cl1329_b2_01/fallback01_review')
OUTPUT=Path('/home/thsxw/cl1329_b2_01/fallback01_out')
MATRIX='c4c3ce043e6c2ebabf10fd417507b13d28128461973b08c9fc3f13d3f0cf4f9a'
MODELS=PUBLIC+('DenseTNT',)


def enc(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')+b'\n'


def sha(b): return hashlib.sha256(b).hexdigest()


def sealed(path,wanted):
    p=Path(path)
    need(p.is_absolute() and p.resolve(strict=True)==p,'base')
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        st=os.fstat(f.fileno())
        need(stat.S_ISREG(st.st_mode),'regular')
        data=f.read()
        after=os.fstat(f.fileno())
        need(len(data)==st.st_size and (st.st_mtime_ns,st.st_size)==(after.st_mtime_ns,after.st_size)
             and os.path.samestat(st,p.lstat()) and sha(data)==wanted,'input-pin')
    return data


def write_once(p,obj):
    b=enc(obj)
    with p.open('xb') as f:
        f.write(b)
        f.flush()
        os.fsync(f.fileno())
    need(p.read_bytes()==b,'readback')


def deliver(root,compute):
    """Private root pre-reserved by mkdir, no retry. A completed pair needs a separate acceptance."""
    private=root/'restricted'
    private.mkdir(mode=0o700)
    if os.name=='posix':
        for p in (root,private):
            s=p.lstat()
            need(stat.S_IMODE(s.st_mode)==0o700 and s.st_uid==os.getuid(),'custody')
    ordinary=[]
    for m in MODELS:
        try:
            table=compute(m)
        except BaseException as exc:
            # Keep a local category only. No values, snippets, paths or traceback.
            keys=('count-total','count-fold','fold-list','ab-fold','ab-total',
                  'G-key','G-exact','G-empty','G-shown','prefer-bit','absence',
                  'input-pin','pass','roster','fold','own','outside','partial')
            tag=exc.args[0] if isinstance(exc,Stop) and len(exc.args)==1 and exc.args[0] in keys else 'halt'
            write_once(private/'hold.json',dict(category=tag))
            raise
        need(table['model']==m,'route')
        if m=='DenseTNT':
            write_once(private/'fallback.json',table)
        else:
            ordinary.append(table)
    need(tuple(t['model'] for t in ordinary)==PUBLIC,'public-list')
    write_once(root/'three.json',ordinary)
    write_once(root/'complete.json',dict(complete=True))


def application(wanted):
    # Execute only through an independently reviewed launcher with the digest it has authenticated.
    need(sys.platform=='linux' and os.geteuid()!=0 and not os.getenv('CUDA_VISIBLE_DEVICES'),'site')
    os.umask(0o077)
    doc=co.parse(sealed(INPUT/'review.json',wanted))
    need(doc['scope']=='WOMD-F0-fallback-01' and doc['draws']==MATRIX,'scope')
    need(set(doc['models'])==set(MODELS) and doc['canonical_proof']=='NDP06/S4.fold_of','scope')
    for name in ('fallback.py','columns.py','run_fb.py'):
        sealed(HERE/name,doc['software'][name])
    refs=co.parse(sealed(INPUT/'g_ref.json',doc['g_ref']))
    need(set(refs)==set(PUBLIC),'reference')
    M=registered(5858)
    need(digest(M)==MATRIX,'draws')
    need(OUTPUT.parent.resolve(strict=True)==OUTPUT.parent,'target')
    OUTPUT.mkdir(mode=0o700)
    ids=[]; folds=[]
    def compute(m):
        cfg=doc['models'][m]
        passed=cfg['passers']
        need(set(cfg['seeds'])==set(map(str,SEEDS)),'roster')
        rows=[]
        for s in SEEDS:
            item=cfg['seeds'][str(s)]
            names=co.paths(m,s)
            need(set(item['inputs'])==set(names),'file-list')
            buf=[sealed(p,item['inputs'][p]) for p in names]
            if m=='NDPNet' and s==SEEDS[0]:
                # Same bytes, authenticated order and independent original fold binding.
                for line in io.BytesIO(buf[1]):
                    if line.strip():
                        f=co.parse(line)
                        ids.append(f['id']); folds.append(int(f['fold']))
                need(len(ids)==len(set(ids))==5858 and set(folds)==set(range(5)) and
                     sha(enc(list(zip(ids,folds))))==doc['order_folds_sha'],'canonical')
            row=co.extract(m,s,buf,item['policy'],ids,folds,s in passed,MATRIX)
            buf=None
            if row is not None: rows.append(row)
        return cell(m,rows,passed,ids,folds,M,refs.get(m))
    deliver(OUTPUT,compute)


def quiet(fn):
    # No representation of exceptions, data or direction on either stream.
    try:
        with np.errstate(all='raise',under='ignore'):
            fn()
        return 0
    except BaseException:
        return 2


def main():
    # No interactive mode, no default envelope. Silence native descriptors as well.
    with open(os.devnull,'wb') as sink:
        for fd in (1,2): os.dup2(sink.fileno(),fd)
    return quiet(lambda: application(sys.argv[1]) if len(sys.argv)==2 else need(False,'args'))


if __name__=='__main__':
    sys.exit(main())
