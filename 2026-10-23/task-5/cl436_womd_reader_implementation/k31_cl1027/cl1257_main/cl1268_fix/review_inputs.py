"""Assemble the two E-9 REVIEW inputs solely from local administrative receipts."""
from pathlib import Path
import json,hashlib,re,sys
OUT=Path(__file__).resolve().parent
D=OUT.parent
def sha(b):return hashlib.sha256(b).hexdigest()
def ident(x):return sha(json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False).encode('utf8'))
def digest(p):return sha(p.read_bytes())
def need(ok,msg):
    if not ok:raise ValueError(msg)
def inventory():
    cfg=json.loads(Path('cl436_womd_reader_implementation/k31_cl1027/cl1114_h/records/run03_DenseTNT/DenseTNT.json').read_bytes())
    pins=dict(cfg['code'])
    for name in ['DenseTNT','NDPNet']:
        src=D.parent/'cl1114_h/records'/('run03_'+name)
        c=json.loads((src/(name+'.json')).read_bytes())
        need(c['code']==cfg['code'],'prior candidates disagree')
        for f,k in [('native','roster'),('features','features_sha'),('cache','cache_sha')]:
            pins[c[f]]=c[k]
        for b in c['ledgers'].values():
            pins[b['receipt']]=b['receipt_sha']
            pins[b['sql']]=json.loads(Path(b['receipt']).read_bytes())['prediction_sha256']
    pins.update({"cl436_womd_reader_implementation/k31_cl1027/cl1257_main/check_pc_r2.py":"016ac19e61b42d453c81eeeb2485e005ffc14149d56681579a3dc5996dd84898","cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_r2.py":"d2c54015b28dd03f6670c0a2b09a3f5e4252e1d58626c69e2314b170be37a613","cl436_womd_reader_implementation/k31_cl1027/cl1257_main/primitives.py":"dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb","cl436_womd_reader_implementation/k31_cl1027/cl1257_main/r9_input.py":"f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1","cl436_womd_reader_implementation/k31_cl1027/cl1257_main/train_refs.json":"6bded4adb96276c17adfe82783b4007253efda4cb0ecec0df2b25c3ce51ed706","cl436_womd_reader_implementation/k31_cl1027/cl1114_h/records/run03_DenseTNT/DenseTNT.json":"9ca052758b6c10cec012b075377b5ee28adf02043631f5bff51c5df3a942ba19","cl436_womd_reader_implementation/k31_cl1027/cl1114_h/records/run03_NDPNet/NDPNet.json":"8dedb5f1031507505a6e579b37c2f34a550693d95545ff37dccfa35746bdabc9","cl436_womd_reader_implementation/k31_cl1027/cl1257_main/records/pc_r2.txt":"fa043f8cf2495e1a6baccf4f0aea7fa62b547b3323c64db22fd30d63037d7d0e"})
    for f,pin in pins.items():
        if not f.startswith('cl436_womd_reader_implementation/') and not Path(f).is_absolute():
            print('Later only, archived identity, no access or deployment',f,pin)
            continue
        path=Path(f).resolve()
        need(Path('cl436_womd_reader_implementation').resolve() in path.parents,'scope')
        obs=digest(path)
        print('PC',path,pin,obs)
        need(obs==pin,'PC identity')
    print('PC complete including prior code digests. The policy CL162 libraries are deferred.')
