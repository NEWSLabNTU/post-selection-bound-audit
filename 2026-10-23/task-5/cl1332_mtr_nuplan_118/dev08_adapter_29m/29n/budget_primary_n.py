"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C7600": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "C7601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "C7681": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/stdout.txt",
  "9fc306f978b9e74a133fce54a2fb3c3d75512c8304f1d550a94a0ff947256c9e"
 ],
 "C7685": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/verify_actual_n.txt",
  "ff8113872b5007c441ab60dbf11c6af48e12831641b23f42ae84aa4cf3c4eff0"
 ],
 "C7900": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/receipt_extra_n.txt",
  "aa730bbdb5b52cff86ae78c514ba9adad3a3e69b2e121470c1f88fd7c7d34a3a"
 ],
 "C7889": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12828_10.4.42.241/stdout.txt",
  "a21eb0d95f7fa9b39f5c8cfba8a18860885fc80d6c1e32b4ec950bcfae29e440"
 ],
 "C4610": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py",
  "c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"
 ],
 "C4622": [
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "C5045": [
  "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e"
 ],
 "C5554": [
  "cl_mainline_coord_resume_20261226/takeover/records/test_placement_29m_r2.txt",
  "a6a8a04b3ee54eecaaaa31e082aa8d56e0d706de29d9282571da64ea6c79ef11"
 ],
 "C5756": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_STATUS_29M_r4.md",
  "fb994603e3e911a436180c41ae14961eed08ecfa5bfcb4c74a088a36c4c6c68e"
 ],
 "C5578": [
  "cl_mainline_coord_resume_20261226/takeover/mtr_cache_29m/REPORT_CACHE_29M.md",
  "dcb0e2fa27ddc5f792d5cccb539bdf0d4f5476b8ee1891c1f5776827be47a0b7"
 ],
 "C7808": [
  "cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_F3_29M.md",
  "fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/budget_primary_n.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    import ast
    me()
    order=pair('C7600','C7601')
    for k in pins:raw(k)
    for k in ('C7685','C7900'):eq(k+' accepted',lines(k)[-1],'RESULT: PASS')
    eq('scope','另按三步分别计 06、07 和 08' in order[4],True)
    gov=lines('C4622')
    eq('scope 06/07','限开发 06、07 四步' in gov[3],True)
    eq('historical location only','四套都与 118 的摘要相同' in lines('C5045')[21],True)
    old=lines('C5554')
    eq('separate placement only','正式账定在 home，证书账定在 evo' in lines('C5756')[19],True)
    cost=ast.literal_eval(old[22].partition('observed ')[2].split(' expected')[0])
    eq('historical 08 principal sizes',cost,[45748733107,45753783747])
    log('No re-evaluation of old all-home refusal. Destination occupancy unknown. 06/07 existing copies reflected once, no recopy. 08 hypothetical reserve only, not a prerequisite for administrative work.')
    v=json.loads(raw('C7681'))
    keys=('home','evo')
    free=[v[k]['upper_bytes'] for k in keys]
    inode=[v[k]['upper_inodes'] for k in keys]
    for i,k in enumerate(keys):
        x=v[k]
        eq(k+' upper', (free[i],inode[i]),(min(x['available_bytes']), min(x['available_inodes'])))
        eq(k+' sector rate per hour',x['bytes_per_hour_ceil'],(x['written_sectors']*512*3600*10**9+v['interval_ns']-1)//v['interval_ns'])
        log(k,'sample rate',x['bytes_per_hour_ceil'],'ceiling',10**10,'inode upper',inode[i])
    log('two samples','elapsed ns',v['interval_ns'],'bytes upper',free,'other candidates',json.loads(raw('C7889'))['reasons'])
    eq('logical separation only',v['distinct'],True)
    eq('release unavailable',(v['authorization'],v['commitment_clearance'],v['quota_clearance']),(False,False,False))
    tree=ast.parse(raw('C4610'))
    take=[n for n in tree.body if (isinstance(n,(ast.ClassDef,ast.FunctionDef)) and n.name in {'Hold','need','budget','count','threshold'}) or (isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None) in {'GB','QUANTUM','HOUR_NS','MIN_SECONDS'})]
    env={}
    exec(compile(ast.Module(body=take,type_ignores=[]),'desk29j: pure costs only','exec'),env)
    gate,score=env['budget']('f3'),env['budget']('score')
    req=env['threshold']
    eq('f3',gate,dict(primary=268435456,backup=268435456,control=67108864))
    eq('score',score,dict(primary=31788548096,backup=21289803776,control=67108864))
    eq('reference duration',env['MIN_SECONDS'],23760)
    eq('required per role', [req(b[k],23760) for b in (gate,score) for k in ('primary','backup')],[10**11]*4)
    eq('sample tie',[v[k]['written_sectors'] for k in keys],[0,0])
    def subtract(a,b):return [x-y for x,y in zip(a,b)]
    def step(code,stage,avail,budget):
        limit=[req(budget[k],23760) for k in ('primary','backup')]
        net=subtract(avail,[budget['control'],0])
        chosen=0 if net[0]>=net[1] else 1
        charge=[budget['primary'],budget['backup']]
        if chosen:charge.reverse()
        headroom=subtract(net,limit)
        left=subtract(net,charge)
        log(code,stage,'primary-if-no-other-charges',keys[chosen],'pre-step net upper',net,'required',limit,'headroom upper',headroom,'remainders upper',left,'status','blocked even optimistically' if min(headroom)<0 else 'undetermined')
        return left
    log('Each row ordered home/evo. Unreflected commitments, extra, logs, remaining quota and inode costs unknown. Upper bounds only. 08 borrows costs for planning only, never enters 29J decision.')
    after=free.copy()
    for seed in ('06','07','08'):
        add=cost if seed=='08' else [0,0]
        log(seed,'1 input increment',add,'isolated upper',subtract(free,add),'retaining prior upper',subtract(after,add))
        for label,base in [('alone',free),('retaining prior',after)]:
            a=subtract(base,add)
            if seed=='08':
                early=step(seed,label+' formal-only f3',subtract(base,[cost[0],0]),gate)
                step(seed,label+' delayed certificate score',subtract(early,[0,cost[1]]),score)
            next_f3=step(seed,label+' 2 f3',a,gate)
            next_score=step(seed,label+' 3 score',next_f3,score)
            if label=='retaining prior':after=next_score
    ref=lines('C5578')
    windows=int(re.search(r'(\d+) 窗',ref[20])[1])
    actions=int(re.search(r'(\d+) 动作',ref[20])[1])
    part=actions*(15360+256+7)
    eq('six body byte estimate, positions probabilities ids', (part,part*6),(int(re.search(r'单套 (\d+) B',ref[24])[1]),int(re.search(r'正文为 (\d+) B',ref[5])[1])))
    eq('inode rule','每套四文件，一个目录' in ref[25],True)
    log('no cache or data access. 6 complete sets use at least 30 inodes, files/dirs only.')
    for what,base in [('raw',free),('two 08 inputs',subtract(free,cost)),('after all illustrative development writes',after)]:
        slots=[max(0,x//part) for x in base]
        more=max(0,6-sum(slots))
        log('cache',what,'upper',base,'sum',sum(base),'body short',max(0,6*part-sum(base)),'max whole bodies',slots,'extra whole',more,'extra volume floor',more*part)
    log('six FP64 columns, strict bounds, 2 summary arrays',actions*6*8*6,actions*4*8*6,2*windows*6*8)
    log('not included in these floors: file rounding, directory blocks, headers, indexes, receipts, quota, logged control, other pending reservations, temporary work, outputs and safety margin. No assumption of compression or omission.')
    me()
    log('RESULT: PASS')
