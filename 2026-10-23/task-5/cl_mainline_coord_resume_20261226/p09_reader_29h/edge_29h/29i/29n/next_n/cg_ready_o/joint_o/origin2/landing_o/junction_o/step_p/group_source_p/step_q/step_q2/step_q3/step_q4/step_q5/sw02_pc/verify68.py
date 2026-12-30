"""PC only, no job command, network, receipt simulation or installation."""
import ast,hashlib,json,re
from pathlib import Path
here=Path(__file__).resolve().parent
rows=(here/'records/inputs.txt').read_text(encoding='utf8').splitlines()
sha=lambda data:hashlib.sha256(data).hexdigest()
raw={}
with (here/'records/check68.txt').open('x',encoding='utf8') as out:
    def check(name,seen,want):
        print(name,'observed',seen,'expected',want,file=out,flush=True)
        if seen!=want:
            raise ValueError(name)
    for row in rows[:20]:
        i,scope,pin,path=row.split(' ',3)
        i=int(i)
        raw[i]=Path(path).read_bytes()
        check(i,sha(raw[i]),pin)
    for n in (1,5,16):
        lines=raw[n+1].decode('utf-8-sig').splitlines()
        check(('receipt',n),lines[1],'draft sha256 after fill: '+sha(raw[n]))
        check(('gate',n),lines[-1],'RESULT: PASS')
    m=json.loads(raw[19])
    print('metadata',m,file=out)
    check('request bytes',len(raw[15]),40605)
    for key,val in dict(n=12868,host='10.4.42.241',rc=0,request_sha256=sha(raw[15]),
                        stdout_sha256=sha(raw[18]),stderr_sha256=sha(raw[20])).items():
        check(key,m[key],val)
    check('time',[m['start'],m['end']],['2026-12-29T23:26:45+08:00','2026-12-29T23:26:48+08:00'])
    check('stderr bytes',len(raw[20]),0)
    frame=json.loads(raw[18])
    ids=frame['identity']
    print('installed identity',ids,file=out)
    check('identity shape',type(ids) is list and len(ids)==3 and all(type(i) is int and i>0 for i in ids),True)
    check('device and owner',(ids[0],ids[2]),(2065,1000090))
    check('distinct inode',ids[1] not in (36447877,36447878),True)
    inventory={k:h for k,size,h in json.loads(raw[9])['modules']}
    modules={n:h for h,n in (r.split() for r in raw[10].decode('ascii').splitlines())}
    unique=('local29p.py','bounded_q.py','linux_q.py','live_q2.py')
    common=sorted(set(modules)-set(unique))
    check('common count',len(common),16)
    check('common hashes',all(inventory[n]==modules[n] for n in common),True)
    check('distinct live',modules['live_q2.py']!=inventory['live_q2.py'],True)
    expected=dict(kind='CL812_SOFTWARE_ONLY',identity=ids,alias='cl812_live_q2',
        host=sha(raw[9]),manifest=sha(raw[10]),shared=common,
        host_receipt='077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38',
        roots=['/home/thsxw/wf_cg_dev_29o_a01/software','/home/thsxw/wf_cg_dev_29o_a01/oversight'],
        addition={'MODULES_Q2.sha256':sha(raw[10]),**{n:modules[n] for n in unique}})
    check('keys',sorted(frame),sorted(expected))
    for key,val in expected.items():
        if key!='identity':
            check(key,frame[key],val)
    check('single canonical stdout',raw[18]==(json.dumps(frame,sort_keys=True,separators=(',',':'))+'\n').encode('ascii'),True)
    for row in rows:
        if row.startswith('>'):
            check(row,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',row,re.I),[])
    names=sorted({ast.unparse(n.func) for n in ast.walk(ast.parse(Path(__file__).read_bytes())) if isinstance(n,ast.Call)})
    print('calls',names,file=out)
    check('destructive calls',[s for s in names if re.search(r'\b(unlink|rmtree|rename|remove|replace|kill|chmod|chown|truncate)\b',s)],[])
    print('PC receipt matched. Outer exit supplied by coordinator. No fresh remote observation, service proof or verify.',file=out)
