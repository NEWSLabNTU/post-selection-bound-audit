"""Historical NDPNet identity joins. PC receipts and source text only.
No live checks, study files, model weights, table contents or admission decisions.
Run from T5 with python -IB. Write the fixed crosswalk once, never update a reader.
"""
from pathlib import Path
import csv, hashlib, json, sys

O = Path(__file__).resolve().parent
T5 = O.parents[1]
B = T5/'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger'
X = B/'cl1169_export'
T = O.parent/'cl1148_ctrain'
R = Path('cl436_womd_reader_implementation/k31_cl1027')
F = T5/R/'cl1257_main/cl1268_fix'
M = T5/R/'cl1330_ndp/tree'/R/'cl1257_main'
L = T5/'cl131_post_seed2_tools/phase_b/ssh_log'
SEEDS = ('20261006','20261007','20261008')
pins = {}

def digest(b):
    return hashlib.sha256(b).hexdigest()

def receipt(path, pin):
    assert path.resolve(strict=True)==path and path.is_file()
    b = path.read_bytes()
    assert digest(b)==pin, path.name
    pins[path.relative_to(T5).as_posix()] = pin
    return b

def ssh(n, pin):
    base = L/f'{n}_10.4.42.241'
    meta = json.loads((base/'meta.json').read_bytes())
    assert meta['n']==n and meta['host']=='10.4.42.241' and meta['rc']==0
    assert meta['stdout_sha256']==pin
    return receipt(base/'stdout.txt',pin)

def rows(raw, key='seed'):
    table = list(csv.DictReader(raw.decode('utf-8-sig').splitlines(), delimiter='\t'))
    out = {r[key]:r for r in table}
    assert len(out)==len(table)
    return out

