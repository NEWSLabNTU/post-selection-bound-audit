"""Compare documentation of the handoff, never any object referenced by it."""
from pathlib import Path
import hashlib,re,sys
W=Path(__file__).resolve().parent
T=W.parents[1]
src={
    "build":("cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/DELIVERY_CL1017_20_DEV_INPUT_20261212.md","cad55aac5b562b58c556d9511e1d203d6f31f3332a1fab269042aa7a28c5d2ab"),
    "method":("cl1332_mtr_nuplan_118/range_a04_28d/HANDOFF_NM_A04_28D.md","ccc84ef1a9a05135eec8bc3f0b27d7c0c3c50124b83084bda1e4ea4052a14577"),
    "07":("cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.txt","538970b31abe55dd58ab5c8461a279bc3e2f68ec9ccd59e43abfe3ecf80f47b7"),
    "08":("cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt","b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8"),
    "noise":("cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/ACCEPTANCE_PLAN_NOISE.md","103e8fe8dc8fd0620f4786f42d0b1388071e790a05157d183ed9c24c6c590498"),
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/binding_i.txt').open('x',encoding='utf-8') as fo:
    def log(*args):print(*args,file=fo,flush=True)
    def same(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit('changed '+k)
    def pin():same("self",sha(Path(__file__).read_bytes()),sys.argv[1])
    pin()
    docs={}
    for k,(rel,h) in src.items():
        raw=(T/rel).read_bytes()
        same(k+' '+rel,sha(raw),h)
        docs[k]=raw.decode('utf-8-sig').splitlines()
    build=docs['build']
    log('Claim reference projection only, no underlying file or individual keys.')
    for j in (6,10,11,19,20,21,22,23,33,36,39):
        s=build[j-1]
        ids=re.findall(r'\b[A-Z]\d{1,4}\b',s)
        tags=[t for t in ('录制','成员','类型','车日','全量','顺序','次序','全池','清单','每窗','候选','合法','非空','目标','原槽','槽位','历史','清零','接纳','来源','锚速','锚点','完整','未截断','WINDOWS','摘要','相同','相符','通过','有效','资格','主视图','交接','覆盖','全选','程序','动作','身份','一致','地图','检查','对照','不符','例外') if t in s]
        if j==6:tags+=re.findall(r'CL\d+|科研[（(]\d+[）)]',s)
        log('build',j,','.join(ids),','.join(tags))
    hex64=r'(?<![0-9a-f])[a-f0-9]{64}(?![0-9a-f])'
    def hexes(lines):return set(re.findall(hex64,'\n'.join(lines)))
    method={}
    for s in docs["method"]:
        mat=re.match(r'^(C60(?:1[0-9]|2[01])) \| sha \| .+ \| ([a-f0-9]{64})$',s)
        if mat:method[mat[1]]=mat[2]
    log('Discovery only: method pins with direct documentary reuse. A match would not establish execution.',list(method))
    for name in ('build','07','08'):
        hs=hexes(docs[name])
        log(name,'same explicit program pin as 28D',sorted(k for k,h in method.items() if h in hs))
    for j in (20,22,33,36):
        block=build[j-1]
        ids=set(re.findall(r'\b[A-Z]\d{1,4}\b',block))
        links=[l for l in build if l.split(' | ',1)[0] in ids]
        refs=hexes([block]+links)
        log('build',j,'reference ids',sorted(ids),'explicit pins present',bool(refs),
            'direct overlap with ledger-document claims only',[(k,bool(refs & hexes(docs[k]))) for k in ('07','08')])
    for k,ids in [('07',('C02','C17','C18')),('08',('C01','C24'))]:
        for j,s in enumerate(docs[k],1):
            h=s.split(' ',1)[0]
            if h not in ids:continue
            # Only document titles, if clearly public authority documents. Otherwise no path.
            leaf=re.split(r'[\\/]',s.split(' expected ',1)[0])[-1].split(' | ',1)[0]
            ok=re.fullmatch(r'(?:DISPATCH|ORDER|RELEASE)_MTR_[A-Za-z0-9_]+\.md',leaf)
            log(k,'administrative reference',j,h,leaf if ok else 'no eligible standalone authority title')
    for j,t in [(3,'另行放行'),(9,'ID 字节序'),(12,'第 q 行'),(13,'零幅 N2'),(13,'V 门'),(14,'零幅 N1'),(14,'R 门'),(15,'尾批取实际长度')]:
        same('noise method '+str(j)+' '+t,t in docs['noise'][j-1],True)
    log('No order or acceptance inferred from a fragment, a name, or a repeated pin.')
    pin()
print('Document-to-document linkage only')
