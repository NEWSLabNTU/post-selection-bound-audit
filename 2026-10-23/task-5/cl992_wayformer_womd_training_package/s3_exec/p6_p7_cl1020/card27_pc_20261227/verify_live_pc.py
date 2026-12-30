"""Tier 1. Only local administrative digests, fixed columns and source syntax.
No server, simulation, import of study code, dataset, seal or digest of an artifact.
"""
import ast, json, re, hashlib, subprocess, sys, os
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[3]
H=lambda b:hashlib.sha256(b).hexdigest()
def check(label,actual,expected):
    print(label,'observed',repr(actual),'expected',repr(expected),flush=True)
    if actual!=expected:raise SystemExit('HOLD '+label)

def verify():
    raw=(D/'inputs.tsv').read_bytes()
    check('PC list',H(raw),'a98d149526944052d35337099c1820bdaecf1f150c202719eb991fe674858dfa')
    table={int(i):(T/p,h) for i,h,p in (s.split('\t') for s in raw.decode().splitlines())}
    check('named sources',len(table),53)
    def digest(i):return table[i][1]
    def data(i):return table[i][0].read_bytes()
    def txt(i):return data(i).decode('utf-8-sig')
    def parsed(i):return json.loads(txt(i))
    def attr(tree,k):
        (v,)=[a.value for a in tree.body if isinstance(a,ast.Assign) and getattr(a.targets[0],'id','')==k]
        return ast.literal_eval(v)
    take=[1,2,3,4,5,6,9,10,12,13,14,15,16,20,21,22,23,27,29,30,31,32,33,34,35,36,37,38,39,41,42,43,44,45,46,49,50]
    for i in take:
        p,h=table[i]
        check('input '+str(i)+' '+str(p),H(p.read_bytes()),h)
    folder=table[1][0].parent
    for name,pin,proof,n in [('ORDER_CARD27_241_WF_20261227','a0a062d8adad7598552691bd569a17871ecf9a1fe95525f6032ad13d0cc00da3','6d515c24b2b54657043df9499e10e2b6fed4a8138ae693063c6eca137d64d6ec',16), (table[1][0].stem,digest(1),digest(2),19)]:
        doc=(folder/(name+'.md')).read_bytes()
        rc=(folder/('CLAIMS_'+name+'.txt')).read_bytes()
        check(name,H(doc),pin)
        check('receipt',H(rc),proof)
        lines=rc.decode('utf-8-sig').splitlines()
        check('gate',(lines[1],lines[-2:]),('draft sha256 after fill: '+pin,['flags: 0','RESULT: PASS']))
        refs=[l.split(' | ') for l in doc.decode('utf-8-sig').splitlines() if re.match(r'^C\d+ \| ',l)]
        check('claims',len(refs),n)
        for k,kind,path,h in refs:
            check(k+' format',kind in ('sha','exec') and path.startswith('T5\\') and len(h)==64,True)
            check(k+' receipt',sum(l.startswith(k+' '+kind+' ') and l.endswith('expected '+h+' | observed '+h+' | MATCH') for l in lines),1)
            if k=='C2005':
                check('C2005 carried forward from first PC verification ONLY. Not reopened.',(T/path[3:],h),table[7])
                continue
            check(k+' '+path,H((T/path[3:]).read_bytes()),h)
    check('prior receipt',txt(10).splitlines()[1::len(txt(10).splitlines())-2],['draft sha256 after fill: '+digest(9),'RESULT: PASS'])
    check('owner route','工程、排期、资源和验收你代批' in txt(5),True)
    own=parsed(3)
    check('owner message',own['userMessage'],'01a2b7ee-d8da-7fc0-bdd6-6243cd6a45dc')
    replies=json.loads(own['raw'].split('\n')[1])
    check('separate', [r['answer'] for r in replies],['同意，代转这次只读清点','同意，限上述字节核对并代转'])
    op=attr(ast.parse(txt(16)),'OP')
    check('role',[x['id'] for x in parsed(4) if x['role']=='wf241'],[op])
    check('thread',op,'01a27483-73bf-7a93-9cc9-e91ebdeb2a23')
    check('SSH route',all(k in txt(15) for k in ('10.4.42.241','thsxw@','--script','meta.json','request.txt','stdout.txt','stderr.txt')),True)
    check('uid/host',all(k in txt(43) for k in ('newslab-server-241','1000090','thsxw')),True)
    check('release skills',txt(42).splitlines(),['research-core '+digest(49),'research-analysis '+digest(50)])
    check('maker and writer references',all(digest(i) in txt(20) for i in [21,22,23,31,33]),True)
    check('production pins',all(digest(i) in txt(30) for i in [31,32,33,34,35,36]) and digest(35) in txt(34),True)
    order=attr(ast.parse(txt(21)),'ORDER')
    amps=attr(ast.parse(txt(35)),'AMPS')
    for i in (22,23):
        check('order '+str(i),attr(ast.parse(txt(i)),'ORDER'),order)
    check('amp pairs',sorted(order),sorted((m,i) for m,t in amps.items() for i in range(len(t))))
    check('physical amps m',amps,{'N1':(0.1,0.3,1.,3.),'N1b':(0.1,0.3,1.,3.),'N2':(0.01,0.1)})
    check('AMPS source','AMPS[self.method][self.amplitude_index]' in txt(33),True)
    check('06 extra action','segments=[first, zero] + sets' in txt(21),True)
    check('07/08 start at zero',all('segments=[zero] + sets' in txt(i) for i in [22,23]),True)
    check('writer markers',all(k in txt(31) for k in ("out / 'WINDOWS.jsonl'","out / 'SEAL.json'","Share(out / 'share'")),True)
    check('positive shards',all(k in txt(32) for k in ("wid + '.npz'","if not prepared.count:","self.path / 'INDEX.json'")) and 'digest(canonical(self.key))' in txt(36),True)
    check('zero writer',all(k in txt(30) for k in ['import noise_wf as N','plain_zero = N.code_sha, N.bound, N.zero_gates','info = plain_zero(p, out)','N.main()']) and all(k in txt(31).splitlines()[i-1] for i,k in [(200,'def zero_gates(p, out)'),(206,"(out / 'WINDOWS.jsonl').open('xb')"),(222,'handle.write(canonical(line)'),(263,"R.dump(out / 'SEAL.json'"),(278,"'zero_gates': zero_gates"),(286,'seal(out)')]),True)
    base=((20261006,'evo',1),(20261007,'evo',0),(20261008,'home',0))
    roots={'evo':'/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets','home':parsed(27)['sets']}
    names=('zero_gates',)+tuple('%s_a%d'%pair for pair in order)
    for i in [21,22,23]:
        check('naming '+str(i),all(k in txt(i) for k in ['20261000 + int(ss)',"output=place + 'zero_gates'","output='%s%s_a%d' % (place, m, a)"]+ (["place = SETS + '/s%s_' % ss","SETS = SITE['sets']"] if i==23 else ["place = P7 + '/sets/s%s_' % ss","p7='/mnt/evo/thsxw/womd_eval/wf_p7_cl1020'"])),True)
    check('independent source phase',all(k in txt(20) for k in ['z=int(s==6)','phase=z+1+j',"zero=pin('zero_gates',z)"]),True)
    for seed,label,z in base:
        for j,suffix in enumerate(names):
            print('planned',seed,z+j,roots[label]+'/s%02d_'%(seed%100)+suffix,'marker',('and fixed WINDOWS.jsonl' if j==0 else 'only'))
    wrappers=[ast.literal_eval(ast.parse(l).body[0].value.args[0]) for l in txt(15).splitlines() if l.startswith(('DENY =','RM ='))]
    check('wrapper filters',len(wrappers),2)
    for i in (41,):
        source=txt(i)
        check('filters '+str(i),[bool(re.search(p,source)) for p in wrappers],[False,False])
        check('shell header '+str(i),source.splitlines()[:5],[
            'nvidia-smi --query-gpu=index,name,memory.used,utilization.gpu --format=csv,noheader,nounits || exit $?',
            'set -eu','ulimit -c 0','export CUDA_VISIBLE_DEVICES=""',"exec /usr/bin/python3 -IBS - <<'CARD27'"])
        check('end',source.splitlines()[-1],'CARD27')
        b=subprocess.run([r'C:\Program Files\Git\bin\bash.exe','--noprofile','--norc','-n'],input=data(i),capture_output=True)
        check('syntax only '+str(i),(b.returncode,b.stdout,b.stderr),(0,b'',b''))
        node=ast.parse('\n'.join(source.splitlines()[5:-1]))
        check('fixed seeds',attr(node,'BASE'),base)
        check('fixed names',attr(node,'ORDER'),names)
        check('fixed roots',{k:'/'+('/'.join(v+attr(node,'PREFIX')[k])) for k,v in attr(node,'VOLUMES').items()},roots)
        calls=sorted(set(ast.unparse(x.func) for x in ast.walk(node) if isinstance(x,ast.Call)))
        allow=set('require ValueError ExitStack os.open os.close stack.callback socket.gethostname os.getuid os.geteuid VOLUMES.items os.fstatvfs os.fstat at os.stat same stat.S_ISREG rows.append enumerate disks.items print probe sys.exit presence'.split())
        check('unexpected calls',sorted(set(calls)-allow),[])
        st=[x for x in ast.walk(node) if isinstance(x,ast.Call) and ast.unparse(x.func)=='os.stat']
        check('no link traversal',len(st)==2 and all('follow_symlinks=False' in ast.unparse(x) for x in st) and 'os.O_PATH | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC' in source,True)
        check('metadata leaves',sorted(set(x.value for x in ast.walk(node) if isinstance(x,ast.Constant) and isinstance(x.value,str) and x.value.endswith(('.json','.jsonl','.npz')))),['SEAL.json']+(['WINDOWS.jsonl'] if i==41 else []))
        if i==41:
            check('zero only',"if suffix=='zero_gates':\n                    rows.append(('ZERO_ROWS',seed,start,presence(parent,root,VOLUMES[label]+parts,at,'WINDOWS.jsonl')))" in source,True)
    print('BYTE27 eligibility only, no byte requests.')
    check('earlier request omitted WF','Wayformer 的历史计划与入口尚未逐项绑定，不在请求内' in txt(12),True)
    check('prior receipt WF lines',sum(x.startswith('| Wayformer 0') and '仅引用名称' in x for x in txt(9).splitlines()),3)
    check('layout reference',digest(37) in txt(16),True)
    code=parsed(37)['code']
    check('layout software and admin',len(code),81)
    for i in (38,39):
        check('source reference '+str(i),code['wf16/readers39/'+table[i][0].name],digest(i))
    for term in ('scenario_fold','design=np.stack','first_donor','stratum_p3','y=finite(y','X=feature'):
        check('native: '+term,term in txt(38),True)
    check('self end',H(Path(__file__).read_bytes()),sys.argv[1])
    print('PASS PC STATIC ONLY | 3 seeds | 33 admin noise segments | 33 fixed marker paths plus 3 zero output paths in r2 | no live finding')
if __name__=='__main__':
    with (D/'records'/'precheck.txt').open('x',encoding='utf8') as out:
        sys.stdout=out
        check('self start',H(Path(__file__).read_bytes()),sys.argv[1])
        verify()
