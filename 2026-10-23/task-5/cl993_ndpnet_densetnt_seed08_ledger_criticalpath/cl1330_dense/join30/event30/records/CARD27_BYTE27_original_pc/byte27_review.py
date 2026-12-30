"""Historical administrative binding and source review. No study modules imported."""
from pathlib import Path
import json,hashlib,re,sys
T=Path.cwd()
D=Path(__file__).parent
R=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
J=R/'cl1330_dense/join30'
E=J/'event30'
K=T/'cl1330_keyan10/t1'
seeds=('20261006','20261007','20261008')
def check(item,v,required=True):
    print(item,'expected',('yes' if required else 'evidenced or leave unverified'),'observed',bool(v),file=out,flush=True)
    if required and not v:raise ValueError(item)
    return bool(v)
def digest(v):
    return bool(type(v) is str and re.fullmatch('[0-9a-f]{64}',v))
def admin(path):
    # Only pre-existing pure administrative precedents. Never re-hash T1 documents.
    return json.loads(path.read_text('utf-8-sig'))
def source(path,h):
    check('code origin '+path.name, path.resolve(strict=True)==path and path.is_relative_to(R) and path.suffix in ('.py','.json') and digest(h))
    raw=path.read_bytes()
    check('original code pin '+path.name,hashlib.sha256(raw).hexdigest()==h)
    return raw.decode('utf8')
def inspect():
    u=admin(E/'permit.json');st=admin(E/'stage241.json');live=admin(E/'start241.json')
    prior=admin(K/'PROVENANCE_T1_r4.json')['bindings']['seeds']
    check('historical attempt and same role',u['attempt']==st['attempt']==live['attempt']=='DenseTNT-CL1330-T1-a01' and st['host']==live['host']=='241')
    check('historical tree and bundle',u['tree']==st['tree'] and u['bundle']==st['bundle'] and st['layout']==live['layout']==u['layout'])
    check('three separate credential sets',set(live['sources'])==set(prior)==set(seeds))
    for seed in seeds:
        item=prior[seed]
        check(seed+' accepted administrative chain',all(digest(item[k]) for k in ('B1','build','ack','intake','anchor','readback')))
        check(seed+' historical full file hash explicit in PC binding',any(digest(item.get(n)) for n in ('payload','stream_sha256','ledger_sha256')),False)
    tree=json.loads(source(J/'FILES.json',u['tree']))
    outer=json.loads(source(J/'outer30_r2.json',u['bundle']))
    w=source(J/'outer30_r2/worker24.py',outer['worker24.py'])
    check('configuration assembled by original worker',"cfg=pair.configuration(approval,p,basis,z,main)" in w and "configuration=ident(cfg)" in w)
    kit=json.loads(source(R/'cl1324_dense/KIT24.json',re.search(r"^KIT='([a-f0-9]{64})'",w,re.M)[1]))
    b3='cl1306_keyan10/dense/b3.py'
    writer=source(R/'cl1323_dense/b3/AB'/b3,kit['code/'+b3])
    check('nonlabel field layout created by authorized writer',"part=z[:5]+b''.join(z[5+960*j:485+960*j] for j in range(6))+z[5765:5813]" in writer and 'short.update(part);r9.update(part)' in writer)
    def file(name):
        paths=[k for k in tree if k==name or k.endswith('/'+name)]
        check('unique bound source '+name,len(paths)==1)
        return source(J/'tree'/paths[0],tree[paths[0]])
    r9=file('r9_input.py')
    row="ROW=np.dtype([('ordinal','<u4'),('top','u1'),('xy','<f8',(6,30,2)),('scores','<f8',6)],align=False)"
    check('fixed nonlabel reader, full payload checked',row in r9 and 'if full:verify_pair(whole.hexdigest(),expected)' in r9)
    a=file('activation24.py');c=file('bridge/controller.py');tr=file('bridge/transfer.py')
    p=file('pair24.py');r=file('bridge/reader.py');ad=file('pair_admin.py')
    check('ledger filenames fixed in seed order',"prefix='densetnt_'+str(s)" in tr and "prefix+'_first30.bin'" in tr and "need(plan['root'] == ROOT)" in c)
    check('original full receipt at restricted source only',"ack = dict(seed=s, payload=h, footer=fh, manifest=mh, index=ix, intake=receipt)" in c and "self.record('ack-sent', s, ack)" in c and "ack=body(ii,I,'ack-sent',s)" in a)
    check('public pins not payload', "ack=ident(ack)" in a and "('channel','ack','ciphertext','drive')" in ad and "index_sha=ix, payload=h" in c)
    check('original B4 and T1 ledger chain', "ledgers=close['ledgers']" in p and "return dict(basis,scope='T1'" in p and "meta['stream_sha256']==g['payload']" in r)
    check('historical configuration is logical identity',digest(live['configuration']) and "configuration=ident(cfg)" in w)
    main=file('main_candidate_CL1318.py');reader=file('reader_r2.py');core=file('cl240_core.py')
    check('historical feature file pin and loaded subset',bool(re.search(r"^FEATURES_SHA='[a-f0-9]{64}'",r,re.M)) and 'x["history"]' in main and "h=x['history']" in r9)
    check('geometry and weighted design computed in memory','design=np.stack([d[view] for d in designs])' in main and 'small.tobytes()' in r and 'large.tobytes()' in r)
    check('fold derives from ordered keys, checked against history','folds=[[m["id"],common.fold_of(m["id"])] for m in ordered]' in main and 'identity(folds)==cfg["folds"]' in main and 'x["fold"]==fold' in main)
    check('tier constants and donor dependence', 'SPEED_CUTS =' in core and 'J0[c] > 0' in core and 'pools=C.donor_pools' in reader and 'j0=np.array([b["E"] for b in bases])' in reader)
    check('donor records contain restricted material','row["donor_indices"]=donors.tolist()' in reader and 'action_ade abstain alignment donor_indices' in main)
    print('All seeds. Program-level nonlabel prediction format and fixed ledger paths exist. Raw payload hash is inside original administrative ACK; PC acceptance pin references the ACK, not the file. No authority here to parse the restricted server journal. No qualifying payload without an independently authenticated item-specific hash available before opening.',file=out)
    print('Raw feature source input has a historical file SHA. Consuming selected fields does not prove entire-file exclusion of labels. Neither a separate feature-matrix file nor a separate ordered fold file or serialized configuration is established by a logical or combined hash. No transfer of target instructions. Exclude donor due to label dependence and mixed storage. No inference about current state.',file=out)
    print('BYTE27 PC eligibility only. No station request issued or prepared for missing items.')
with (D/'records/byte27.txt').open('x',encoding='utf8') as out:
    try:inspect()
    except Exception as ex:
        print('HOLD',type(ex).__name__,file=out)
        print('HOLD',type(ex).__name__,str(ex) if type(ex)==ValueError else '')
        sys.exit(1)