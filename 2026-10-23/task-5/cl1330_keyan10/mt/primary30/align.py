"""Bind approved PC administrative metadata only. Does not locate or access any ledger."""
import csv,json,re,hashlib
from pathlib import Path
H=lambda b:hashlib.sha256(b).hexdigest()
HERE=Path(__file__).resolve().parent
T=HERE.parents[2]
E=T/'cl829_mtr_formal_training_entry/exec'
R=E/'cl1330_mt/receive08'
L=T/'cl131_post_seed2_tools/phase_b/ssh_log'
O=E/'cl1259_order_receipts'

def checked(path,h):
    b=path.read_bytes()
    if H(b)!=h:raise ValueError(path.name)
    return b.decode('utf-8-sig')

def prepare():
    if not __debug__:raise RuntimeError()
    m=checked(R/'REVIEW.sha256','8a7dc48c49c44eca4fb11e9b149cc2bac86b77837deae50b5b575521443b4d8c')
    files={p:checked(R/p,h) for h,p in (v.split('  ') for v in m.splitlines())}
    assert len(files)==7
    refs=files['SOURCE.tsv'].splitlines()
    for line in refs:
        h,path=line.split('\t')
        checked(T/path,h)
    print('receive08 review verified',len(files),'members and',len(refs),'outside pins')
    origins=json.loads(files['origins.json'])
    names=['p06','c06','p07','c07','p08','c08']
    for name in names:
        r=origins[name]
        x=checked(L/(str(r['n'])+'_10.4.42.241')/'stdout.txt',r['stdout'])
        v=json.loads(x.splitlines()[1])
        assert v['stage']==name and v['state']=='CLOSED' and v['parent_exit']==0
        assert v['codes']==([0,0] if name[0]=='p' else [0])
        assert v['rows']==36854 and all(v[k]==r[k] for k in ('rows','closed','start','exit_sha','grant'))
        print(name,r['n'],'closure',v['closed'])
    B=checked(E/'cl1311_mtr139_r2/BINDINGS.tsv','9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600')
    who={int(row['seed']):row for row in csv.DictReader(B.splitlines(),delimiter='\t')}
    report=checked(O/'RECEIPTS_CL1259A_r2.md','41ae7c4a0e901d363dafbd0092e7ec552bf04af006c8565baa97374c74cb8b1b')
    pins=dict(re.findall(r'\\((?:original|binding)_[0-9]{3}\.txt) \| ([0-9a-f]{64})',report))
    assert len(pins)==6
    data={}
    for seed,host in zip((20261006,20261007,20261008),('241','139','133')):
        old,bind=[checked(O/name,pins[name]) for name in ['original_'+host+'.txt','binding_'+host+'.txt']]
        lines=old.splitlines()
        arms={}
        for which,filename in [('O','ORDER_VERIFIED.json'),('O_CERT','ORDERCERT_VERIFIED.json')]:
            j,=[j for j,line in enumerate(lines) if line.endswith('  '+filename)]
            verify=lines[j][:64]
            b=lines[j+1]+'\n'
            v=json.loads(b)
            assert H(b.encode())==verify and seed==v['seed'] and who[seed]['epoch']=='40'
            assert who[seed]['checkpoint_sha256']==v['checkpoint_sha256']
            assert v['totals']==dict(windows=5858,actions=148468,actions_equal_to_the_native_input=5858,windows_without_context_object=0)
            assert v['sha256sums_sha256']+'  SHA256SUMS.txt' in bind
            assert set(v['digests'])=={'HEADER.json','READBACK.json','RUN_IDENTITY.json','LEDGER.jsonl'}
            for name,h in v['digests'].items():assert h+'  '+name in lines[j+1:j+15]
            if which=='O_CERT':
                assert arms['O']['verification'] in bind
                for k in ('LEDGER.jsonl','READBACK.json'):assert arms['O']['pins'][k] in bind
            arms[which]=dict(pins=v['digests'],verification=verify,manifest=v['sha256sums_sha256'])
            print(seed,host,which,'matching epoch 40 and 5858/148468 + four pins',verify)
        assert arms['O']['pins']['LEDGER.jsonl']!=arms['O_CERT']['pins']['LEDGER.jsonl']
        data[str(seed)]=dict(training=origins['c'+str(seed)[-2:]]['closed'],epoch=40,
             checkpoint=who[seed]['checkpoint_sha256'],order_metadata_host=host,**arms)
    return dict(seeds=data,counts=[5858,3150786,148468],feed=H(files['origins.json'].encode()),
                proof_scope='administrative identity only',precision_equivalence=None,release=False)

if __name__=='__main__':
    body=(json.dumps(prepare(),sort_keys=True,separators=(',',':'))+'\n').encode()
    path=HERE/'source_index.json'
    with path.open('xb') as f:f.write(body)
    assert path.read_bytes()==body
    print(path.name,H(body),'no source election, no eligibility assertion')
