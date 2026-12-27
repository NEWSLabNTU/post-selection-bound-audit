"""W4ID241_1227_01. Single PC administrative comparison. Never hash a study/closed object."""
import datetime,hashlib,json,os,re,sys
from pathlib import Path
T=Path.cwd()
P=T/'cl_mainline_coord_resume_20261226/takeover'
E=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/event30'
K=T/'cl1330_keyan10/t1'
F='W4ID241_DENSE_ORIGINAL_CUSTODY_PC_20261227'
D=Path(__file__).parent
ID='DenseTNT-CL1330-T1-a01'
ME='01a2747b-aabd-7103-94aa-b78314d8e14e'
S=['20261006','20261007','20261008']
def pin(v):
    return bool(isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v))
def run(out):
    def check(key,v):
        print(key,'expected True observed',bool(v),file=out,flush=True)
        if not v:raise ValueError(key)
    def admin(path,fields):
        print('premise / administrative only',path.name,file=out)
        data=json.loads(path.read_text(encoding='utf-8-sig'))
        return {k:data[k] for k in fields}
    def policy(path,h):
        raw=path.read_bytes()
        check('authority '+path.name,hashlib.sha256(raw).hexdigest()==h)
        return raw.decode('utf-8-sig')
    check('account and restricted domain prechecked',D==E/'records' and sys.argv[1:]==['owner-only'])
    claim=policy(P/('CLAIMS_'+F+'.txt'),'3575fbdc843f689f51b9c3452d562061beb61b4819d08e00e5d6ec0662c8089b')
    h='f6367bcf92e477f84e88f068ca933e1ce6bf084b1aef1be9a5c5264f52ce5ebe'
    check('adjacent receipt',claim.rstrip().splitlines()[-1]=='RESULT: PASS' and h in claim)
    dispatch=policy(P/(F+'.md'),h)
    refs={}
    for key,rel,digest in re.findall(r'^C(\d+) \| sha \| T5\\([^|]+?) \| ([a-f0-9]{64})\r?$',dispatch,re.M):
        p=T/rel
        check('administrative reference '+key,p.resolve(strict=True)==p and p.is_relative_to(T) and digest in claim)
        refs[key]=policy(p,digest)
    check('all governing administrative references',set(refs)==set('13 1800 1816 1920 1921 1924 1930 1931 1932 1933 1934 1935 27'.split()))
    check('scope',all(refs[n].rstrip().splitlines()[-1]=='RESULT: PASS' for n in ('1921','1931','1935')))
    x=json.loads(refs['1924'])['raw']
    check('owner', 'DenseTNT 由原保管人核' in x )
    check('original role',json.loads(refs['1933'])['thread']==ME )
    print('Premises: C1924 owner, C1933 custody, C1934/35 prior scope only. C1800 discipline, C27 release. Other dispatch references background; no nested files followed.',file=out)
    issued=admin(K/'ISSUED_T1_r4.json',['context','attempt','pc_custodian','originals','evidence'])
    check('historical custodian',ME in issued['pc_custodian'] and issued['attempt']==ID)
    originals=issued['originals']
    check('joint GO original', originals['issue']=='8b5063be8d4e3309523640059e686b0b142cf38f5d28dd17b9426dbf8c3c7da8')
    check('bind241 original',originals['bind241']=='2f2a49224b4414c6cc1fd9097ed8426dde2299515ee7c95ca07256b35cfb31e3')
    check('administrative provenance',issued['evidence']['provenance']=='5faf4a77303e83228038d006aed3dcd527b43b1e41d611874186cfffb5e1673f')
    v=admin(K/'PROVENANCE_T1_r4.json',['context','bindings','custodian_thread'])
    r=admin(K/'REVIEW_T1_r4.json',['context','layout','endpoints'])
    u=admin(E/'permit.json',['attempt','tree','layout','registrar','reader_sha','provider_code','bundle','provenance','review'])
    g=admin(E/'issue.json',['reader','prepared','grant'])
    b=admin(E/'bind241.json',['reader','configuration','authorization'])
    st=admin(E/'stage241.json',['attempt','code','entry','environment','python_sha','layout','tree','host','bundle','provider_code','reader_sha','registrar'])
    live=admin(E/'start241.json',['attempt','code','entry','environment','layout','configuration','host','provider_code','sources'])
    check('T1 dispatch', ID==u['attempt']==st['attempt']==live['attempt'] and str(st['host'])==str(live['host'])=='241')
    check('review and provenance same order',u['provenance']==issued['evidence']['provenance'] and u['review']==issued['evidence']['review'])
    check('configuration from session and original PC preflight', live['configuration']==b['configuration']=='ac3b9dd9cece469186b69db9de65cc80fccdeea085e8baf12573ebc0e66c2226')
    check('authenticated grant and reader',b['reader']==g['reader']=='78866555db3ed03a274c9d764f8568fbc6a3ae27151df719868270f8ea91d658' and g['prepared']==originals['bind241'] and b['authorization']==g['grant'])
    for key in ('code','entry','environment','layout','provider_code'):
        check('common start/staged '+key,bool(st[key]) and live[key]==st[key])
    for key in ('tree','layout','bundle','provider_code','reader_sha','registrar'):
        check('permit/staged '+key,bool(st[key]) and st[key]==u[key])
    check('original interpreter bound',st['python_sha']=='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')
    check('original reader bound',u['reader_sha']=='520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e')
    check('original registrar bound',u['registrar']=='45f4110fb50b269e19a414a6cfe2342debe140025fec8f2cd94500ee62ab7c03')
    check('seed assignments',set(live['sources'])==set(v['bindings']['seeds'])==set(S))
    for s in S:
        fields_present=[]
        def note(field,obj):
            ok=pin(obj)
            state='pin' if ok else 'record only' if obj else 'gap'
            print(s,field,'expected historical sha or mark as unknown, observed',state,file=out)
            fields_present.append(state)
        note('source commitment',live['sources'][s])
        fields=v['bindings']['seeds'][s]
        for k in ('B1','ack','anchor','build','intake','readback'):
            note(k,fields.get(k))
        print(s, 'source + B1 ack anchor build intake readback', *fields_present)
        print(s,'Historical entry/tree/config/interpreter/ledger lineage. Historical feature/view & fold protocol per original T1 administrative order and prior operator checks. No confirmation of current artifacts.',file=out)
    print('Own historical T1 handoff, original closed and four-issue administrative status only. No reliance on unrelated S5, K6 or results. No separate current identity for numpy, ledger object, feature matrix, folds, speed cuts or donor maps. Missing commitment not inferred.',file=out)
    print('Prohibited and excluded: results, logs, private material, window data, inputs, software trees, other cells. No remote. New verification limited to administrative fields, no protected digest recomputation.',file=out)
    print('Codex local command scope: named governance and administrative reads, names in task folders, own ACL checks, private audit write. No destructive operation, no external or SSH command. Evidence source: original session tool transcript.',file=out)
    print('PC ADMIN DONE',file=out)
if __name__=='__main__':
    with (D/'W4ID241_1227_01.txt').open('x',encoding='utf8') as out:
        try:run(out)
        except Exception as e:
            print('HOLD',type(e).__name__,file=out)
            print('HOLD',type(e).__name__,str(e) if type(e) in (KeyError,ValueError) else 'administrative check')
            sys.exit(1)
        print('PC ADMIN DONE')
