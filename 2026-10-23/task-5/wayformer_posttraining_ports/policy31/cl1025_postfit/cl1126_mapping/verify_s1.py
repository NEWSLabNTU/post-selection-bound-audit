"""CL1127. PC only. No new SSH is executed by this file."""
from step0_r2 import H,T,O,D,C,check,bound,archive,sha,io,sys,json,base64,re
import csv,zlib
R=H/'records'
AB=T/'cl999_heldout_protected_build_prep/exec_build/cl1120_export'
S=T/'cl1127_supp_cl1126_m2_revised/SUPP01_CL1126_M2_REVISED.md'
BASE='/mnt/disk1/thsxw/cl447_wayformer_h5/h5/'
INDEX='/mnt/disk1/thsxw/cl417_exposure/p1/SAMPLE_PROVENANCE_INDEX.tsv.gz'
PIN='ae1376b9022b8fb16c5f88a0a1a6e1bc9bef09f926b114e8478128ac379a26f1'
SH='cf636edea4f1b2a1ab4f8ffc189d6cb9e12aaa4dc3affba79c4e4f27fb644a8d'
def put(name,b):
    p=H/name
    with p.open('xb') as f:f.write(b)
    check(name,sha(p.read_bytes()),sha(b))
def same(got,want):
    return bool(re.fullmatch('[a-f0-9]{64}',got)) and got==want
def diff(a,b):
    return sorted(a-b),sorted(b-a)
def parse(line):
    key,rec=line.split(b'\t')
    pair=json.loads(key)
    if not isinstance(pair,list) or len(pair)!=2 or not all(type(v)==str and v for v in pair) or not re.fullmatch(rb'[A-Za-z0-9_.-]+',rec):raise ValueError('M3')
    return pair[0],pair[1],rec.decode('ascii')
def eligible(a,b):return a and b
def controls():
    keys={'k1','k2'}
    for name,got,want in [('M1/M2c exact',diff(keys,keys),([],[])),('M1/M2c missing',diff({'k2'},keys),([],['k1'])),('M2c extra',diff(keys|{'k3'},keys),(['k3'],[])),('E1 replace',diff({'rec1','rec3'},{'rec1','rec2'}),(['rec3'],['rec2'])),('E3 both',eligible(True,True),True),('E3 one false',eligible(False,True),False)]:
        check(name,got,want)
    for k in ('M2a list','M2b provenance'):
        check(k+' valid',same('a'*64,'a'*64),True)
        check(k+' one bit',same('a'*63+'b','a'*64),False)
    row=b'["r","k"]\trec'
    check('M3 valid',parse(row),('r','k','rec'))
    try:parse(row+b'\textra')
    except ValueError:check('M3 third column','rejected','rejected')
    else:raise ValueError('M3 extra')
def source():
    for path,d in [(S,'dbd36fdd7f956af46d38299f9c2844c2bb7077fb977aa5d389facaee3dcf4155'),(next(D.glob('DISPATCH*r2.md')),'1d65eea3d34cafa2a5a8f9dc713d19ac3d6777e165694f6b16269b2adc841b74')]:
        bound(path,d)
        receipt=(path.parent/('CLAIMS_'+path.stem+'.txt')).read_text(encoding='utf8').splitlines()
        check('receipt',(receipt[1].split()[-1],receipt[-1]),(d,'RESULT: PASS'))
    bound(H/'REPORT_CL1126_E1_STEP0_STOP_r2.md','cca5dd29852ec65cc2291aa3a726fa54e7458ad79bf48b1c57be64f4f89197ff')
    rows=list(csv.DictReader(io.StringIO(bound(R/'root_evidence.tsv','accf148002a73f5b25777d88549b68401a2951cd73f1faa58841e57aa3b13c9b').decode()),delimiter='\t'))
    pins={r['root']:r for r in rows}
    check('roots',(len(pins),len(rows)),(20,20))
    sh=bound(H/'read243_s1.sh',SH).decode()
    check('quotes',sh.count("'"),2)
    body=sh.split("'")[1]
    compile(body,'read243_s1.sh','exec')
    check('paths and pins',json.loads(body.split('roots=',1)[1].split('\nbase=',1)[0])=={k:v['provenance'] for k,v in pins.items()},True)
    check('index',INDEX in sh and PIN in sh and BASE in sh,True)
    for k,v in pins.items():check(k+' M2a',same(v['cl447_list'],v['f20_list']),True)
    return pins