def draft(name,receipt):
    base=Path('cl436_womd_reader_implementation/k31_cl1027/cl1157_arrival/records')
    paths={Path(k).name:(k,v) for k,v in [line.split('\t')[2:] for line in (D/'inventory_r2.tsv').read_text().splitlines()]}
    # windows.jsonl and WINDOWS.jsonl are distinct, keyed by case.
    native,cache,features=[paths[x] for x in ('windows.jsonl','WINDOWS.jsonl','k31_a.jsonl')]
    code=json.loads(Path('cl436_womd_reader_implementation/k31_cl1027/cl1114_h/records/run03_DenseTNT/DenseTNT.json').read_bytes())['code']
    del code['cl436_womd_reader_implementation/k31_cl1027/cl1114_h/candidate/main_r3.py']
    for f in ('main_candidate_r2.py','primitives.py','r9_input.py'):
        code['cl436_womd_reader_implementation/k31_cl1027/cl1257_main/'+f]=digest(D/f)
    raw=receipt.read_bytes()
    need(name=='NDPNet' and sha(raw)=='38e1b1d8ffcd00e4ae464cbd43b3add11ea6322a7333721dc753eb087dae4739','CL1268 parent')
    lines=raw.splitlines(keepends=True)
    log=[v.decode('utf8').rstrip('\r\n') for v in lines]
    evidence=dict(parent=receipt.as_posix(),parent_sha256=sha(raw),
                  ranges='zero-based bytes [begin,end), one-based lines inclusive',
                  kind='Reader A1-A5 seed excerpt, distinct from upstream producer readback',seeds={})
    blocks={}
    old_path=D/'NDPNet_E9_REVIEW.json'
    need(digest(old_path)=='59c2c623672813821629b598a6f37b75b2f764a9a90b7a0c19b796b727bc753a','prior review')
    old=json.loads(old_path.read_bytes())
    bound={}
    times=[]
    for seed in (20261006,20261007,20261008):
        ix=log.index(f'BEGIN {name} {seed}')
        end=log.index(f'SEED_EXIT {name} {seed} 0',ix)
        section=log[ix:end]
        def only(key):
            val,=[s for s in section if s.startswith(key)]
            return val
        line=only('order_sha ').split()
        ft=only('S0_F0_sha ').split()
        row=only('PASS '+name+' ').split()
        times.append([float(row[row.index(k)+1]) for k in ('wall_s','cpu_s','rss_KiB')])
        print(name,seed,'wall_s CPU_s peak_KiB',*times[-1])
        if name=='DenseTNT':
            manifest=f'densetnt_{seed}_manifest.json'
            file=f'densetnt_{seed}_first30.bin'
            readback=digest(base/(str(seed)+'.txt'))
        else:
            manifest=f'ndpnet_{seed}.manifest.json'
            file=f'ndpnet_{seed}.bin'
            need(log.count(log[ix])==log.count(log[end])==1 and row[3]=='A1-A5','unique seed block')
            begin=sum(map(len,lines[:ix]))
            block=b''.join(lines[ix:end+1])
            stop=begin+len(block)
            need(block==raw[begin:stop],'byte range')
            readback=sha(block)
            filename=f'NDPNet_{seed}_SEED_EXCERPT.txt'
            blocks[filename]=block
            evidence['seeds'][str(seed)]=dict(file=filename,bytes=[begin,stop],lines=[ix+1,end+1],
                                              sha256=readback)
        payload=paths[file][1]
        ck=ft[3]
        if bound:need((folds,order)==(line[3],line[1]),'seed order')
        folds,order=line[3],line[1]
        bound[str(seed)]=dict(payload=payload,file=paths[file][0],manifest=manifest,
            manifest_sha=paths[manifest][1],readback_sha=readback,checkpoint=ck,
            accepted=ident([name,seed,payload,ck,readback]),S0_F0_sha=ft[1])
    print(name,'summed seconds wall CPU and hours CPU',sum(x[0] for x in times),sum(x[1] for x in times),sum(x[1] for x in times)/3600)
    cfg=dict(model=name,scope='E9',native=native[0],roster=native[1],cache=cache[0],cache_sha=cache[1],
        features=features[0],features_sha=features[1],code=code,train_sha=digest(D/'train_refs.json'),
        folds=folds,order_sha=order,ledgers=bound,source=None,clearance=None,positive_control=None,
        plant=None,scientific_approval=None,review_only=True)
    changed=[]
    for seed,b in bound.items():
        prior=old['ledgers'][seed]
        need(prior['readback_sha']==sha(raw) and
             prior['accepted']==ident([name,int(seed),b['payload'],b['checkpoint'],sha(raw)]),'original link')
        changes={}
        for key in ['readback_sha','accepted']:
            need(prior[key]!=b[key],'unchanged '+key)
            changes[key]=[prior[key],b[key]]
            prior[key]=b[key]
            changed.append('ledgers.'+seed+'.'+key)
        evidence['seeds'][seed]['old_new']=changes
    need(cfg==old and len(set(b['readback_sha'] for b in bound.values()))==3,'unrelated change')
    for filename,block in blocks.items():
        with (OUT/filename).open('xb') as f:f.write(block)
        need(digest(OUT/filename)==sha(block),'excerpt on disk')
    with (OUT/'SEED_EXCERPTS.json').open('x',encoding='utf8') as f:
        json.dump(evidence,f,indent=2)
    print('CHANGED ONLY',changed)
    out=OUT/(name+'_E9_REVIEW.json')
    with out.open('x',encoding='utf8') as f:json.dump(cfg,f,indent=2,sort_keys=True)
    print('REVIEW ONLY',out,digest(out))
if __name__=='__main__':
    draft('NDPNet',Path('cl131_post_seed2_tools/phase_b/ssh_log/9375_10.4.42.241/stdout.txt'))
