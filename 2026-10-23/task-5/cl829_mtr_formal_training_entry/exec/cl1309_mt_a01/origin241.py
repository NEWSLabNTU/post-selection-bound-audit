"""Training-origin reconciliation. The CPU worker owns all file capabilities."""
import csv, io, json, hashlib, re
from collections import Counter
from history import plans, checked, need, HistoryRoot
from projection import project

IDENT='11a159e8ff7cfb1be64f942639c29f665acc766398bf5871e010b2f39ad7dada'
BASE='/home/thsxw/mtr_formal_241'
SEEDS=(20261006,20261007,20261008)
ATTEMPTS=('a0016','a0008','a0004')
MEM=BASE+'/membership_v1'
def tables(bindings,roots,identity):
    pins=[]
    for seed in SEEDS:
        pin,rows=plans(bindings,roots,seed)
        pins.append(pin)
    ids=list(csv.DictReader(io.StringIO(checked(identity,IDENT).decode('utf-8-sig')),delimiter='\t'))
    need(len(ids)==len(set(i['root_id'] for i in ids))==100)
    for x,r in zip(ids,rows):
        rid=x['root_id']
        need(rid==r['root_id'] and re.fullmatch(r'training-[0-9]{5}',rid))
        shard=rid[-5:]
        need(x['identity_candidate_241']==f'/mnt/evo/thsxw/womd_train/converted_v2/{shard}/raw_identity.jsonl')
        need(x['expected_identity_sha256']==r['identity_original_sha_only'])
        need(x['reference_rows']==r['reference_rows'] and x['artifact_mtr']==r['artifact'])
        need(r['train_mtr_241']==f'/home/thsxw/cl722_supp06_20261129/products/{shard}/lzf/0.h5')
    need(sum(int(x['converted']) for x in ids)==48379)
    need(len({p['membership'] for p in pins})==1 and len({p['order'] for p in pins})==3)
    return pins,rows,ids

def config(raw,pin,rows):
    cfg=json.loads(checked(raw,pin['run_config_sha256']))
    f={k:v['value'] for k,v in cfg['fields'].items() if isinstance(v,dict) and 'value' in v}
    m=cfg['mtr']
    s=int(pin['seed'])
    name=f'cl829-mtr-womd-s{s}'
    need(m['dataset']=='womd' and m['purpose']==f['run_phase']=='formal')
    need(f['run_identity']==pin['run_identity']==name+'-'+ATTEMPTS[SEEDS.index(s)])
    need(m['registered_identity']==name and f['seed']==f['data_order_seed']==s)
    need(f['max_epochs']==int(pin['epoch'])==40 and m['anchors']['sha256']==pin['anchors_sha256'])
    need(f['precision']=='32-true' and f['float32_matmul_precision']=='medium')
    need(m['order']['path']==f'{MEM}/order_{s}.jsonl' and m['order']['sha256']==pin['order'])
    # These are configuration references, never alternatives to membership_v1.
    need(f['frozen_h_manifest']['sha256']=='d342e9fe3fa2eb21314a94c07d25034b55eb824a1a3d9fc43ba188dfbf0b9503')
    need(f['frozen_root_record']['sha256']=='4ca9cbf9af16c8299fc2c832bfa124eec6212c54c605ebc29cc30ab76e6de1d4')
    need(len(f['train_roots'])==100)
    for r,c in zip(rows,f['train_roots']):
        need(r['root_id']==c['root_id'] and r['artifact']==c['artifact_sha256'])
        need(c['max_data_num']==c['h_count']==int(r['reference_rows']) and c['starting_frame']==0)
        expect='/mnt/evo/thsxw/mtr_formal_241_evo_20261202/products/'+r['root_id'][-5:]+'/lzf'
        need(c['h5_dir']==c['train_data_path']==expect)
    return cfg

def one_projection(origin,ids):
    # Reservation is external and irrevocable. This object handles one complete batch.
    scenes=set()
    pending={}
    for r in ids:
        rid=r['root_id']
        sha=r['expected_identity_sha256']
        with origin.consume_once(rid,r['identity_candidate_241'],sha) as file:
            pairs=project(file,rid,sha)
        need(len(pairs)==int(r['converted']))
        sdc=dict(pairs)
        need(len(sdc)==len(pairs) and scenes.isdisjoint(sdc))
        scenes.update(sdc)
        pending[rid]=sdc
    need(len(scenes)==48379 and len(pending)==100)
    return pending

