"""Unique H5-only entry. Inspection is local; execution requires external approval.

This delivered version intentionally refuses before RPC at the unresolved SDK /
unchanged process-guard boundary. No --force, helper bypass or test authorization.
"""
import argparse
import json
import sys
from pathlib import Path
from h5_contract import (Rejected,binding,bound,dependency_boundary,encoded,load,sha,
                         validate_approval,validate_candidate,verify_files)

def dispatch(plan,registry,plan_binding,manifest_sha):
    # Called only after full authorization and compatibility preconditions.
    from runtime_contract import require_linux
    require_linux()
    from ledger_client import LedgerClient
    from h5_budget import Budget,AccountedControl
    from h5_parent import run_recording
    cfg=load(plan['scheduler_config']);client=LedgerClient(cfg['endpoint'])
    budget=Budget(plan,registry,plan_binding['sha256']);initial=budget.check()
    for key in ('publication_root','runtime_root','control_root'):Path(plan[key]).mkdir(exist_ok=False)
    budget.dirs_created=True
    store=AccountedControl(client,plan,plan_binding['sha256'],budget)
    store.store('preflight.json',initial)
    native=load(plan['native_bindings']);accepted=[];accepted_files=[]
    for i,rec in enumerate(registry['recordings']):
        paths={'publication':str(Path(plan['publication_root'])/('%06d'%i)),
               'runtime':str(Path(plan['runtime_root'])/('%06d'%i))}
        tokens={}
        for kind in ('publication','runtime'):
            if Path(paths[kind]).exists():raise Rejected('recording attempt exists; no resume')
            amount=plan['limits'][kind+'_reserved_bytes']
            gate=budget.check(amount)
            store.store('%06d.before_%s.json'%(i,kind),gate)
            # The gate is refreshed immediately before the actual reservation,
            # including any control evidence just committed above.
            budget.check(amount)
            tokens[kind]=client.reserve(task_id='h5-'+plan_binding['sha256'][:16]+'-'+str(i)+'-'+kind,
                stage='autobot_h5',component='autobot_h5_'+kind,output_root=paths[kind],bytes_requested=amount)
            budget.reserved(i,kind,tokens[kind])
            store.store('%06d.reserved_%s.json'%(i,kind),tokens[kind])
        input_binding={'plan_sha256':plan_binding['sha256'],'manifest_sha256':manifest_sha,
                       'registry_sha256':plan['registry']['sha256'],'config_sha256':plan['read_config']['sha256'],
                       'native_bindings_sha256':plan['native_bindings']['sha256'],
                       'a_targets_sha256':plan['a_targets']['sha256'],'recording_index':i}
        req={'plan':plan,'plan_binding':plan_binding,'recording':rec,'recording_index':i,
             'publish':tokens['publication'],'runtime':tokens['runtime'],'endpoint':cfg['endpoint'],
             'native':native,'input_binding':input_binding}
        def save(label,value):return store.store('%06d.%s'%(i,label),value)
        accepted.append(run_recording(client,req,save))
        accepted_files.append(binding(Path(plan['control_root'])/('%06d.accepted'%i)))
        # run_recording requires both terminal tokens before returning; no retry.
    counts={'scenes':sum(x['scenes'] for x in accepted),'targets':sum(x['targets'] for x in accepted),
            'recordings':len(accepted)}
    if counts!=plan['expected'][plan['split']]:raise Rejected('final full-split counts')
    store.store('FINAL.json',{'status':'ACCEPTED_AUTOBOT_H5_SPLIT','split':plan['split'],
         'counts':counts,'plan':plan_binding,'manifest_sha256':manifest_sha,
         'accepted_recordings':accepted_files,'registry':plan['registry'],
         'training_authorized':False,'s0_or_swap_tested':False})
    return counts

def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--plan',required=True);ap.add_argument('--plan-sha256',required=True)
    ap.add_argument('--manifest-sha256',required=True)
    mode=ap.add_mutually_exclusive_group(required=True);mode.add_argument('--inspect',action='store_true');mode.add_argument('--execute',action='store_true')
    ap.add_argument('--approval');ap.add_argument('--approval-sha256')
    a=ap.parse_args(argv)
    plan_binding={'path':str(Path(a.plan).resolve()),'sha256':a.plan_sha256}
    verify_files(Path(__file__).parent,a.manifest_sha256)
    plan=load(plan_binding)
    if a.inspect:
        missing=[]
        def visit(v,path):
            if v is None:missing.append(path)
            elif isinstance(v,dict):
                for k,x in v.items():visit(x,path+'.'+k)
        visit(plan,'plan')
        print(encoded({'status':'CANDIDATE_NOT_EXECUTABLE','missing_null_fields':missing,
            'dependency_gate':'UNRESOLVED_UNAME_FONT_FILELOCK','rpc_called':False,
            'sdk_imported':False,'plan_sha256':a.plan_sha256}).decode('ascii'),end='')
        return 2
    if not a.approval or not a.approval_sha256:raise Rejected('independent approval missing before any RPC')
    approval=load({'path':str(Path(a.approval).resolve()),'sha256':a.approval_sha256})
    validate_approval(plan_binding,a.manifest_sha256,plan['registry'],approval,plan)
    registry=load(plan['registry']);validate_candidate(plan,registry)
    dependency_boundary()
    result=dispatch(plan,registry,plan_binding,a.manifest_sha256)
    print(encoded(result).decode('ascii'),end='');return 0

if __name__=='__main__':
    try:raise SystemExit(main())
    except Exception as exc:
        print(encoded({'status':'REJECTED_OR_STOPPED_NO_RETRY','type':type(exc).__name__,'error':str(exc)}).decode('ascii'),file=sys.stderr,end='')
        raise SystemExit(1)
