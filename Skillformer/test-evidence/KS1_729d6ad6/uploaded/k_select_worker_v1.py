"""CPU K worker. Only input store groups and a stored lidar decision are opened.

K gate v6, select v3, math v2, feature definitions and report commit remain
unchanged. No raw DB, exclusion JSON, target group, full timeline or B read.
"""
import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
def require(ok,msg):
    if not ok: raise ValueError(msg)
def pin(p,cap=128<<20):
    path=Path(p['path']);require(path.is_absolute() and path.is_file() and not path.is_symlink() and path.stat().st_size<=cap,'worker pin path/cap differs')
    raw=path.read_bytes();require(len(raw)<=cap and hashlib.sha256(raw).hexdigest()==p['sha256'],'worker pin SHA differs');return raw
def run(spec,spec_sha):
    require(spec['schema']=='skillformer_k_select_action_v1' and spec['job']=='K_SELECT'
        and spec['read_roles']==['D0','A'] and spec['A_future_read'] is False and spec['B_access'] is False,'K role scope differs')
    require(os.environ.get('CUDA_VISIBLE_DEVICES')=='','K must be CPU only')
    require(type(spec['max_seconds']) is int and 1<=spec['max_seconds']<=21600
        and type(spec['max_records']) is int and 0<spec['max_records']<=1000000,'K limits differ')
    started=time.monotonic();deadline=started+spec['max_seconds']
    for name,expected in spec['module_sha256'].items():
        require(Path(name).name==name and hashlib.sha256((HERE/name).read_bytes()).hexdigest()==expected,'module differs')
    # Imports occur only after the complete uploaded module closure is verified.
    from formal_k_boundary_v6 import read_k_controls,k_gate,check_budget
    from formal_k_select_v3 import select_k,feature_functions
    from formal_k_run_v6 import write_candidate,accept_candidate
    from formal_data_load_v5 import authenticated_manifest,_validated_rows
    from formal_data_store_v5 import load_group
    entries={k:(Path(v['path']),v['sha256']) for k,v in spec['controls'].items()}
    extras={k:entries.pop(k) for k in ('preregistration','decision')}
    data,hashes=read_k_controls(entries,extras)
    scope=k_gate(data,hashes,Path(spec['output_dir']))
    request=scope['request'];check=lambda:check_budget(deadline,scope['auth']['expires_at'])
    frozen=__import__('formal_data_boundary_v5').validate_frozen_roles(data,hashes)
    for role in ('D0','A'):
        require(request['data_artifacts'][role]['inputs']['parent_logs']==sorted(p for p,r in frozen.items() if r==role),'K requires complete frozen role')
    decisions=json.loads(pin(spec['stored_A_proxy']))
    require(decisions['schema']=='skillformer_stored_A_lidar_proxy_v1'
        and decisions['input_manifest_sha256']==request['data_artifacts']['A']['inputs']['sha256']
        and decisions['adapter_sha256']==spec['module_sha256']['formal_k_a_filter_integration_v2.py']
        and decisions['filter_sha256']==spec['module_sha256']['formal_a_lidar_filter_v4.py']
        and decisions['A_future_read'] is False,'stored proxy source differs')
    mapping={}
    for row in decisions['rows']:
        key=(row['parent_log'],row['record_id'])
        require(key not in mapping and type(row['eligible']) is bool and type(row['anchor_timestamp_us']) is int,'proxy duplicate/type differs')
        mapping[key]=row
    total=[0];seen=set()
    def parents(role):
        root,manifest=authenticated_manifest(data,hashes,role=role,authorization_key='input_only_K',kind='inputs')
        for e in manifest['parents']:
            check()
            # load_group permits only the fixed INPUT_SPEC filenames; no
            # exclusions read (unlike the old general-purpose _input_group).
            arrays,_=load_group(root/e['directory'],e['files'],'inputs',mmap=False)
            require(len(arrays['record_id'])==e['records'],'input record count differs')
            rows=_validated_rows(arrays,e['parent_log']);total[0]+=len(rows)
            require(total[0]<=spec['max_records'],'K record cap exceeded')
            if role=='A':
                kept=[]
                for row in rows:
                    key=(e['parent_log'],row['record_id']);require(key in mapping,'proxy missing input row')
                    item=mapping[key];seen.add(key)
                    require(item['anchor_timestamp_us']==row['anchor_timestamp_us'],'proxy anchor differs')
                    if item['eligible']:kept.append(row)
                rows=kept
            yield e['parent_log'],rows
        if role=='A':require(seen==set(mapping),'proxy has extra rows')
    functions=feature_functions(request['feature_source'],scope['feature_bytes'])
    result=select_k(parents('D0'),parents('A'),request['feature_source'],check,functions=functions)
    provenance={'stored_proxy_sha256':spec['stored_A_proxy']['sha256'],'A_future_read':False,'exclusions_read':False}
    candidate=write_candidate(scope,result,provenance,deadline)
    completion=accept_candidate(scope,candidate,deadline)
    selection=(Path(spec['output_dir'])/'selection.json').read_bytes()
    require(hashlib.sha256(selection).hexdigest()==completion['selection_sha256'],'selection return SHA differs')
    return {'schema':'skillformer_k_select_worker_report_v1','status':'K_SELECTION_REQUIRES_USER',
        'actual_K_frozen':False,'spec_sha256':spec_sha,'B_access':False,'A_future_read':False,
        'completion':completion,'selection':json.loads(selection),
        'selection_status':result['status'],'elapsed_seconds':time.monotonic()-started}
def main(argv=None):
    p=argparse.ArgumentParser();p.add_argument('--spec',required=True);p.add_argument('--spec-sha256',required=True);a=p.parse_args(argv)
    try:
        raw=pin({'path':a.spec,'sha256':a.spec_sha256},8<<20);spec=json.loads(raw);report=run(spec,a.spec_sha256)
        encoded=(json.dumps(report,sort_keys=True,separators=(',',':'))+'\n').encode()
        require(len(encoded)<=spec['max_output_bytes'],'worker report exceeds cap')
        sys.stdout.buffer.write(encoded);return report['completion']['exit_code']
    except (OSError,ValueError,KeyError,TypeError,ImportError) as exc:
        print(str(exc),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
