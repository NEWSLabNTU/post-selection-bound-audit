"""Only the named order, its receipt and named administrative/software inputs."""
import re,hashlib,json
from pathlib import Path
d=Path(__file__).resolve().parent
t=Path('D:/Codex/2026-10-23/task-5')
base=t/'cl_mainline_coord_resume_20261226/takeover'
name='WF241_CUSTODY_BUFFER_PC_20261228'
def check(k,a,b):
    print(k,'expected',a,'observed',b,file=f,flush=True)
    if type(a)!=type(b) or a!=b: raise SystemExit(2)
def pin(p,h):
    b=p.read_bytes()
    check(p.name+' exact path SHA',True,p==p.resolve(strict=True) and hashlib.sha256(b).hexdigest()==h)
    return b.decode('utf8')
with (d/'records/step0.txt').open('x',encoding='utf8',newline='\n') as f:
    order='5d7569bcf417b58e50d8c0489954a8c13f4247f7e93068ffd4d96e67862b3d73'
    text=pin(base/(name+'.md'),order)
    a=pin(base/('CLAIMS_'+name+'.txt'),'86c5a609968f4be51b55a1f69ca7bf48c0ccd1d0caba7fd0a216ec014cb7fbbb').splitlines()
    check('order pin','draft sha256 after fill: '+order,a[1])
    check('gate','RESULT: PASS',a[-1])
    rows=re.findall(r'^(C\d+) \| sha \| T5\\(.+?) \| ([a-f0-9]{64})\s*$',text,re.M)
    check('order rows',12,len(rows))
    data={}
    for k,p,h in rows:
        check(k+' in gate',1,a.count(f'{k} sha {t/p} expected {h} | observed {h} | MATCH'))
        if k not in ('C13','C27'):data[k]=pin(t/p,h)
    print('C13 C27 receipt text only. No old replies or release tree opened.',file=f)
    check('narrow purpose only','同意，仅补这些现成汇总',json.loads(data['C3081'])['source']['answer'])
    check('prior conditional gate','RESULT: PASS',data['C3282'].splitlines()[-1])
    check('separate slot still required',True,'现时不准接站或预记' in data['C3281'])
    check('ACL decision limited, only current account',True,'只保留当前本机账户' in data['C3302'])
    old=data['C1925'].splitlines()
    for i,trace in [(41,'LOG.iterdir()'),(42,'d.mkdir()'),(43,"'request.txt'"),(44,'StrictHostKeyChecking=yes'),(45,"'thsxw@'"),(48,'capture_output=True'),(52,'stdout_sha256='),(53,'write_bytes(so)'),(54,"'meta.json'"),(55,"'index.jsonl'"),(56,'json.dumps(meta)'),(57,'sys.stderr.write')]:
        check('original line '+str(i),True,trace in old[i-1])
    prev=data['C3296'].splitlines()
    facts=json.loads(prev[29])
    check('original named directory and thread',[True,True,False],[facts[x] for x in ('current_process_same_thread','named_directory','redirect')])
    check('DACL protected',False,facts['protected_dacl'])
    for who,write in [('authenticated_users',True),('users',False)]:
        aces=[x for x in facts['rule_summary'] if x['who']==who and x['effect']=='Allow' and x['to_file'] and x['to_directory'] and x['inherited']]
        check(who+' inherited allow read/write',[(True,write)],[(x['read_data'],x['change_data']) for x in aces])
    check('original recipient only',True,'RESTRICTED_WIRE_ONLY' in data['C3210'] and "MODE='SUMMARY'" in data['C3213'])
    print('Current default denied. No permission, principal, station, index, number or old receipt probe.',file=f)
