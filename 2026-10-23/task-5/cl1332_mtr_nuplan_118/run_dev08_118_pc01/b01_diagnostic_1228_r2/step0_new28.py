"""Pinned PC administrative documents only. Do not follow the embedded source inventories."""
from pathlib import Path
import hashlib,re,json
W=Path(__file__).resolve().parent
T=Path.cwd()
order=T/'cl_mainline_coord_resume_20261226/takeover/ORDER_118_CAUSE28_NEW_ROOT_20261228.md'
claims=T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_CAUSE28_NEW_ROOT_20261228.txt'
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_new28.txt').open('x',encoding='utf-8') as out:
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
    receipt(read(claims,'7b060f0ba44ac8d299b9ace5b8826db83f2007758066611003b50e6729aaa34d'),'12debdb500a6a17f2aedeb49aa68fa56c865ca982a4464cac090cabba16585ed','dispatch')
    b=read(order,'12debdb500a6a17f2aedeb49aa68fa56c865ca982a4464cac090cabba16585ed')
    body=b.decode('utf-8-sig').replace('\r\n','\n')
    rows=re.findall(r'^(C\d+) \| (?:sha|exec) \| T5\\([^\r\n|]+?) \| ([0-9a-f]{64})$',body,re.M)
    check('ids',sorted(k for k,_,_ in rows),["C13","C1800","C2042","C2043","C2048","C2191","C2192","C2457","C2461","C2462","C2463","C2489","C2590","C2591","C2592","C2620","C27","C2905","C2906","C2920","C2922","C3076","C3077","C3083","C3086","C3087","C3163","C3166","C3167","C3168","C3180","C3181","C3196","C3197","C3198","C3199","C3221","C3222","C3223","C3224","C3225","C3226","C3227","C3228"])
    check('references',len(rows),44)
    check('exec',sorted(re.findall(r'^(C\d+) \| exec ',body,re.M)),['C2042','C2043','C2457','C2463','C2489','C3221','C3222'])
    check('plans',re.findall(r'^C\d+ \| plan \| (.+)$',body,re.M),['S08.KEY','S08.FREE','S08.EXIT'])
    check('lines',re.findall(r'^(C\d+) \| line ',body,re.M),['C3170'])
    src={k:(T/p,d) for k,p,d in rows}
    objects={}
    for k,(p,d) in src.items():
        buf=read(p,d)
        if k in ['C2592','C2906','C3077','C3087','C3181','C3199']: receipt(buf,src['C'+str(int(k[1:])-1)][1],k)
        if k=='C3086':check('C3170','精度和几何没有输入依赖' in buf.decode('utf-8-sig').splitlines()[7],True)
        if k in ['C3163','C3221','C3222','C3166','C3168','C3224','C3226','C3228','C3196','C3197']:objects[k]=buf
    check('original tool',src['C2042'][0],T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py')
    check('test',src['C3167'][1] in objects['C3166'].decode('utf-8'),True)
    report=objects['C3168'].decode('utf-8').splitlines()
    check('test footer',report[-1],'PC only, no station, process or scientific code run')
    check('r2 test',src['C3225'][1] in objects['C3224'].decode('utf-8'),True)
    new=objects['C3226'].decode('utf-8').splitlines()
    check('outer exits',new.count('test exit observed 0 expected 0'),2)
    check('version faults',new.count('test exit observed 1 expected 1'),2)
    check('independent review',objects['C3228'].decode('utf-8-sig').splitlines()[-1],'RESULT: PASS')
    check('original exits',[objects[i].decode().splitlines()[-2] for i in ('C3196','C3197')],['SSH_EXIT 1']*2)
    for k,tag in [('C3221','D01'),('C3222','G01')]:
        p,d=src[k]
        check('path',p,W/('REQ_'+tag+'.sh'))
        check('wire',sha(objects[k].replace(b'\r\n',b'\n')),d)
        check('first',objects[k].splitlines()[0],b'nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?')
        check('tested',new.count('PC candidate '+p.name+' '+d+' '+str(len(objects[k]))+' bytes'),1)
        old=objects[k].replace(b'import metadata as package_metadata',b'import metadata').replace(b'package_metadata.version(k)',b'metadata.version(k)').replace(b"CASE='DEV08_CAUSE28_R2'",b"CASE='DEV08_CAUSE28'")
        orig=sha(old)
        check('old pin',orig,{'D01':'7682ac18b161099c4db37c0db6b0f192f57d3559031219b80efc1aec183bbb6c','G01':'2f9894d1bcea52bf00ca82c18e79f435fa1300f4fb37a31b1ee3a7f6ca5affa7'}[tag])
        check('diff lines',[i for i,(a,b) in enumerate(zip(old.splitlines(),objects[k].splitlines()),1) if a!=b],[8,24,141])
        check('tested original',report.count('candidate '+p.name+' '+orig+' wire '+orig),1)
        check('judge',report.count('same judge '+tag+' observed True expected True'),1)
        dest=src['C2042'][0].parents[1]/'records'/('dev08_cause28_r2_'+tag+'.txt')
        check('present '+str(dest),dest.exists() or dest.is_symlink(),False)
    env=objects['C3163'].decode('utf-8').splitlines()
    check('env exit',env[-2],'SSH_EXIT 0')
    msg=json.loads(env[5].split(' ',1)[1])
    check('identity',msg['host'],'newslab-118-server')
    have=(msg['gpu1_mib'],msg['host_B'],*msg['free_B'])
    want=(10752+4608,60*2**30,40000000000,500000000000)
    print('administrative snapshot observed',have,'expected at least for both',want,'no other uncovered obligation reported by coordinator or this operator',file=out)
    check('parallel eligible at snapshot',all(a>=b for a,b in zip(have,want)),True)
    print('44 files + 1 line + 3 plans. Two unused names. Each site request measures before and after staging.',file=out)
