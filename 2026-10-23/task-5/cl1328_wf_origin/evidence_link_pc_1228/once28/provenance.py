"""New authority provenance check. Exact own receipt *metadata only*. No content from requests or streams."""
from pathlib import Path
import hashlib,re,io,base64,json,zipfile
here=Path(__file__).resolve().parent
t=Path.cwd()
def sha(b):return hashlib.sha256(b).hexdigest()
def check(name,expect,got):
    print(name,'expected',expect,'observed',got,file=out,flush=True)
    if expect!=got:raise SystemExit('HOLD')
def inspect():
    tdir=t/'cl_mainline_coord_resume_20261226/takeover'
    n='WF28_DOC_AND_RECEIPT_PROVENANCE_20261228'
    ob=(tdir/(n+'.md')).read_bytes()
    rc=(tdir/('CLAIMS_'+n+'.txt')).read_bytes()
    check('order','dd5a6704837bb1b2db51adb8bde71aedaa7be5acc2aaf8b24154ae0b29c62a21',sha(ob))
    check('companion','1a9fd77b671208786c311cc1b51fac51823fdef6857d2afc6073d1a8af6a5c62',sha(rc))
    rows=rc.decode('utf8').splitlines()
    check('draft','draft sha256 after fill: '+sha(ob),rows[1])
    check('end','RESULT: PASS',rows[-1])
    claims=re.findall(r'^(C\d+) \| sha \| T5\\(.+?) \| ([0-9a-f]{64})\s*$',ob.decode('utf8'),re.M)
    check('text only',19,sum(rows.count(f'{k} sha {t/p} expected {h} | observed {h} | MATCH')==1 for k,p,h in claims))
    w=t/'cl131_post_seed2_tools/phase_b/ssh_log.py'
    check('wrapper source only','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2',sha(w.read_bytes()))
    # Lines 42,46,52-54 establish this administrative-only schema prior to access.
    want=sorted(('n','host','start','end','request_sha256','rc','stdout_sha256','stderr_sha256'))
    for v in (10415,10417):
        p=w.parent/'ssh_log'/(str(v)+'_10.4.42.241')/'meta.json'
        if not p.is_file() or p.is_symlink() or p.resolve()!=p:
            print(v,'no established regular metadata index; not opened',file=out)
            continue
        meta=json.loads(p.read_bytes())
        check(str(v)+' schema',want,sorted(meta))
        check(str(v)+' own numbered record',True,meta['n']==v and meta['host']=='10.4.42.241')
        print(v,'separate internal, plan, exits, commit, member reference fields',sorted(set(meta)&{'internal','plan','exits','commit','files'}),file=out)
    raw=(t/'cl1328_keyan10/wf/cpu28/inactive28.sh').read_bytes()
    check('source','7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2',sha(raw))
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(raw.split(b"<<'STAGE24'")[1].splitlines()[1],validate=True))) as z:
        for k,lo,hi in [('server23',137,153),('control24',144,165)]:
            for i,s in enumerate(z.read('wf24/'+k+'.py').decode('utf8').splitlines(),1):
                if lo<=i<=hi:
                    print(k,i,re.sub('[0-9a-f]{32,}','<bound>',s),file=out)
with (here/'records/provenance.txt').open('x',encoding='utf8',newline='\n') as out:inspect()