def build():
    facts = rows(receipt(B/'cl1118_inputs/FACTS.tsv','88cd925ccdd2c589bc7f17886fb1e9f2d3c141fcd29f6f3d66820cc6f5d7b579'))
    exp = rows(receipt(X/'EXPORT.tsv','77eb6e538fb24f039b845b654de70d13232cc26d1c82db44db7ad808e7b0c41a'))
    arr = rows(receipt(X/'ARRIVAL.tsv','04c7e7feff5c7ec684df786a1337a390a304ecfe867dc45c77433695a2ffc41b'),'file')
    landed = json.loads(receipt(X/'LANDED_CL1169.json','72656ee18b4c838f659a2503f18e63404c3bb43438dbd284002e74d8d19f83a7'))
    assert landed['verified'] is True and landed['model']=='ndpnet' and len(landed['files'])==3
    assert len(arr)==6
    prior = json.loads(receipt(O/'s5_source_pins.json','3434af1b7fb0572edf21a7d8cb5d95fbe7ad44f2c9559b52953ee400e2325e36'))
    refs = json.loads(receipt(M/'ledger_refs.json','72067554dda46fca45625872b91c761dcf399e37d20e67a5aa64aef33ac21776'))
    review = json.loads(receipt(F/'NDPNet_E9_REVIEW.json','fa9f3a3f27c6dfcd21fd6685244194d33a557f41bd7c95e9be6835c0b0a260a3'))
    excerpts = json.loads(receipt(F/'SEED_EXCERPTS.json','f94cacb8dbb4791ba69ef9f86a55e20ba7f3e66f2210f6e511c5aa7f1ae5c2f6'))
    source = ssh(9375,'38e1b1d8ffcd00e4ae464cbd43b3add11ea6322a7333721dc753eb087dae4739')
    assert prior['ledgers']==refs and set(refs)==set(facts)==set(exp)==set(SEEDS)
    training = json.loads(receipt(M/'train_refs.json','6bded4adb96276c17adfe82783b4007253efda4cb0ecec0df2b25c3ce51ed706'))
    receipt(T5/R/'cl1194_ctrain/INPUTS_TRAIN_CL1194_r3.md',training['signed'])
    library = receipt(T/'code/ctrain_lib.py','652321ca8b28c704efa1c0727c11e5cffae1ef08a19c9f9864ca0ef3d1472129').decode()
    receipt(T/'code/build_table.py','82d910bb632a093a83440454d69e32e4cc6059a0f74e76ca2f21f46d45b7cbd2')
    inventory = receipt(T/'final/TABLE_DIGESTS_01.txt','674fc0c1ee5e0ebdfd77f055a8e56f04be7253f8a651421fa979a7829e08cbe7').decode().splitlines()[1:19]
    report = receipt(O.parent/'n0_entry/records/cl1148_collect_01','fe3095a87c84708de70ff88c52092cf266e15825c79c22b3f25a3a39384174a2').decode().splitlines()
    delivery = ssh(8358,'94b7981f496bfb1ccc8e175982ab3f6db4bf6566bc8f0d09c0c37fadeeb06c02').decode().splitlines()
    arrival = ssh(8443,'b0ed5d2d2e84da5ae85284042f201c2b02963016cada3d67bb01977cd6764bd1').decode().splitlines()
    marker = training['marker']
    assert any(z.endswith(f" FINAL {training['root']}LANDED_CL1192.json {marker} files 18") for z in delivery)
    assert f'SHA256 LANDED_CL1192.json expected {marker} observed {marker}' in arrival
    result = {}
    for seed in SEEDS:
        orig, artifact, ledger = facts[seed],exp[seed],refs[seed]
        assert orig['path_agrees']=='True' and orig['exit'] in ('0','EXIT 0')
        assert orig['marker'].startswith(f'NDP{seed[-2:]}_FORMAL_READBACK_COMPLETE')
        assert orig['database']==artifact['original_db'] and orig['sha256']==artifact['db_sha256']
        assert orig['receipt_sha256']==artifact['receipt_sha256']
        assert orig['rows']==artifact['rows']=='3299254' and artifact['windows']=='5858'
        assert artifact['row_bytes']=='2933' and artifact['bytes']=='9676711982'
        checkpoint = orig['checkpoint_sha256']
        assert checkpoint==ledger['checkpoint']
        weight, = [v for v in library.splitlines() if f"('ndpnet', {seed}):" in v]
        assert f"/{seed}/epoch32.ckpt', '{checkpoint}'" in weight
        local, = [row for row in landed['files'] if row['seed']==int(seed)]
        for field,size,key in (('file','bytes','sha256'),('manifest','manifest_bytes','manifest_sha256')):
            name = artifact[field]
            assert local[field]==name and local[size]==int(artifact[size]) and local[key]==artifact[key]
            row = arr[name]
            assert row['bytes']==row['transferred']==artifact[size]
            assert row['expected']==row['observed']==artifact[key]
        assert artifact['sha256']==ledger['payload'] and artifact['manifest']==ledger['manifest']
        assert artifact['manifest_sha256']==ledger['manifest_sha']
        assert review['ledgers'][seed]==dict(ledger,file=prior['derived_241']+artifact['file'])
        excerpt = excerpts['seeds'][seed]
        i,j = excerpt['bytes']
        a,b = excerpt['lines']
        assert excerpt['file']==f'NDPNet_{seed}_SEED_EXCERPT.txt'
        assert ledger['readback_sha']==excerpt['sha256']!=digest(source)
        segment = receipt(F/excerpt['file'],ledger['readback_sha'])
        assert segment==source[i:j]==b''.join(source.splitlines(True)[a-1:b])
        assert f'PASS NDPNet {seed} A1-A5 + S0/F0 ' in segment.decode()
        assert f"SEED_EXIT NDPNet {seed} 0" in segment.decode().splitlines()
        assert f"S0_F0_sha {ledger['S0_F0_sha']} checkpoint {checkpoint}" in segment.decode()
        inputs = ['NDPNet',int(seed),ledger['payload'],checkpoint,ledger['readback_sha']]
        assert digest(json.dumps(inputs,sort_keys=True,allow_nan=False).encode())==ledger['accepted']
        files = {}
        for name in (f'C_TRAIN_ndpnet_{seed}.npz',f'C_TRAIN_ndpnet_{seed}_META.json',f'RECORDS_ndpnet_{seed}.npz'):
            h = training['files'][name]
            assert f'{h}  {name}' in inventory and f'{h}  {name}' in report
            sent, = [z for z in delivery if f' LAND {name} ' in z and z.endswith(f' {h} COPIED')]
            assert any(z.endswith(f' CHECK {name} {h} OK') for z in delivery)
            match = f'SHA256 {name} expected {h} observed {h}'
            assert arrival.count(match)==1
            files[name] = dict(sha256=h,bytes=int(sent.split()[-3]),line8358=delivery.index(sent)+1,line8443=arrival.index(match)+1)
        idx = report.index(f'TABLE ndpnet {seed} records 36854 selected 36854 used 31736')
        tag,*counts = report[idx+1].split()
        assert tag=='PER_STRATUM' and len(counts)==10 and sum(map(int,counts))==31736
        assert f'RECOMPUTE ndpnet {seed} cuts PASS values PASS records 31736' in report
        result[seed] = dict(producer243={k:orig[k] for k in ('database','sha256','receipt_sha256','readback_sha256','checkpoint_sha256','source_ssh')},
            historical_241=ledger,lines9375=[a,b],calibration_files=files,
            counts_evidence_only=dict(lines=[idx+1,idx+2],selected=36854,used=31736,per_stratum=list(map(int,counts))),
            runtime_training_status=None,training_profile_reference=None,environment_signoff=None)
    return dict(scope='Historical PC receipts only. No reader admission, signatures or runtime inputs.',
        model='NDPNet',sources=pins,by_seed=result,ledger_root=prior['derived_241'],
        calibration_root=training['root'],landed_marker_sha=marker,
        binding_required={'META':['model=ndpnet','seed','weight_sha256=checkpoint','records_sha256','table_sha256','per_stratum[10]'],
          'NPZ':['cuts','values'],'support':'only matching META.per_stratum, never receipt counts',
          '12b':'separate accepted aggregate or explicit pending','S5':'no control disposition inferred'})
if __name__=='__main__':
    if not (__debug__ and sys.flags.isolated and sys.dont_write_bytecode and Path.cwd()==T5):
        raise SystemExit('run from T5 under -IB')
    data = json.dumps(build(),sort_keys=True,indent=2,allow_nan=False).encode()+b'\n'
    target = O/'T1_SOURCE_MATCH.json'
    with target.open('xb') as handle:
        assert handle.write(data)==len(data)
    assert target.read_bytes()==data
    print(target,digest(data))
