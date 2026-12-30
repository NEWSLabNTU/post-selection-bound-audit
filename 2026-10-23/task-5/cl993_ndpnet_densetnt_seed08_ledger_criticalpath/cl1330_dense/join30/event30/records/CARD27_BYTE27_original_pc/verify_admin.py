"""Local only. Administrative identity, no research or sealed files."""
import hashlib,json,re,sys
from pathlib import Path
P=Path(__file__).parent
T=Path.cwd()
C=T/'cl_mainline_coord_resume_20261226/takeover'
A=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
S=A/'dense_subset118'
E=A/'cl1330_dense/join30'
WHO='01a2747b-aabd-7103-94aa-b78314d8e14e'
ORDER='PREP_CARDS_AND_NONLABEL_ID_20261227'
def admin(f):return f.read_text(encoding='utf-8-sig')
def sha(raw):return hashlib.sha256(raw).hexdigest()
def test(tag,ok,required=True):
    print(tag,'expected',('match' if required else 'available or gap'),'observed',('match' if ok else ('conflict' if required else 'gap')),file=out,flush=True)
    if required and not ok:raise ValueError(tag)
    return bool(ok)
def load(f,h,tag):
    test(tag+' identity',f.is_relative_to(T) and f.resolve(strict=True)==f)
    b=f.read_bytes()
    test(tag+' pin',sha(b)==h)
    return b.decode('utf-8-sig')
def claim(text,n):
    line=next(i for i in text.splitlines() if i.startswith('C'+n+' | sha | T5\\'))
    f,h=line.split(' | ')[2:]
    return T/f[3:],h
def bound(text,n,known,tag):
    f,h=claim(text,n)
    test(tag+' path',known==f)
    return load(known,h,tag)
def receipt(text,rc,tag):
    test(tag+' receipt',rc.rstrip().endswith('RESULT: PASS') and 'draft sha256 after fill: '+sha(text) in rc)