def members(raw,pin,rows):
    checked(raw,pin['membership'])
    artifact={x['root_id']:x['artifact'] for x in rows}
    by_record={}
    reference=set()
    physical=set()
    for line in raw.splitlines():
        row=json.loads(line)
        rid=row['root_id']
        name=row['record_key']
        key=(rid,name)
        ref=(rid,row['reference_key'])
        who=(row['scenario_id'],row['center_objects_id'])
        need(row['h5_name']=='0.h5' and artifact[rid]==row['artifact_sha256'])
        need(key not in by_record and ref not in reference and who not in physical)
        need(name and '/' not in name and name not in ('.','..'))
        reference.add(ref)
        physical.add(who)
        by_record[key]=row
    need(len(by_record)==486484)
    return by_record

def reconcile(origin,bindings,roots,identity):
    pins,rows,ids=tables(bindings,roots,identity)
    by_record=members(origin.bound_bytes(MEM+'/membership.jsonl',pins[0]['membership']),pins[0],rows)
    # Compare every order to the full membership keyed by record, independently of train.bind.
    for pin in pins:
        config(origin.configuration(pin['run_identity'],pin['run_config_sha256']),pin,rows)
        path=MEM+'/order_'+pin['seed']+'.jsonl'
        order=checked(origin.bound_bytes(path,pin['order']),pin['order'])
        remaining=set(by_record)
        for line in order.splitlines():
            item=json.loads(line)
            key=item['root_id'],item['record_key']
            need(key in remaining and item==by_record[key])
            remaining.remove(key)
        need(not remaining)
        del order
    sdc=one_projection(origin,ids)
    # Expected ego membership is computed before H5 traversal, independently of its output.
    expected={}
    for key,row in by_record.items():
        rid=key[0]
        scene=row['scenario_id']
        need(scene in sdc[rid])
        if row['center_objects_id']==sdc[rid][scene]:
            need(scene not in expected)
            expected[scene]=key
    remaining=set(by_record)
    seen=set()
    observed={}
    roster=[]
    extra=0
    counts=Counter()
    for r in rows:
        rid=r['root_id']
        path=r['train_mtr_241']
        proof=origin.snapshot_receipt(rid)
        need(proof.path==path and proof.artifact==r['artifact'] and proof.complete==r['complete_sha'])
        # The parent requires external source stability evidence before registration.
        # The worker verifies the bytes on the same descriptor used for member keys.
        need(proof.file_list==r['file_list_sha'] and proof.size>0 and proof.records>0)
        with origin.identity_snapshot(r,proof) as src:
            need(src.mode=='r' and src.filename==path)
            previous=-1
            for addr,name,scene,center in HistoryRoot(src).index_in_link_order():
                need(addr>previous and scene in sdc[rid] and (scene,center) not in seen)
                previous=addr
                seen.add((scene,center))
                key=rid,name
                if key not in by_record:
                    extra+=1
                    continue
                row=by_record[key]
                need(key in remaining and (scene,center)==(row['scenario_id'],row['center_objects_id']))
                remaining.remove(key)
                counts[rid]+=1
                if sdc[rid][scene]==center:
                    need(scene not in observed and expected.get(scene)==key)
                    observed[scene]=key
                    roster.append((rid,scene,center))
        need(counts[rid]==int(r['reference_rows']))
    need(not remaining and sum(counts.values())==486484 and extra==507 and len(seen)==486991)
    need(expected==observed and 0<len(roster)==len(expected)<=48379)
    # Single protected object shared read-only across the three seeds, no caller data export.
    return origin.commit_private_once(sdc,tuple(roster),pins,rows)

class LocalIndex:
    """Reader of the closed origin object, never of raw_identity."""
    def __init__(self,closed,bindings,roots,identity):
        self.pins,_,rows=tables(bindings,roots,identity)
        self.ids={x['root_id']:x for x in rows}
        self.closed=closed
        self.used=set()
    def identity_projection(self,rid,digest):
        need(rid not in self.used and self.ids[rid]['expected_identity_sha256']==digest)
        self.used.add(rid)
        return self.closed.projected_pairs(rid)
    def approved_ego_index(self,pin):
        need(pin in self.pins)
        return self.closed.ordered_keys(pin)
    def expected_ego_count(self,pin):
        need(pin in self.pins)
        return self.closed.count
    def compare_history(self,pin,items):
        from itertools import zip_longest
        with self.approved_ego_index(pin) as expected:
            for pair,key in zip_longest(items,expected):
                need(pair is not None and key is not None and pair[0]==key)
                yield pair
