from pathlib import Path
import hashlib,re,sys,traceback
root=Path.cwd()
pc=Path(__file__).resolve().parent
def check(k,x,y):
    print(k,'expected',y,'observed',x,file=out,flush=True)
    if x!=y:raise ValueError(k)
def verify():
    base=root/'cl_mainline_coord_resume_20261226/takeover'
    page=base/'RESOURCE_RULE_PARALLEL_20261228.md'
    rc=base/'CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt'
    sha=lambda b:hashlib.sha256(b).hexdigest()
    receipt=rc.read_bytes()
    check('receipt bytes',sha(receipt),'643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3')
    r=receipt.decode('utf-8-sig')
    check('last',r.strip().splitlines()[-1],'RESULT: PASS')
    raw=page.read_bytes()
    check('dispatch bytes',sha(raw),'ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d')
    check('verified receipt',r.splitlines()[1],'draft sha256 after fill: '+sha(raw))
    claims=re.findall(r'^C([0-9]+) \| sha \| T5\\([^|]+?) \| ([0-9a-f]{64})\r?$',raw.decode('utf-8-sig'),re.M)
    check('claims',len(claims),7)
    check('IDs',sorted(int(n) for n,p,h in claims),[13,27,1800,2191,2192,2193,2590])
    refs={}
    for n,p,h in claims:
        f=root/p
        check('C'+n+' path',f.resolve(strict=True)==f and f.is_relative_to(root),True)
        refs[n]=f.read_bytes()
        check('C'+n,sha(refs[n]),h)
        check('C'+n+' receipt','expected '+h+' | observed '+h+' | MATCH' in r,True)
    check('original ruling','01a2b844-d42f-73f0-95c9-b219693ddc71' in refs['2590'].decode('utf-8-sig'),True)
    check('prior receipt',refs['2193'].decode('utf-8-sig').strip().endswith('RESULT: PASS') and 'draft sha256 after fill: '+sha(refs['2192']) in refs['2193'].decode('utf-8-sig'),True)
    print('Scheduling acknowledgement only. Existing own conversation: 118 presence-only already concluded. 241 byte identity not eligible under evidence and authority. No independent authorized operation delayed by queue identified. No new work, no access or external communication. Original holds continue.',file=out)
    print('PASS',file=out)
with (pc/'records'/'parallel28.txt').open('x',encoding='utf8') as out:
    try: verify()
    except Exception as e:
        print('HOLD',type(e).__name__,traceback.extract_tb(e.__traceback__)[-1].lineno,file=out)
        sys.exit(1)