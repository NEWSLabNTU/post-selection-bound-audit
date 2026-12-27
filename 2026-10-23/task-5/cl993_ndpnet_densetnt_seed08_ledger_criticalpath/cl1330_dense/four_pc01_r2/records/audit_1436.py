"""PC-only administrative audit. No call to any production function or SSH."""
import ast,datetime,hashlib,json,os,re,sys
from pathlib import Path
T=Path.cwd()
M=T/'cl_mainline_operations_20261222'
DOC='DENSE_FOUR_ISSUE_20261222_r3'
P='39d81b837c55532952d9324467adae14c6a81d161bc7e9bbca4097f14406d38e'
Q='baafc251841aed52998e633fd49f2fd025ed2618d518c81d75b525596cb4253d'
ID='DenseTNT-CL1330-T1-a01-four-r3'
def sha(b):return hashlib.sha256(b).hexdigest()
def audit(log):
    def check(k,obs,exp=True):
        print(k,'expected',exp,'observed',obs,file=log,flush=True)
        if obs!=exp:raise ValueError(k)
    def verify(p,h,k):
        b=p.read_bytes()
        check(k,sha(b),h)
        return b
    check('T5',str(T)==r'D:\Codex\2026-10-23\task-5' and bool(sys.flags.isolated) and sys.dont_write_bytecode)
    q=verify(M/('CLAIMS_'+DOC+'.txt'),Q,'claims').decode('utf-8-sig').splitlines()
    check('verdict',q[-1],'RESULT: PASS')
    check('approval_pin',q[1],'draft sha256 after fill: '+P)
    d=verify(M/(DOC+'.md'),P,'dispatch').decode('utf-8-sig')
    refs=re.findall(r'^(C\d{2}) \| (sha|exec) \| T5\\([^|\r\n]+?) \| ([0-9a-f]{64})\r?$',d,re.M)
    check('sequence',[x[0] for x in refs]==['C%02d'%i for i in range(1,51)])
    check('exec',[k for k,kind,_,_ in refs if kind=='exec'],['C26','C27','C28','C40','C45'])
    check('sha',sum(kind=='sha' for _,kind,_,_ in refs),45)
    records={}
    for k,kind,rel,h in refs:
        path=T/rel
        check(k+' path',path.is_relative_to(T) and path.resolve(strict=True)==path and
              ('CHECK | pc | T5\\'+rel) in d and
              f'{k} {kind} {path} expected {h} | observed {h} | MATCH' in q)
        records[k]=verify(path,h,k+' '+kind+' '+rel)
    def t(i):return records['C%02d'%i].decode('utf-8-sig')
    for i in (3,5,24):
        check('PASS C%02d'%i,t(i).splitlines()[-1],'RESULT: PASS')
    owner=json.loads(t(1))['userMessage']
    check('owner',owner['id']=='01a29c64-0b1c-7960-a40a-022ee27b1d02' and
          '批准这一次四组汇总和三条日志核对，这个过程中工程不要出错，不要导致科学问题' in owner['content'][0]['text'] and
          'DENSE_SUPPLEMENT_SCOPE_20261222_r3.md' in owner['content'][0]['text'])
    check('scope',all(x in t(2) for x in ('C_eval','N6','W1','W2','W4','只取','不得')) and '仅原 241 保管岗' in t(23))
    for key,txt in [(25,t(25)),(44,t(44))]:
        names=txt.splitlines()
        check('pins '+str(key),len(names),6 if key==25 else 5)
        for i,line in enumerate(names,key+1):
            h,name=line.split()
            check('package C%02d'%i,sha(records['C%02d'%i])==h and Path(refs[i-1][2]).name==name)
    v=json.loads(t(34));g=json.loads(t(35));o=json.loads(t(48))
    lines=t(33).splitlines()
    a=lines[0].split();b=lines[1].split()
    check('C33 identity',a[:3]==['stage',ID,'custodian_receipt_sha'] and a[4]=='configuration' and
          b[:3]==['order','bytes','15612'] and b[3]=='request' and b[5]=='binding')
    constants={k.targets[0].id:k.value.value for k in ast.parse(t(45)).body
               if isinstance(k,ast.Assign) and isinstance(k.targets[0],ast.Name) and isinstance(k.value,ast.Constant)}
    check('C33-C45',all(x==constants[k] and re.fullmatch('[a-f0-9]{64}',x) for k,x in
          [('RECEIPT',a[3]),('CONFIG',a[5]),('REQUEST',b[4]),('BINDING',b[6])]))
    check('C34-C35',v['configuration']==a[5] and v['reader']==g['reader'] and v['authorization']==g['grant'] and
          sha(records['C34'])==g['prepared']==constants['BIND241'])
    check('C33-C48',o['request_sha256']==b[4] and o['binding']==b[6] and o['bytes']==15612 and
          o['bind241_sha']==g['prepared'] and o['original_pins']==sha(records['C25']))
    check('C07-C11 receipt',all(a[3] in t(i) and '10458' in t(i) for i in (7,11)))
    check('C04 exits',all(x in t(4) for x in ('原 118 交接与实退已验','241 外层退出成功','#10458 唯一终收成功')))
    check('C04 closures','三颗均预约且闭合' in t(4) and '三颗过门' in t(4))
    c=json.loads(t(12))
    for k in ('primary_shape','primary_all_available','supplement_shape','supplement_present','same_read_all',
              'W2_originals_match','all_side_fields_present','three_original_supports_5858'):
        check('C12 '+k,c.get(k) is True)
    check('C09-C10 fingerprint',len(records['C10'])==1939 and sha(records['C10'])==constants['POINTS']
          and constants['POINTS'] in t(9) and 'observed=24' in t(9))
    check('C33 prior no claim','PASS independent render / eight source names / no claim' in t(33))
    target=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense'/ID
    check('unused exact event',os.path.lexists(target),False)
    print('Time',datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),file=log)
    print('PC checks only. No real handoff or claim. Exclusive slot and actual dispatch pending.',file=log)

if __name__=='__main__':
    with Path(__file__).with_suffix('.txt').open('x',encoding='utf8') as log:
        try:audit(log)
        except Exception as ex:
            print('HOLD',type(ex).__name__,file=log)
            raise SystemExit(1)
        print('PASS PC',file=log)
