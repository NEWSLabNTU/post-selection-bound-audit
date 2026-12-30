"""Pinned PC administrative documents only. Do not follow the embedded source inventories."""
from pathlib import Path
import hashlib,re,json,ast
W=Path(__file__).resolve().parent
T=Path.cwd()
order=T/'cl_mainline_coord_resume_20261226/takeover/ORDER_118_FORWARD08_20261228_r3.md'
claims=T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_FORWARD08_20261228_r3.txt'
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_m.txt').open('x',encoding='utf-8') as out:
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
    receipt(read(claims,'ce8d54973581f617302cc97842ef7448c2ee6a51c65b414f6d51502a09991cbf'),'5d01105a1c3594e575859edea6e6667c61b2e490f25d95e8378b125d7f1eedcc','dispatch')
    b=read(order,'5d01105a1c3594e575859edea6e6667c61b2e490f25d95e8378b125d7f1eedcc')
    body=b.decode('utf-8-sig').replace('\r\n','\n')
    rows=re.findall(r'^(C\d+) \| (?:sha|exec) \| T5\\([^\r\n|]+?) \| ([0-9a-f]{64})$',body,re.M)
    check('ids',sorted(k for k,_,_ in rows),["C13","C1800","C2042","C2043","C2048","C2191","C2192","C2457","C2461","C2462","C2463","C2489","C2590","C2591","C2592","C27","C2905","C2906","C2920","C2922","C3076","C3077","C3083","C3086","C3166","C3167","C3168","C3221","C3222","C3229","C3308","C3311","C3314","C3315","C3321","C3322","C3323","C3324","C3325","C3330","C3331"])
    check('count',len(rows),41)
    src={k:(T/p,d) for k,p,d in rows}
    buf={k:read(p,d) for k,(p,d) in src.items()}
    receipt(buf['C3315'],src['C3314'][1],'G acceptance')
    check('exec',re.findall(r'^(C\d+) \| exec \|',body,re.M),['C2042','C2043','C2457','C2463','C2489','C3321'])
    check('line',re.findall(r'^C3170 \| line \| T5\\([^\r\n|]+?) \| 8 \| contains "精度和几何没有输入依赖"$',body,re.M),[str(src['C3086'][0].relative_to(T))])
    check('C3170','精度和几何没有输入依赖' in buf['C3086'].decode().splitlines()[7],True)
    check('plans',re.findall(r'^(C\d+) \| plan \| (\S+)$',body,re.M),[('C3171','S08.KEY'),('C3172','S08.FREE'),('C3173','S08.EXIT')])
    g=buf['C3308'].decode().splitlines()
    r=json.loads(g[5].split(' ',1)[1])
    check('independent G proof',[g[5].split(' ')[0],r['status'],r['stage'],r['outer_rc'],r['process_rc'],g[-2]],['G01_RECONCILE','existing_verified','G01',1,0,'SSH_EXIT 0'])
    c=buf['C3321']
    check('candidate',sha(c),'0a16afbb3a6ebd1ebabfb80db19d1e80ffe103e2d997dbbe310fc6eb2d38eeb1')
    check('wire',b'\r' not in c and c.startswith(b'nvidia-smi'),True)
    module=ast.parse('\n'.join(c.decode().splitlines()[4:-1]))
    args=module.body[-1].value.args[0].args
    check('command',[ast.literal_eval(n) for n in args[:4]],['F01',3,[10752,21474836480,40000000000,500000000000],[0,0,0,0]])
    check('only G bound',ast.literal_eval(args[-1])=={'G01':r['link']},True)
    values={n.targets[0].id:n.value for n in module.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)}
    check('parts',ast.literal_eval(values['G_PARTS'])==r['parts_pin'],True)
    check('deployed inputs',ast.literal_eval(values['BOUND'])['request'],src['C3222'][1])
    check('root',ast.literal_eval(values['CASE']),'DEV08_CAUSE28_R2')
    check('science unmodified',c.splitlines()[-3]==buf['C3222'].splitlines()[-3],True)
    check('parent coverage','9 expected denials' in buf['C3323'].decode(),True)
    check('bound by original receipt',src['C3308'][1] in buf['C3324'].decode(),True)
    check('new F name',__import__('os').path.lexists(T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_F01.txt'),False)
    print('41 pinned files + 1 line + 3 plans. Prior G01 outer 1 unchanged. No J authorization.',file=out)
