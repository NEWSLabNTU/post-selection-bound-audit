"""Receipt-authenticated D0/V0/A counts only; no identities or A arrays emitted."""
import argparse
import hashlib
import importlib.util
import json
import sys
import time
from pathlib import Path


def adapter():
    path = Path(__file__).with_name('formal_d1_identity_exclusion_adapter_v2.py')
    if path.stat().st_size > 2 << 20 or hashlib.sha256(path.read_bytes()).hexdigest() != '1ca27ca6a05161dc4e21c00f7c3172ae0d35e133546e65af3bfc2e5ff5aea872':
        raise ValueError('D1 adapter v2 SHA differs')
    spec = importlib.util.spec_from_file_location('read2_count_d1', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run(spec):
    a = adapter()
    a.require(set(spec) == {'schema','contract_id','action_id','parents','receipts','limits'}
        and spec['schema'] == 'skillformer_exclusion_reason_counts_action_v3'
        and spec['contract_id'] == a.CONTRACT and spec['action_id'], 'count action identity differs')
    limits = a.limits(spec['limits'])
    deadline = time.monotonic()+limits['max_seconds']
    parents = spec['parents']
    a.require(isinstance(parents,list) and 0 < len(parents) <= limits['max_parents']
        and parents == sorted(parents,key=lambda r:(r['role'],r['parent_log'])), 'count scope differs')
    keys = {(r['role'],r['parent_log']) for r in parents}
    a.require(len(keys)==len(parents) and all(r['role'] in {'A','D0','V0'}
        and a.PARENT.fullmatch(r['parent_log']) for r in parents), 'count parent differs')
    receipts = a.receipt_map({'accepted_parent_receipts':spec['receipts']},keys)
    output, total = [], 0
    for key in sorted(keys):
        role,parent=key
        receipt,_,_=a.json_entry(receipts[key],min(limits['max_json_bytes'],64<<20),'receipt',deadline,lf=True)
        a.require(receipt.get('schema')=='skillformer_parent_engineering_receipt_v2'
            and receipt.get('contract_id')==a.CONTRACT and receipt.get('status')=='ENGINEERING_ACCEPTED'
            and receipt.get('role')==role and receipt.get('parent_log')==parent
            and receipt.get('numeric_arrays_read_by_receipt') is False,'count receipt identity differs')
        records, count = receipt.get('records'),receipt.get('exclusion_count')
        a.require(type(records) is int and records>=0 and type(count) is int and count>=0,
                  'count receipt totals differ')
        pin=receipt['exclusions'];root=Path(receipt['role_output_dir'])
        a.require(root.is_absolute() and root.is_dir() and not root.is_symlink() and root.name==role and pin['path']==str(root/'exclusions'/(parent+'.json'))
                  and pin['count']==count,'count exclusion path differs')
        data,_,info=a.json_entry({'path':pin['path'],'sha256':pin['sha256']},min(limits['max_json_bytes'],64<<20),
            'exclusion',deadline,lf=True)
        a.require(info.st_size==pin['size_bytes'] and set(data)=={'parent_log','exclusions','A_future_validity'}
            and data['parent_log']==parent and data['A_future_validity']==('UNCHECKED' if role=='A' else 'NOT_APPLICABLE')
            and isinstance(data['exclusions'],list) and len(data['exclusions'])==count,'count exclusion identity differs')
        by_reason, seen = {},set()
        for row in data['exclusions']:
            a.require(time.monotonic()<deadline,'count time limit exceeded')
            a.require(set(row)=={'parent_log','grid_timestamp_us','reason'} and row['parent_log']==parent
                and type(row['grid_timestamp_us']) is int and row['grid_timestamp_us']>0
                and row['grid_timestamp_us'] not in seen and isinstance(row['reason'],str) and row['reason'].strip(),
                'count row identity/duplicate differs')
            seen.add(row['grid_timestamp_us']);by_reason[row['reason']]=by_reason.get(row['reason'],0)+1
        total+=count;a.require(total<=limits['max_rows'],'count row limit exceeded')
        output.append({'role':role,'parent_log':parent,'records':records,'exclusions':count,
            'excluded_fraction':count/(records+count) if records+count else None,
            'records_meaning':'INPUT_ONLY_CANDIDATES_NOT_FINAL_FULL_VALID_A' if role=='A' else 'FULL_TIME_RULE_ACCEPTED',
            'by_reason':by_reason})
    result={'schema':'skillformer_exclusion_reason_counts_report_v3','contract_id':a.CONTRACT,
        'status':'COUNTED_D0_V0_A_DIAGNOSTIC_ONLY','by_parent':output,'total_exclusions':total,
        'A_arrays_read':False,'statistical_method_changed':False}
    raw=a.canonical(result)
    a.require(len(raw)<=min(limits['max_output_bytes'],32<<20) and time.monotonic()<deadline,'count output/time limit exceeded')
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--spec',type=Path,required=True);p.add_argument('--spec-sha256',required=True)
    args=p.parse_args()
    try:
        a=adapter();spec,_,_=a.json_entry({'path':str(args.spec.resolve()),'sha256':args.spec_sha256},1<<20,'spec',time.monotonic()+30)
        raw=a.canonical(run(spec))
    except (ValueError,OSError,KeyError,TypeError) as exc:
        print('REFUSED: '+str(exc),file=sys.stderr);return 2
    sys.stdout.buffer.write(raw);return 0


if __name__=='__main__':
    raise SystemExit(main())
