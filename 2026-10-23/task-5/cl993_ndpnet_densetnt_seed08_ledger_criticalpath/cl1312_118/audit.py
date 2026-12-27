"""PC administrative recheck. No project imports or payload access."""
from pathlib import Path
import ast, csv, hashlib, json, re
from datetime import datetime,timedelta
D=Path(__file__).resolve().parent
G=D.parent
T=G.parent
V=G/'cl1308_dense_receive'
M=T/'cl_mainline_next_after1311_20261216'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return p.read_text('utf-8-sig')
def match(k,got,expected):
    print(k,'observed',got,'expected',expected,'MATCH' if got==expected else 'HOLD')
    if got!=expected:raise ValueError(k)
def main():
    p=M/'NEXT_KEYAN10_AFTER_CL1311_r2.md'
    match('dispatch',h(p),'013315c572e558a13cdd28069231c80b2c09af26ba222211aa6c4cd944d4e3f1')
    a=read(M/'CLAIMS_NEXT_KEYAN10_AFTER_CL1311_r2.txt').splitlines()
    match('dispatch-receipt',a[1].split()[-1],h(p))
    match('dispatch-status',a[-1],'RESULT: PASS')
    for line in read(p).splitlines():
        if re.match(r'C(03|04|15|16|2[3-7]|3[789]|40) \|',line):
            k,kind,path,pin=line.split(' | ')
            match(k,h(T/path[3:]),pin)
    match('bindings',h(V/'A01_BINDINGS.tsv'),'d20874c81fd1ce99670d501a0957cd70ed6d18d147a6446f59e36e0a2f7b5305')
    rr=list(csv.DictReader(read(V/'A01_BINDINGS.tsv').splitlines(),delimiter='\t'))
    for x in rr:match(x['path_from_T5'],h(T/x['path_from_T5']),x['sha256'])
    for role in ('B1','B2'):
        root=V/(role+'_r2')/'package'
        f='MANIFEST.'+role
        m=json.loads(read(root/f))
        match(role+' files',sorted(p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()),sorted([*m,f]))
        for k,pin in m.items():match(k,h(root/k),pin)
    print('bindings observed',len(rr),'expected from pinned A01_BINDINGS.tsv')
    loc=G/'n0_entry'
    obs=read(loc/'records/cl1312_state01')
    for name,path in [('TOOL_SHA256',loc/'tools/n0_118.py'),('SCRIPT_SHA256',G/'cl1307_dense118/state118.sh')]:
        match(name,re.search(name+r' (\w+)',obs)[1],h(path))
    match('admin exit',obs.split()[-1],'0')
    for line in obs.splitlines():
        if re.search('JOB_|SHARD_|SEED_TOTAL|ABSENT|PRESENT|QUOTA|MiB|2026100[678]$|^ext2|^/dev|PC_END',line):print(line)
    print('expected for release 3 x 96 distinct markers + 3 successful totals, 0/0 exits, no workers, registry/site proof')
    print('observed release NOT ESTABLISHED by this observation')
    counts=re.findall(r'^\s+(\d+) 2026100[678]$',obs,re.M)
    remaining=288-sum(map(int,counts))
    basis=read(M/'OBS_AFTER_CL1311.txt')+'\n'+obs
    times=[datetime.fromisoformat(t) for t in re.findall(r'^(\S+) SHARD_RC 20261007_t\d+_',basis,re.M)]
    for k in (4,8):
        start,end=times[-1-k],times[-1]
        eta=end+(end-start)*remaining/k
        print('projection',k,start,end,remaining,eta,'plus ideal compute',eta+timedelta(hours=14.39))
    f=list(map(int,re.findall(r'^/dev/\S+\s+\d+\s+\d+\s+(\d+)',obs,re.M)))
    units=list(map(int,re.findall(r'^ext2/ext3 (\d+) ',obs,re.M)))
    k31=T/'cl991_ndpnet_densetnt_prescoring_proposal/outputs/K31_COUNTS.txt'
    match('K31 admin',h(k31),'281dd3fc9c759f1517eda3b710f81b456578f0bad9f37faf2920bb2821ee7d87')
    b12=read(D/'cl1306_keyan10/dense/b12.py')
    match('same roster',read(k31).split()[1],re.search("WINDOWS='(.*?)'",b12)[1])
    mx=int(re.search(r'max L_w (\d+)',read(k31))[1])
    gap=(1+62+31*mx)//2
    N=3299254
    for label,k,consumed,future in [('pending',3,0,896234890),('pending',2,0,896234890),
                                       ('after B2 illustration',3,896234890,0),('after B2 illustration',2,896234890,0)]:
        free=[f[0],f[1]-consumed]
        pad=[512000000+k*5858*(b-1) for b in units]
        cap=[(free[i]-pad[i]-i*future-(30-i*15)*10**9)//(5845*k) for i in range(2)]
        lo,hi=max(0,N-cap[1]),min(N,cap[0])
        target=min(hi,max(lo,(N+cap[0]-cap[1])//2))
        print(label,'copies',k,'cap',cap,'interval',lo,hi,'target',target,'prefix radius',gap,
              'both prefix endpoints in interval',lo<=target-2*gap and target+2*gap<=hi)
        low=[free[i]-pad[i]-future*i-(rows+gap)*5845*k for i,rows in enumerate((target,N-target))]
        print('conditional lower',low,'compare with 30/20 GB incl B2 headroom','inodes above floor',k*5858)
    print('08 fresh after accepted pair and B2',45*10**9+1024000000+5858*sum(b-1 for b in units)+5845*N)
    print('B3 raw 3 copies',3*N*2933,'4096 rounding only',3*((N*2933+4095)//4096)*4096)
    for src in list((V/'bridge').glob('*.py')):
        match('bridge '+src.name,h(D/'bridge'/src.name),h(src))
    for name in ('b3','b12','storage','stream','receive'):
        p=Path('cl1306_keyan10/dense')/(name+'.py')
        src=(T if name=='receive' else V/'B1_r2/package')/p
        match(name,h(D/p),h(src))
    match('actions',h(D/'shared_actions.py'),h(V/'B1_r2/package/entry/shared_actions.py'))
    match('merged reader',h(D/'review/main_candidate_CL1309.py'),read(T/'cl1309_keyan10/k31/r2/DENSE_MERGED.sha256').split()[0])
    for p in sorted(D.rglob('*.py')):
        source=read(p)
        ast.parse(source,filename=str(p))
        print('parsed',p.relative_to(D),h(p),'expected parseable PC syntax only')
    print('End of static evidence. No candidate import, runtime, new test or acceptance claim.')
main()
