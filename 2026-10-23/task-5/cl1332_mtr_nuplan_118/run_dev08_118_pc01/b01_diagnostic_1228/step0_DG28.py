"""Pinned PC administrative documents only. Do not follow the embedded source inventories."""
from pathlib import Path
import hashlib,re,json
W=Path(__file__).resolve().parent
T=Path.cwd()
order=T/'cl_mainline_coord_resume_20261226/takeover/ORDER_118_D01_G01_PARALLEL_20261228_r3.md'
claims=T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_D01_G01_PARALLEL_20261228_r3.txt'
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_DG28.txt').open('x',encoding='utf-8') as out:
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
    receipt(read(claims,'3fe6dc14d91c89ca2da05dea3039a0bb8caf2edd3eea2ad95c40a4d38ce40730'),'bcb66fdc917bcb298362ba9b10553614c3dd6a77d6d6d5602ceb56271856d4af','dispatch')
    b=read(order,'bcb66fdc917bcb298362ba9b10553614c3dd6a77d6d6d5602ceb56271856d4af')
    body=b.decode('utf-8-sig').replace('\r\n','\n')
    rows=re.findall(r'^(C\d+) \| (?:sha|exec) \| T5\\([^\r\n|]+?) \| ([0-9a-f]{64})$',body,re.M)
    check('ids',sorted(k for k,_,_ in rows),["C13","C1800","C2042","C2043","C2048","C2191","C2192","C2457","C2461","C2462","C2463","C2489","C2590","C2591","C2592","C2620","C27","C2905","C2906","C2920","C2922","C3076","C3077","C3083","C3086","C3087","C3163","C3164","C3165","C3166","C3167","C3168","C3176","C3179"])
    check('references',len(rows),34)
    check('exec',sorted(re.findall(r'^(C\d+) \| exec ',body,re.M)),['C2042','C2043','C2457','C2463','C2489','C3164','C3165'])
    check('plans',re.findall(r'^C\d+ \| plan \| (.+)$',body,re.M),['S08.KEY','S08.FREE','S08.EXIT'])
    check('lines',re.findall(r'^(C\d+) \| line ',body,re.M),['C3170'])
    src={k:(T/p,d) for k,p,d in rows}
    objects={}
    for k,(p,d) in src.items():
        buf=read(p,d)
        if k in ['C2592','C2906','C3077','C3087']: receipt(buf,src['C'+str(int(k[1:])-1)][1],k)
        if k=='C3086':check('C3170','精度和几何没有输入依赖' in buf.decode('utf-8-sig').splitlines()[7],True)
        if k in ['C3163','C3164','C3165','C3166','C3168']:objects[k]=buf
    check('original tool',src['C2042'][0],T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py')
    check('test',src['C3167'][1] in objects['C3166'].decode('utf-8'),True)
    report=objects['C3168'].decode('utf-8').splitlines()
    check('test footer',report[-1],'PC only, no station, process or scientific code run')
    for k,tag in [('C3164','D01'),('C3165','G01')]:
        p,d=src[k]
        check('path',p,W/('REQ_'+tag+'.sh'))
        check('wire',sha(objects[k].replace(b'\r\n',b'\n')),d)
        check('first',objects[k].splitlines()[0],b'nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?')
        check('tested',report.count('candidate '+p.name+' '+d+' wire '+d),1)
        check('judge',report.count('same judge '+tag+' observed True expected True'),1)
        dest=src['C2042'][0].parents[1]/'records'/('dev08_cause28_'+tag+'.txt')
        check('present '+str(dest),dest.exists() or dest.is_symlink(),False)
    env=objects['C3163'].decode('utf-8').splitlines()
    check('env exit',env[-2],'SSH_EXIT 0')
    msg=json.loads(env[5].split(' ',1)[1])
    check('identity',msg['host'],'newslab-118-server')
    have=(msg['gpu1_mib'],msg['host_B'],*msg['free_B'])
    want=(10752+4608,60*2**30,40000000000,500000000000)
    print('administrative snapshot observed',have,'expected at least for both',want,'no other uncovered obligation reported by coordinator or this operator',file=out)
    check('parallel eligible at snapshot',all(a>=b for a,b in zip(have,want)),True)
    print('34 files + 1 line + 3 plans. Two unused names. Each site request measures before and after staging.',file=out)
