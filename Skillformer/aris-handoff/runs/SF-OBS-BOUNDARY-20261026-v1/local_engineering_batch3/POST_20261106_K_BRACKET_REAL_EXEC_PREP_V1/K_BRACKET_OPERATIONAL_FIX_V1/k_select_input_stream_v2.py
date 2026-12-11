"""K-only v2 per-parent receipt -> manifest -> INPUT_SPEC stream.

The role catalog is the authorized inputs artifact; it is not a fabricated
whole-role store manifest. No exclusions or target file is ever opened.
"""
import hashlib,json,time
from pathlib import Path
def require(ok,msg):
    if not ok:raise ValueError(msg)
def read_pin(pin,cap=8<<20):
    p=Path(pin['path']);require(p.is_absolute() and p.is_file() and not p.is_symlink() and p.stat().st_size<=cap,'catalog/receipt/manifest path/cap differs')
    raw=p.read_bytes();require(len(raw)<=cap and hashlib.sha256(raw).hexdigest()==pin['sha256'],'catalog/receipt/manifest SHA differs');return raw
def iter_parents(data,hashes,*,role,check,counter,max_records):
    from formal_data_boundary_v5 import validate_tools
    from formal_k_boundary_v7 import validate_k_frozen_roles
    from formal_data_store_v5 import read_manifest,load_group,INPUT_SPEC
    from formal_data_load_v5 import _validated_rows,FUTURE_VALIDITY
    request,policy=(json.loads(data[k]) for k in ('request','policy'))
    require(role in {'D0','A'},'K catalog role differs')
    auth=policy.get('input_only_K',{})
    require(auth.get('authorized') is True and auth.get('roles')==['D0','A']
        and auth.get('request_sha256')==hashes['request']
        and auth.get('control_sha256')=={k:hashes[k] for k in ('freeze','parents','contract')},'K catalog not authorized')
    frozen=validate_k_frozen_roles(data,hashes);validate_tools(request,auth)
    artifact=request['data_artifacts'][role]['inputs']
    expected=sorted(p for p,r in frozen.items() if r==role)
    require(artifact['parent_logs']==expected and expected,'K catalog must cover complete frozen role')
    catalog=json.loads(read_pin({k:artifact[k] for k in ('path','sha256')}))
    require(catalog['schema']=='skillformer_k_role_catalog_v1' and catalog['role']==role
        and catalog['contract_id']=='SF-OBS-BOUNDARY-20261026-v1'
        and [e['parent_log'] for e in catalog['parents']]==expected,'K catalog parent coverage differs')
    seen_dirs=set()
    for item in catalog['parents']:
        check();parent=item['parent_log'];receipt=json.loads(read_pin(item['accepted_receipt']))
        require(receipt.get('schema')=='skillformer_parent_engineering_receipt_v2'
            and receipt.get('contract_id')==catalog['contract_id'] and receipt.get('role')==role
            and receipt.get('parent_log')==parent and receipt.get('status')=='ENGINEERING_ACCEPTED'
            and receipt.get('numeric_arrays_read_by_receipt') is False,'K accepted receipt identity differs')
        role_dir=Path(receipt['role_output_dir'])
        require(role_dir.is_absolute() and role_dir.is_dir() and not role_dir.is_symlink()
            and role_dir.name==role and str(role_dir.resolve()) not in seen_dirs,'per-parent role_dir differs')
        seen_dirs.add(str(role_dir.resolve()))
        mp=receipt['manifests']['inputs']
        require(Path(mp['path'])==role_dir/'inputs_manifest.json','receipt manifest path differs')
        manifest=read_manifest(read_pin(mp),'inputs',role,hashes,[parent],request['code_sha256'])
        require(manifest['future_validity']==FUTURE_VALIDITY[role] and len(manifest['parents'])==1
            and manifest['record_count']==receipt['records'],'per-parent manifest provenance/count differs')
        e=manifest['parents'][0];count=e['records']
        require(type(count) is int and count>=0 and counter[0]+count<=max_records,'K total record cap exceeded before arrays')
        group=role_dir/e['directory'];numeric={}
        for row in receipt['numeric_artifacts']:
            key=str(Path(row['path']).resolve());require(key not in numeric,'receipt artifact duplicated');numeric[key]=row
        require(set(e['files'])==set(INPUT_SPEC),'K INPUT_SPEC differs')
        for name,sha in e['files'].items():
            f=group/(name+'.npy');evidence=numeric.get(str(f.resolve()),{})
            require(evidence.get('content_sha256_from_manifest')==sha and f.is_file()
                and not f.is_symlink() and evidence.get('size_bytes')==f.stat().st_size,'input array not bound to receipt')
        arrays,_=load_group(group,e['files'],'inputs',mmap=False)
        require(len(arrays['record_id'])==count,'K manifest/group count differs')
        counter[0]+=count;rows=_validated_rows(arrays,parent);check()
        yield parent,rows