def main():
    test('existing private account checked before isolated records created',P==E/'event30/records/CARD27_BYTE27_original_pc')
    rc=load(C/('CLAIMS_'+ORDER+'.txt'),'c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22','receipt')
    m=C/(ORDER+'.md')
    receipt(m.read_bytes(),rc,'dispatch')
    doc=load(m,'7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2','dispatch')
    links=re.findall(r'^C(\d+) \| sha \| T5\\([^|]+?) \| ([a-f0-9]{64})\r?$',doc,re.M)
    test('all direct claims',len(links)==19 and len({x[0] for x in links})==19)
    gov={}
    for n,rel,h in links:
        test('C'+n+' bound',('expected '+h+' | observed '+h+' | MATCH') in rc)
        gov[n]=load(T/rel,h,'C'+n)
    for n in ('1937','1997','2004'):
        test('C'+n+' pass',gov[n].rstrip().endswith('RESULT: PASS'))
    u=json.loads(gov['2002'])
    test('owner original message',u['userMessage']=='01a2b7ee-d8da-7fc0-bdd6-6243cd6a45dc')
    test('two grants',all(x in u['raw'] for x in ('同意，代转这次只读清点','同意，限上述字节核对并代转','无历史摘要一律记未核','不读标签或封存内容')))
    people=json.loads(gov['2008'])
    test('original role only',[(v['id'],v['title']) for v in people if v['role']=='denseowner']==[(WHO,'NDPNet and DenseTNT codex')])
    test('other resource role separate',any(v['id']!=WHO and v['role']=='nu118' for v in people))
    test('own transfer recorded', '你接手 NDPNet 和 DenseTNT 训练准备（2）执行线' in admin(P/'records/custody.txt'))
    test('owner CL1307 execution only not extra noise','NDPNet and DenseTNT codex' in admin(T/'cl1307_keyan10/OWNER_NEXT_CL1307.txt'))
    test('coordination and PC only','资源和验收你代批' in gov['13'] and '只做本机工作' in doc and '只给状态及安全受理办法' in doc)
    test('historical only', all('DenseTNT '+s+' | 历史绑定' in gov['1996'] for s in ('06','07','08')))
    test('noise original completion reference','288 片、三总检、双路退出均齐' in gov['2007'])
    orig=S/'DELIVERY_CL1187_118_SUBSET_01M_PACKAGE_20261214.md'
    receipt(orig.read_bytes(),admin(S/('CLAIMS_'+orig.stem+'.txt')),'CL1187 package')
    text=admin(orig)
    disp=bound(text,'01',T/'cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet/DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md','subset order')
    test('reading subset and seed order', 'DenseTNT 0.1 m 读数子集' in disp and '06、07、08' in disp)
    code={}
    for n,name in [('50','subset_job.sh'),('57','run_shard.py'),('80','check_pos.py'),('81','nas_store.py'),('82','total_subset.py')]:
        code[name]=bound(text,n,S/'code'/name,n)
    job=code['subset_job.sh']
    test('reviewed schedule same script',claim(gov['2006'],'088')==claim(text,'50'))
    test('three seeds, each 96 tags', 'for seed in 20261006 20261007 20261008; do for k in $(seq -w 0 95)' in job)
    test('four arms not large curve',all(("'"+a+"'") in code['check_pos.py'] for a in ('N1_0.1','N1b_0.1','N2_0.01','N2_0.1')))
    test('product path rule',all(x in job for x in ('"${tag}_${SID}_a$a"','"$P/$seed"','"$out/$tag"', 'a=0; f=0; m=0','a=$((a + 1))','SHARD_RC $tag rc=$rc')))
    test('successful final names only', 'nas_store.store(keep[a], f"{x[\'final\']}_{a}.sqlite"' in code['run_shard.py'] and 'os.rename(part, final)' in code['nas_store.py'])
    test('historical total reread','s = file_sha(f[' in code['total_subset.py'] and 'set(r[\'stored\']) != set(want)' in code['total_subset.py'])
    prev=A/'cl1315_dense'
    report=bound(gov['2007'],'011',prev/'STATUS_CL1315_DENSE.md','original administrative status')
    prevrc=admin(prev/'CLAIMS_STATUS_CL1315_DENSE.txt')
    receipt((prev/'STATUS_CL1315_DENSE.md').read_bytes(),prevrc,'historical administrative receipt')
    check15=bound(report,'11',prev/'status15.sh','original status projection')
    tool=bound(report,'14',A/'n0_entry/tools/n0_118.py','original wrapper')
    test('118 transport and exclusive record',"ssh('118'" in tool and ".open('xb')" in tool and "raw.replace(b'\\r\\n', b'\\n')" in tool)
    test('same 118 root','cd /home/thsxw/dense_subset118_20261214' in check15 and 'J=/home/thsxw/dense_subset118_20261214;' in job)
    test('original receipt scope',all(t in report for t in ('matched all 288 markers','three clean totals','both lanes exiting zero')))
    obs,h=claim(report,'10')
    test('approved administrative observation',obs==A/'n0_entry/records/cl1315_status01' and 'expected '+h+' | observed '+h+' | MATCH' in prevrc)
    test('projection bounded negative/administrative events',all(z in check15 for z in ('$2=="JOB_START"','$2=="SHARD_RC" && $4!="rc=0"','tail -12','tail -5 job.log |cut -c1-64')))
    # C10 is the original pure admin projection. Job logs, totals and products excluded.
    raw=obs.read_bytes()
    test('pure administrative receipt unchanged',sha(raw)==h)
    items=raw.splitlines()
    hit=[j for j,x in enumerate(items) if re.fullmatch(rb'\s*3 total_20',x)]
    sid=None
    if test('unambiguous marker-count block',len(hit)==1,False):
        segment=items[hit[0]+1:hit[0]+18]
        stops=[j for j,x in enumerate(segment) if b' JOB_END lanes rc 0 0 shards done 288 of 288 seeds read again 3 of 3' in x]
        if test('certified final event with complete known prefix',len(stops)==1 and stops[0]==4,False):
            head=segment[:5]
            t=re.fullmatch(rb'\S+ JOB_START session ([0-9]{8}T[0-9]{6}) pid [0-9]+',head[0])
            ids=[re.match(rb'\S+ SEED_TOTAL (2026100[678]) rc=0 ',l) for l in head[1:4]]
            if test('single full job and no negative shard events',t is not None and all(ids) and {m[1] for m in ids}=={b'20261006',b'20261007',b'20261008'},False):
                sid=t[1].decode('ascii')
    if sid:
        with (P/'records/namespace').open('x',encoding='ascii') as key:key.write(sid)
    print('CARD27 prior close corroborated. Fixed final identities:',bool(sid),file=out)
    print('authorized administrative event trace sufficient:',bool(sid))
    print('ALL DIRECT BINDINGS AND ORDERS MATCH',file=out)
if __name__=='__main__':
    with (P/'records/admin.txt').open('x',encoding='utf8') as out:
        try: main()
        except Exception as ex:
            print('HOLD',type(ex).__name__,file=out)
            print('HOLD',type(ex).__name__,str(ex) if type(ex)==ValueError else '')
            sys.exit(1)
        print('PC governance and CARD27 historic checks complete')