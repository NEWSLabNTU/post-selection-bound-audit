"""Read2 worker: authenticated D1 and aggregate exclusions, never DB or B."""
import argparse
import hashlib
import importlib.util
import json
import sys
import time
from pathlib import Path

WORK='/mnt/disk1/thsxw/skillformer_obs_boundary_v1'


def load(path,expected,name):
    if path.stat().st_size>2<<20 or hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
        raise ValueError('worker module SHA differs')
    spec=importlib.util.spec_from_file_location(name,path);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod


def run(spec,synthetic=False):
    here=Path(__file__).resolve().parent
    a=load(here/'formal_d1_identity_exclusion_adapter_v2.py',spec['module_sha256']['formal_d1_identity_exclusion_adapter_v2.py'],'read2_d1')
    counts=load(here/'formal_exclusion_reason_counts_v3.py',spec['module_sha256']['formal_exclusion_reason_counts_v3.py'],'read2_counts')
    a.require(set(spec)=={'schema','contract_id','mode','parents','d1_action','count_action','module_sha256','max_seconds'}
        and spec['schema']=='skillformer_read2_worker_action_v1' and spec['contract_id']==a.CONTRACT,
        'worker schema differs')
    a.require(type(spec['max_seconds']) is int and 1<=spec['max_seconds']<=21600,'worker time limit differs')
    began=time.monotonic()
    a.require((synthetic and spec['mode']=='SYNTHETIC_LOCAL_ONLY')
        or (not synthetic and spec['mode']=='PRODUCTION'),'worker mode differs')
    parents=spec['parents'];keys={(r['role'],r['parent_log']) for r in parents}
    a.require(0<len(keys)==len(parents)<=512 and all(r['role'] in {'A','D0','V0'} for r in parents), 'worker scope differs')
    d1=spec['d1_action'];cnt=spec['count_action']
    a.require(d1['schema']==a.SPEC_SCHEMA and d1['contract_id']==a.CONTRACT and d1['roles']==['D0','V0']
        and d1['parents']==[r for r in parents if r['role'] in {'D0','V0'}]
        and cnt['parents']==parents and cnt['receipts']==spec['count_action']['receipts'], 'worker D1/count scope differs')
    receipts=a.receipt_map({'accepted_parent_receipts':cnt['receipts']},keys)
    d1receipts=a.receipt_map(d1,{key for key in keys if key[0] in {'D0','V0'}})
    a.require(all(receipts[key]==value for key,value in d1receipts.items()),'worker receipt binding differs')
    for key,pin in receipts.items():
        path=Path(pin['path'])
        if not synthetic:
            a.require(path.parent==here,'receipt must be uploaded within own root')
        receipt,_,_=a.json_entry(pin,4<<20,'receipt',time.monotonic()+30,lf=True)
        root=Path(receipt['role_output_dir'])
        if synthetic:
            a.require('test-evidence' in root.parts,'synthetic files must be retained in test-evidence')
        else:
            a.require(root.is_absolute() and root.is_relative_to(Path(WORK)) and '..' not in root.parts
                and root.resolve().is_relative_to(Path(WORK).resolve()) and not root.is_symlink()
                and 'runtime' not in root.parts and not str(root).startswith(WORK+'/data/h5/'), 'role store outside approved workspace')
    if not synthetic:
        p=Path(d1['d2_report']['path'])
        a.require(p==Path(WORK+'/k_read1_20261102_full_v2/report.json') and d1['d2_report']['sha256']=='c567cc90bff134d6341b33a0eff53719c9286a5e8c02cc44cc028d41279d01a5',
                  'D2 report must be fixed read1 metadata, never a DB')
    normalized=json.loads(a.run(d1,a.limits(d1['limits'])))
    counted=counts.run(cnt)
    by_parent={}
    for row in normalized['rows']:
        key=(row['role'],row['parent_log']);acc=by_parent.setdefault(key,[0,0,{}])
        acc[0 if row['eligible'] else 1]+=1
        if not row['eligible']:acc[2][row['reason']]=acc[2].get(row['reason'],0)+1
    for row in counted['by_parent']:
        if row['role']!='A':
            a.require(by_parent[(row['role'],row['parent_log'])]==[row['records'],row['exclusions'],row['by_reason']],
                      'D1 vs reason count differs')
    a.require(time.monotonic()-began<spec['max_seconds'],'worker total time exceeded')
    result={'schema':'skillformer_read2_report_v1','contract_id':a.CONTRACT,'status':'READ2_METADATA_COMPLETE',
        'parents':parents,'d1_source':normalized,'reason_counts':counted,'B_access':False,'DB_read':False,
        'A_array_read':False,'feature_target_map_array_read':False,'worker_seconds':time.monotonic()-began,
        'spec_sha256':hashlib.sha256(a.canonical(spec)).hexdigest()}
    raw=a.canonical(result);a.require(len(raw)<=128<<20,'worker report cap exceeded');return raw


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--spec',type=Path,required=True);p.add_argument('--spec-sha256',required=True);p.add_argument('--local-synthetic-test',action='store_true')
    args=p.parse_args()
    try:
        raw=args.spec.read_bytes()
        if len(raw)>2<<20 or hashlib.sha256(raw).hexdigest()!=args.spec_sha256:raise ValueError('worker spec SHA/size differs')
        spec=json.loads(raw)
        if json.dumps(spec,sort_keys=True,ensure_ascii=True,separators=(',',':')).encode()!=raw:raise ValueError('worker canonical spec differs')
        output=run(spec,args.local_synthetic_test)
    except (ValueError,OSError,KeyError,TypeError,ImportError) as exc:
        print('REFUSED: '+str(exc),file=sys.stderr);return 2
    sys.stdout.buffer.write(output);return 0


if __name__=='__main__':raise SystemExit(main())
