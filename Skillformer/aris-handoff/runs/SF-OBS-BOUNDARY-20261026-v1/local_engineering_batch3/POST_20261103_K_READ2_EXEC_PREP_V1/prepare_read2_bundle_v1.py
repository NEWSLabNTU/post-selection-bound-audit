"""Build a new, unapproved read2 bundle from a complete pinned receipt catalog."""
import argparse
import gzip
import base64
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import k_read2_common_v1 as c


def prepare(catalog,local_inputs,out,remote,prefix,seconds,synthetic=False):
    c.require(catalog['schema']=='skillformer_read2_receipt_catalog_v1'
        and set(catalog)=={'schema','parents','receipts','A_acceptance_snapshot'},'receipt catalog schema differs')
    c.require(synthetic == prefix.startswith('k_read2_test_'),'test/production entry prefix differs')
    parents=catalog['parents'];keys={(x['role'],x['parent_log']) for x in parents}
    c.require(0<len(keys)==len(parents)<=512 and parents==sorted(parents,key=lambda r:(r['role'],r['parent_log'])),
        'catalog parent scope differs')
    c.require(type(seconds) is int and 1<=seconds<=21600,'concrete budget required')
    uploaded,receipts={},[]
    for row in catalog['receipts']:
        c.require((row['role'],row['parent_log']) in keys,'receipt outside catalog')
        raw=c.read_pin({'path':row['path'],'sha256':row['sha256']},4<<20);rec=json.loads(raw)
        c.require(raw==c.canon(rec) and rec['status']=='ENGINEERING_ACCEPTED'
            and rec['role']==row['role'] and rec['parent_log']==row['parent_log']
            and rec['contract_id']==c.CONTRACT,'catalog receipt not authenticated/accepted')
        name='receipt_'+row['role']+'_'+row['parent_log']+'.json'
        c.require(name not in uploaded,'receipt duplicated')
        uploaded[name]={'path':row['path'],'sha256':row['sha256']}
        receipts.append(dict(role=row['role'],parent_log=row['parent_log'],path=remote+'/'+name,sha256=row['sha256']))
    c.require({(x['role'],x['parent_log']) for x in receipts}==keys,'catalog missing accepted receipts')
    receipts.sort(key=lambda r:(r['role'],r['parent_log']))
    lim={'max_seconds':min(600,seconds),'max_parents':512,'max_rows':2000000,
        'max_json_bytes':512<<20,'max_array_bytes':256<<20,'max_output_bytes':128<<20}
    d2=local_inputs['d2_report'] if synthetic else {'path':c.WORK+'/k_read1_20261102_full_v2/report.json',
        'sha256':'c567cc90bff134d6341b33a0eff53719c9286a5e8c02cc44cc028d41279d01a5'}
    worker={'schema':'skillformer_read2_worker_action_v1','contract_id':c.CONTRACT,
        'mode':'SYNTHETIC_LOCAL_ONLY' if synthetic else 'PRODUCTION','parents':parents,'max_seconds':seconds,
        'd1_action':{'schema':'skillformer_d1_identity_exclusion_adapter_action_v1','contract_id':c.CONTRACT,
            'action_id':'read2_d1','roles':['D0','V0'],'parents':[x for x in parents if x['role'] in {'D0','V0'}],
            'd2_report':d2,'accepted_parent_receipts':[x for x in receipts if x['role'] in {'D0','V0'}],'limits':lim},
        'count_action':{'schema':'skillformer_exclusion_reason_counts_action_v3','contract_id':c.CONTRACT,
            'action_id':'read2_counts','parents':parents,'receipts':receipts,'limits':lim},
        'module_sha256':{name:c.sha(c.HERE/name) for name in ('formal_d1_identity_exclusion_adapter_v2.py','formal_exclusion_reason_counts_v3.py')}}
    out.mkdir(parents=True)
    sp=out/'worker_spec.json';sp.write_bytes(c.canon(worker).rstrip(b'\n'))
    uploaded['spec.json']={'path':str(sp),'sha256':c.sha(sp)}
    for name in ('formal_read2_worker_v1.py','formal_d1_identity_exclusion_adapter_v2.py','formal_exclusion_reason_counts_v3.py'):
        uploaded[name]={'path':str(c.HERE/name),'sha256':c.sha(c.HERE/name)}
    package=c.canon({name:base64.b64encode(c.read_pin(pin,4<<20)).decode('ascii') for name,pin in uploaded.items()})
    c.require(len(package)<=c.PACKAGE_CAP,'unpacked package exceeds 32MiB')
    compressed=gzip.compress(package,mtime=0)
    preview={'action':'upload','remote_root':remote,'reader_seconds':60,'report_cap_bytes':c.REPORT_CAP,
        'server_expires_at':'0'*64,'files':{name:{'sha256':pin['sha256']} for name,pin in uploaded.items()},
        'package_b64':base64.b64encode(compressed).decode('ascii')}
    upper=len(('CONFIG='+repr(preview)+'\n').encode('ascii'))+(c.HERE/'k_read2_remote_v1.py').stat().st_size
    c.require(upper<=c.SCRIPT_CAP,'upload payload upper bound exceeds 2MiB; stop, do not split or retry')
    c.new_json(out/'PAYLOAD_BOUNDS.json',{'unpacked_json_bytes':len(package),'compressed_bytes':len(compressed),
        'payload_upper_bytes':upper,'payload_cap_bytes':c.SCRIPT_CAP,'file_count':len(uploaded)})
    deps=c.HERE/'PIPELINE_DEPENDENCIES_V1.json'
    plans={}
    for action in ('upload','read'):
        plan={'schema':'skillformer_k_read2_plan_v1','entry':prefix+('u' if action=='upload' else 'r'),
            'action':action,'remote_root':remote,'A_acceptance_snapshot':catalog['A_acceptance_snapshot'],'reader_seconds':seconds,'reader_spec':{'path':str(sp),'sha256':c.sha(sp)},
            'uploads':uploaded,'upload_entry':prefix+'u','chain_sha256':{name:c.sha(c.HERE/name) for name in c.FILES},
            'pipeline_dependencies':{'path':str(deps),'sha256':c.sha(deps)},'local_inputs':local_inputs,
            'report_cap_bytes':c.REPORT_CAP,'wire_cap_bytes':c.WIRE_CAP}
        path=out/(action+'_plan.json');c.new_json(path,plan);c.load_plan({'path':str(path),'sha256':c.sha(path)})
        plans[action]=str(path)
    c.new_json(out/'NOT_AUTHORIZED.json',{'status':'LOCAL_PREP_ONLY_NOT_AUTHORIZED','plans':plans,
        'requires_independent_user_upload_and_read_approval':True,'requires_V0_mutex_release':True})
    return plans


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('catalog','local-inputs'):
        p.add_argument('--'+name,type=Path,required=True);p.add_argument('--'+name+'-sha256',required=True)
    p.add_argument('--out',type=Path,required=True);p.add_argument('--remote-root',required=True);p.add_argument('--entry-prefix',required=True)
    p.add_argument('--seconds',type=int,required=True);p.add_argument('--synthetic',action='store_true');args=p.parse_args()
    try:
        inputs={}
        for name in ('catalog','local_inputs'):
            inputs[name]=json.loads(c.read_pin({'path':str(getattr(args,name).resolve()),'sha256':getattr(args,name+'_sha256')}))
        plans=prepare(inputs['catalog'],inputs['local_inputs'],args.out.resolve(),args.remote_root,args.entry_prefix,args.seconds,args.synthetic)
    except (ValueError,OSError,KeyError,TypeError) as exc:
        print('REFUSED: '+str(exc),file=sys.stderr);return 2
    print(json.dumps(plans));return 0


if __name__=='__main__':raise SystemExit(main())
