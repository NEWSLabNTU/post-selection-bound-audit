"""PC source assembly only; no invocation of the assembled request or old software."""
import base64,io,zipfile,hashlib,json,sys
from pathlib import Path
d=Path(__file__).resolve().parent
job=sys.argv[1]
if job not in ('admin','summary'):raise SystemExit(2)
sha=lambda b:hashlib.sha256(b).hexdigest()
def check(name,expected,observed):
    print(name,'expected',expected,'observed',observed,file=f,flush=True)
    if observed!=expected:raise SystemExit(2)
def take(path,pin):
    b=path.read_bytes()
    check(path.name,pin,sha(b))
    return b
with (d/('records/build_'+job+'.txt')).open('x',encoding='utf8',newline='\n') as f:
    raw=take(Path('cl1328_keyan10/wf/cpu28/inactive28.sh'),'7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2')
    blob=base64.b64decode(raw.split(b"<<'STAGE24'")[1].splitlines()[1],validate=True)
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        man=sha(z.read('MANIFEST.json'))
        tree=json.loads(z.read('wf24/WF21.json'))['code']
        check('members',81,len(tree))
        check('archive and manifest arguments',True,raw.splitlines()[25].endswith((sha(blob)+' '+man).encode()))
        h=sha((json.dumps(tree,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode())
        check('code map vs installer cpu23',True,h.encode() in z.read('wf24/cpu23.py'))
        check('code map vs prior bound',True,h=='a047d1a9b10086e995863a5cffd1b30859b88a29db51b70ced89a8ac8c11e759')
        with zipfile.ZipFile(io.BytesIO(z.read('wf24/WF21_tree.zip'))) as z2:
            check('map members reconstituted',81,sum(sha(z2.read(k))==v for k,v in tree.items()))
    order=take(Path('cl1328_keyan10/work/issue28.py'),'acea6fff36cf0c15aa750300626394fd490a7618618c8cf6aac5118f395988ee')
    check('issuer field declarations',True,all(s in order for s in (
        b"op='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'",b"operator=wire(dict(op=op,authority=h(owner),observation=h(log(9770,'meta.json')),operator_record=h(L/'oaccepted.txt'))",
        b"first_read=owner.read_bytes(),table_use=scope",b"restriction='recipient27 only, no keys, rows or private tables'")))
    pins="ARCHIVE=%r\nMANIFEST=%r\nTREE=%r\nOWNER28='464b85bdaa708985fbd841a416c53c26c117ded71d389a3165c0c9b8288a66c6'"%(sha(blob),man,h)
    header="""nvidia-smi --help >/dev/null || exit 71
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES=''
exec /usr/bin/python3 -I -B -S - <<'WF28_ONLY'
"""
    src=take(d/'common_v2.py','a5c0c757b44ef31cb13b39e2328c746f808c9bb7db500eaa7a5a6d760cbb1ca4').decode()
    src=src.replace('# SOFTWARE_PINS',pins)
    if job=='summary':
        src+='\n'+take(d.parent/'independent'/'allowlist.py','dfb2cfce91e7e2061dd2eec14885c8cb7238805399557422c3b22a30dae85717').decode()
    src+='\n'+take(d/(job+'.py'),sys.argv[2]).decode()
    src+='\n'+take(d/'entry.py','332549dbaf37b5c603739a34c85753534f6e6e69429acf805b734aafab254efb').decode()
    b=(header+src+'WF28_ONLY\n').encode()
    dst=d/(job+'_once.sh')
    with dst.open('xb') as fp:fp.write(b)
    check('byte readback',sha(b),sha(dst.read_bytes()))
    print(dst.name,sha(b))