def pre(pins):
    controls()
    with archive(C/'raw/watch_v3g_v7/state_20261123T085751.b64','222a9bd2b92f3f2ce780292de1578f9f8efd5b4b0b4bf75c49e534e9407ae6e7') as poll,archive(C/'records/watch_v8/fetch_0020_20261123T085751.txt','6334928cda55d1cba70afceff7d9079cfbdbb682245bf5b0f9b7f6b63dfe4351') as fetched:
        for k,v in pins.items():
            rel=v['relative_path']
            src=v['receipt_source']
            raw=(C/src/rel).read_bytes() if src=='code/versions/runtime' else {'poll':poll,'fetched':fetched}[src].extractfile('runtime/'+rel).read()
            check('receipt '+k,sha(raw),v['receipt_sha'])
            j=json.loads(raw)
            check('same CL447 product '+k,(j['status'],j['output_root'],j['file_sha256']['file_list.pkl'],j['file_sha256']['provenance.jsonl']),('PASS',BASE+k,v['cl447_list'],v['provenance']))
            x=j['xcheck']
            check('R5 '+k,(x['ok'],x['keys']['equal'],x['keys']['same_order'],x['keys']['trainorder_equal_autobot'],x['provenance']['pair_differences']),(True,True,True,True,0))
    print('PRE PASS')
