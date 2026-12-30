"""P06 29A, only assigned PC sources. No references followed."""
from pathlib import Path
import sys,hashlib,json,re
W=Path(__file__).resolve().parent
T=W.parents[1]
P=T/'cl1332_mtr_nuplan_118'
D=P/'exec/dev0607_gate26_pc01'
pins={
 "C3126": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "C3127": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
  "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
 ],
 "C3129": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/PACK.sha256",
  "f80b622ab370cdd77d05e7a06dac8767324d86f925b50b9ee7408c208ed13793"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C3202": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/compose.py",
  "1c71848cf921e33b5b63efb1fa6a03e93fde367d9dc0b4b9ef2be76bf8706fbd"
 ],
 "C3205": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in",
  "bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C3207": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/02_s06_score.in",
  "3eaa20fe31f7d8427a13c71bd51a6514def9e57832aebc5e1812ad06d5f3a4a3"
 ],
 "C3208": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/03_s07_f3.in",
  "0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f"
 ],
 "C3209": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/04_s07_score.in",
  "9fef3fea3afaf7ce1befdb73ba51161e55e6b4adf9db93ed7207cf692355dd76"
 ],
 "C3220": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/HANDOFF_START_RECORD_PC26.md",
  "1b2b1e991e227c6bb3abb4fca81cd1f946b6a20edf45c1843e49ad49ee8777e3"
 ],
 "C3221": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/CLAIMS_HANDOFF_START_RECORD_PC26.txt",
  "e3633deaee11300427cc4242d811f757d0d0b61db82a9e9b13c9bac4673ed2b1"
 ],
 "C3322": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
  "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
 ],
 "C3323": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
  "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
 ],
 "C3324": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ],
 "C3325": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/single_admin.py",
  "ce84925d284851857a1cfb3989962f11d7808e088c26735e35f9621874fbf199"
 ],
 "C3328": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/DELTA_ADMIN_28.txt",
  "94028bae30435a83d06f3b70ab2da683b7b82d1903338248d305f00fdfb988f6"
 ],
 "C4110": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/HANDOFF_ADMIN28.md",
  "e3a4c3a4d44e72c4387a8ab37543b59dcb6086598f4eb5f80bf6a4123f0af1c0"
 ],
 "C4111": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/CLAIMS_HANDOFF_ADMIN28.txt",
  "fe6953b9b613ce13305464e92c36b7a2d6c69d2d59d463dc2d6280eded07a3f0"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/source29.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def read(k):
        path,pin=pins[k]
        f=T/path
        eq(k+' exists',f.is_file(),True)
        b=f.read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b.decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=read(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return read(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    pair('C4110','C4111')
    pair('C3220','C3221')
    src={k:read(k) for k in pins if k not in ('C4110','C4111','C3220','C3221')}
    def obj(k):return json.loads('\n'.join(src[k]))
    pre=obj('C3323')
    tab=obj('C3322')
    eq('unissued',(pre['state'],tab['state']),('PC_ONLY_UNISSUED',)*2)
    eq('preflight no reservation or bytes',[pre[x] for x in ('dispatch','issue','lease','permit','request_bytes','send')],[None]*6)
    eq('preflight table',pre['bindings']['sha256'],pins['C3322'][1])
    eq('preflight witness',pre['bindings']['witness_sha256'],pins['C3201'][1])
    outer=obj('C3205')
    eq('probe body',sha(outer['UNISSUED_ADAPTER'].encode()),outer['decoded_sha256'])
    tags=['01_s06_f3','02_s06_score','03_s07_f3','04_s07_score']
    names=('request','worker','launch','bindings')
    eq('row count',len(tab['sequence']),len(tags))
    pack={s.split('  ')[1]:s.split('  ')[0] for s in src['C3129']}
    eq('original manifest count',len(src['C3129']),16)
    eq('exact names',sorted(pack),sorted(t+'.'+k+'.in' for t in tags for k in names))
    for i,t in enumerate(tags):
        row=tab['sequence'][i]
        eq(t+' identity',[row[k] for k in ['step','seed','mode','purpose','previous']],
           [t,20261006+i//2,t.rsplit('_',1)[1],'scoring' if i%2 else 'minimum_usability_gate',tags[i-1] if i else 'custodian_initial'])
        eq(t+' unfilled',all(v is None for v in row['unfilled'].values()),True)
        eq(t+' pack',row['pack_sha256'],pins['C3129'][1])
        e='C'+str(3206+i)
        ext=obj(e)
        eq(t+' extension',row['extension'],dict(file='../start_evidence_pc01/'+t+'.in',sha256=pins[e][1]))
        eq(t+' outer link',[ext['status'],ext['step'],ext['outer'],row['outer_sha256'],row['probe_bytes_sha256'],row['worker_call_sha256']],
           ['PC_UNISSUED',t,pins['C3205'][1],pins['C3205'][1],outer['decoded_sha256'],ext['primary_call_sha256']])
        eq(t+' original copies count',[len(row['original']),len(ext['base'])],[4,4])
        for k in names:
            name=t+'.'+k+'.in'
            f=D/'review'/name
            eq(name+' manifest,table,extension',[sha(f.read_bytes()),row['original']['../review/'+name],ext['base'][name]],[pack[name]]*3)
    log('Only local unissued template bytes and correspondence. No path inside a template followed. No old acceptance invoked.')
    me()
print('P06 static links')
