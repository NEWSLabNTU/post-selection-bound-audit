"""Pinned PC administrative documents only. Do not follow the embedded source inventories."""
from pathlib import Path
import hashlib,re,json
W=Path(__file__).resolve().parent
T=Path.cwd()
order=T/'cl_mainline_coord_resume_20261226/takeover/NEW_ENV_BINDING_AND_SCAN_28_20261228.md'
claims=T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_NEW_ENV_BINDING_AND_SCAN_28_20261228.txt'
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_rebind28.txt').open('x',encoding='utf-8') as out:
    def check(k,v,expected):
        print(k,'observed',v,'expected',expected,file=out,flush=True)
        if v!=expected:raise SystemExit('stop '+k)
    def read(p,expected):
        b=p.read_bytes()
        check(str(p.relative_to(T)),sha(b),expected)
        return b
    def receipt(data,pin,k):
        rows=data.decode('utf-8-sig').splitlines()
        check(k+' last',rows[-1],'RESULT: PASS')
        check(k+' body',[l for l in rows if l.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+pin])
    receipt(read(claims,'aa98289aed5cbe03825ed79a3d0dd0f4965081cabead42b0f4d20c5eb1b07fc4'),'d1bd51e75ce30de224eee445ecf25a967c430f6616ecfb8d9d04ad5097be0667','dispatch')
    b=read(order,'d1bd51e75ce30de224eee445ecf25a967c430f6616ecfb8d9d04ad5097be0667')
    body=b.decode('utf-8-sig').replace('\r\n','\n')
    rows=re.findall(r'^(C\d+) \| (?:sha|exec) \| T5\\([^\r\n|]+?) \| ([0-9a-f]{64})$',body,re.M)
    wanted=["C13","C1800","C2591","C27","C3000","C3083","C3086","C3164","C3165","C3166","C3168","C3180","C3181","C3196","C3197"]
    check('dispatch claim count only',len(rows),24)
    selected={k:(T/p,d) for k,p,d in rows if k in wanted}
    check('118 and common',sorted(selected),wanted)
    texts={}
    for k,(p,d) in selected.items():
        buf=read(p,d)
        if k=='C3181':receipt(buf,selected['C3180'][1],k)
        if k in ('C3164','C3165','C3168','C3196','C3197'):texts[k]=buf.decode('utf-8').splitlines()
    for t,m,n in [('D01','C3164','C3196'),('G01','C3165','C3197')]:
        lines=texts[m]
        log=texts[n]
        check(t+' bound',log[1:3],['SCRIPT '+str(selected[m][0]),'SCRIPT_SHA256 '+selected[m][1]])
        check(t+' tested',texts['C3168'].count('candidate REQ_'+t+'.sh '+selected[m][1]+' wire '+selected[m][1]),1)
        check(t+' line 8',lines[7],'from importlib import metadata')
        check(t+' line 24',lines[23].strip(),"versions={k:metadata.version(k) for k in ('torch','numpy')}")
        check(t+' line 174',lines[173],'def metadata(stage):')
        order=[next(i for i,v in enumerate(lines,1) if marker in v) for marker in
               ("readings=survey(","job=metadata(stage)","w.mkdir(","emit('BEGIN'","rc=subprocess.run(")]
        check(t+' survey before material use/root/BEGIN/process',order,sorted(set(order)))
        check(t+' trace tags',[v.split()[0] for v in log[5:7]],['ENGINEERING_STOP','END_08_DIAG'])
        error,exitrec=[json.loads(v.split(' ',1)[1]) for v in log[5:7]]
        check(t+' trace',[error['kind'],error['at'],error['stage'],exitrec['stage'],exitrec['rc']],['AttributeError',20,t,t,1])
        check(t+' old exit',log[-2],'SSH_EXIT 1')
        check(t+' any BEGIN',any(v.startswith('BEGIN ') for v in log),False)
    print('118 scope 15 pinned files. Other 9 references not opened. No issue or retry.',file=out)