def post(pins,num):
    log=T/'cl131_post_seed2_tools/phase_b/ssh_log'/(num+'_10.4.42.243')
    meta=json.loads((log/'meta.json').read_bytes())
    print('SSH',num,meta['start'],meta['end'])
    check('host rc',(meta['host'],meta['rc']),('10.4.42.243',0))
    check('request',meta['request_sha256'],SH)
    check('request LF',sha((log/'request.txt').read_bytes().replace(b'\r\n',b'\n')),SH)
    check('stderr',len((log/'stderr.txt').read_bytes()),0)
    raw=bound(log/'stdout.txt',meta['stdout_sha256'])
    lines=raw.splitlines()
    check('end',lines[-1],b'END')
    head=[s.decode() for s in lines[:-2]]
    for l in head:print(l)
    check('priority',head[0].endswith('nice 19'),True)
    dig={};counts={}
    for s in head:
        a=s.split()
        if a[0]=='DIGEST':dig[a[1]]=a[3:]
        if a[0]=='GROUPS':counts[a[1]]=int(a[2])
        if a[0]=='COUNTS':direct,via=map(int,a[1:])
    check('digest rows',len(dig),len(pins)+int(via>0))
    if via:check('conditional P1',dig[INDEX],[PIN,PIN])
    for root,p in pins.items():
        pin,obs=dig[BASE+root+'/provenance.jsonl']
        check(root+' M2b',(pin,same(obs,p['provenance'])),(p['provenance'],True))
    tag,n,size,h=head[-1].split()
    name,b64=lines[-2].split()
    data=zlib.decompress(base64.b64decode(b64,validate=True))
    check('projection',(tag,name,int(n),len(data),sha(data),direct+via),('MAP',b'BLOB',705832,int(size),h,705832))
    bound(O/'inputs.py','4dd4380f15ad23ceb16ca1529d38edcd1805198769d04cffbead9117d4a9b61d')
    sys.path.insert(0,str(O))
    from inputs import read
    _,buf=read(142) # local PC 2829 decoder, no SSH
    check('f20 manifest',sha(buf[8]),json.loads(buf[7])['files']['manifest']['sha256'])
    expected={r:set() for r in pins}
    for ln in io.BytesIO(buf[8]):
        a=json.loads(ln)
        expected[a['root_id']].add(a['record_key'])
    check('f20 distinct',sum(map(len,expected.values())),705832)
    observed={k:set() for k in pins};roster=set()
    for i,line in enumerate(io.BytesIO(data),1):
        if not line.endswith(b'\n'):raise ValueError('LF')
        root,k,rec=parse(line[:-1])
        if k in observed[root]:raise ValueError('duplicate member')
        observed[root].add(k);roster.add(rec)
    check('M3 valid two-column rows',i,705832)
    rows=[]
    for root,p in pins.items():
        extra,missing=diff(observed[root],expected[root])
        check(root+' M2c provenance-only f20-only count',(len(extra),len(missing),len(observed[root])),(0,0,counts[root]))
        rows.append([root,p['receipt_sha'],p['cl447_h5'],p['f20_lzf'],p['cl447_list'],p['f20_list'],p['provenance'],dig[BASE+root+'/provenance.jsonl'][1],str(len(observed[root])),str(len(extra)),str(len(missing))])
    check('M1 unique members,duplicates',(sum(map(len,observed.values())),i-sum(map(len,observed.values()))),(705832,0))
    put('records/proof_s1.tsv',('root\tCL447_receipt\tCL447_original_h5\tf20_lzf_h5\tCL447_list\tf20_list\tCL447_provenance\tactual_provenance\tmembers\tprovenance_only\tf20_only\n'+''.join('\t'.join(r)+'\n' for r in rows)).encode())
    put('mapping_s1.tsv',data)
    wf=''.join(x+'\n' for x in sorted(roster)).encode()
    put('wf_recordings_s1.txt',wf)
    m0=bound(AB/'m0_recordings.txt','9a5d78c999de8b7d2bd0a3859653575a3f5473a1f709d9ad826f141c7a255e98').decode('ascii').splitlines()
    check('m0 duplicates',len(m0)-len(set(m0)),0)
    a,b=diff(roster,set(m0))
    print('E1 WF m0',len(roster),len(m0),'WF-only m0-only',len(a),len(b))
    for tag,keys in [('WF-only',a),('m0-only',b)]:
        for key in keys:print(tag,key)
    if a or b:
        print('E3 BLOCKED');return
    e2=bound(O/'records/e2.txt','783026ddfc022b35dc58dd936116f1904b635441eb578ceafa8438965de2d007')
    check('E3 eligible',eligible(not a and not b,e2.splitlines()[-1]==b'E-2 True'),True)
    old=AB.parent/'cl999e'
    ref=bound(old/'REPORT_CL999E.md','dc177f9d7a66749b40a4099a32f3d4fb904a3a4f78696693e7bdaf757c0c1e33').decode()
    with (old/'records/st_e_02.txt').open(encoding='utf-8-sig') as f:
        ctl=[next(f).strip() for _ in range(30)][27:]
    artifacts={}
    for idx,fn in enumerate(['SAFE_HIT_KEYS.json','SAFE_WINDOW_AND_DAY_STATES.json.gz']):
        ln=ctl[idx];digest=ln.split('control sha256 ')[1].split(';')[0]
        check('CL999E '+fn,ln.startswith(fn+':') and digest in ref and 'bytes equal to dev run: yes' in ln and 'dev file digest equals bound: yes' in ln,True)
        artifacts[fn]=digest
    check('dev only',ctl[2],'POSITIVE CONTROL VERDICT: PASS')
    put('E3_dev_reuse_s1.json',(json.dumps(dict(scope='development positive control only, historical digest binding, no rerun',source='CL999E C27-C29',artifacts=artifacts,mapping=h,roster=sha(wf),E2=sha(e2),direct_records=direct,via_P1_scene=via,independent_of_P1=(via==0)),indent=2)+'\n').encode())
    print('E3 DEV DIGESTS BOUND',artifacts)
    print('END')
if __name__=='__main__':
    pins=source()
    if sys.argv[1]=='pre':pre(pins)
    else:post(pins,sys.argv[1])
