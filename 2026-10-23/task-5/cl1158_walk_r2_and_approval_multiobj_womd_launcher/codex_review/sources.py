"""Read only named local sources and pre-existing synthetic evidence. The identifiers are for the report."""
from pathlib import Path
from hashlib import sha256
import json,re
o=Path(__file__).resolve().parent
top=o.parents[1]
q=o.parent/'REVIEW_REQUEST_CL1158_MULTIOBJ_WOMD_WALK_R2_AND_LAUNCHER.md'
bound={k:top/p[3:] for k,p in re.findall(r'^(C\d+) \| sha \| (.*?) \| ',q.read_text(encoding='utf-8'),re.M)}
v=bound['C01'].parent
s=bound['C09'].parent
t=s.parent
r=bound['C15'].parent
ev=t/'fetched_s02/ev'
lines=lambda p:p.read_bytes().splitlines()
dig=lambda p:sha256(p.read_bytes()).hexdigest()
a=[q,q.with_name('CLAIMS_'+q.stem+'.txt'),s/'wmo_evidence.py']   # 18-20
a+=[v/'code'/('wmo_'+x) for x in ['gate.py','common.py','core.py','pool.py','child.py','sandbox.sh']] # 21-26
a+=[r/'census.py',r/'environment.py',v/'results/v4/cfg_v4/config_real.json']  # 27-29
a+=[t/'stage/preflight_b_r3.py',t/'src/q2_identity.py',t/'src/q3_source_check.py',t/'records/CHECK_S02.txt',t/'records/PREFLIGHT_SHOWN.txt',t/'fetched/q/q2.log',t/'fetched_s02/chain.log'] #30-36
a+=[ev/x for x in ['POST_EXIT.json','SERVER_LOG_LINES.txt','PROCESS.txt','CALL.txt','EXIT','GATE.txt','BEFORE.txt','DURING.txt','EVIDENCE_CHECK.txt']] #37-45
a+=[t/'records'/('P9_'+x+'_r2.txt') for x in ['CASES','REHEARSE','CLOSE']]  #46-48
a+=[v/'results/v4/rehearsal_v4/REHEARSAL_child_dead_fallback_k1_label_fails_log_release.json'] #49
a+=[s/x for x in ['call_rehearsal.sh','make_release_rehearsal.py','verify_release.py','fill_ruling_sha.py','chain_s02.sh','t_gate.sh','t_evidence.sh','check_release.py']] #50-57
a+=[o/'identity.py',o/'records/identity.txt',Path(__file__).resolve()] #58-60
a+=[v/'code'/x for x in ['wmo_free.py','cl1005_core.py']] #61-62
def ck(name,expect,got):
    print(name,'expected',expect,'observed',got,'MATCH' if expect==got else 'MISMATCH',file=f,flush=True)
    if expect!=got: raise SystemExit(1)
with (o/'records/sources.txt').open('x',encoding='utf-8') as f:
    print('hash observations',file=f)
    for i,p in enumerate(a,18): print('C%02d | sha | T5\\%s | %s'%(i,p.relative_to(top),dig(p)),file=f)
    print('approval rows 21-28 inclusive / report rows 35,37,38 / delivery 273 / formal call 7',file=f)
    for src,rows,files in [(bound['C06'],range(21,29),[bound['C08'],bound['C09'],a[2],bound['C07'],a[53-18],a[52-18],bound['C10'],bound['C13']]),(bound['C03'],[35,37,38],a[12:15]),(bound['C01'],[273],[a[49-18]]),(bound['C08'],[7],[a[29-18]])]:
        for n,p in zip(rows,files):
            ck(p.name,re.search(rb'[a-f0-9]{64}',lines(src)[n-1]).group().decode(),dig(p))
    print('stored synthetic example, local linkage only',file=f)
    ps=json.loads((ev/'POST_EXIT.json').read_bytes())
    start,close=map(json.loads,lines(ev/'SERVER_LOG_LINES.txt'))
    h=sha256(lines(a[47-18])[3].split(b'LINE ',1)[1]).hexdigest()
    end=json.loads(lines(a[48-18])[3].split(b'LINE ',1)[1])
    ck('start digest PC to server',h,start['shared_log_start_line_sha256'])
    ck('start digest PC to end',h,end['start_line_sha256'])
    ck('PID',start['pid'],int(lines(ev/'PROCESS.txt')[0].split()[0].split(b'=')[1]))
    ck('server log copy',ps['3_server_log']['sha256'],dig(ev/'SERVER_LOG_LINES.txt'))
    ck('exit',int(lines(ev/'EXIT')[0].split()[0][3:]),ps['4_exit']['raw'])
    ck('close openings',close['label_openings'],end['label_openings'])
    for key in ['main','descriptive']:
        ck(key,close['results']['RESULTS_'+key.upper()+'.json'],end['results_'+key+'_sha256'])
    print('RESULT: PASS',file=f)
