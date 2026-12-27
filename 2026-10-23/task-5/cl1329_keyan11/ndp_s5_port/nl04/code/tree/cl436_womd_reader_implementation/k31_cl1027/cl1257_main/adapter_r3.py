"""Candidate interfaces. This file does not provision a signer or implement runtime.
All proofs must come from independently authenticated bindings, never the run directory.
"""
from math import isfinite
from itertools import product
import re

def need(x):
    if not x:raise ValueError('unresolved scope or evidence')
def digest(v):
    need(isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v) is not None)
    return v
def before(runtime,config,pin):
    need(config['model']=='NDPNet' and config['scope'] in ('E9','T1'))
    need(config.get('review_only') is False and runtime.scope==config['scope'])
    e=runtime.audited_inputs(digest(pin))
    need(e['source']==config['source'] and e['scope']==runtime.scope)
    need(e['reader']==config['code'] and e['ledger_refs']==config['ledgers'])
    need(e['shared_support']==config['order_sha'] and e['bound_folds']==config['folds'])
    need(e['readback_verified'] is True and e['isolation_verified'] is True)
    need(e['training_status']==config['training_status'])
    if runtime.scope=='T1':
        need(e['environment_signoff'] is True and e['method']=='S5')
        need(digest(e['k6_receipt'])==config['positive_control'])
        need(e['admission_certified'] is True and e['source_kind']=='signed_main')
        if 'fixed_output' in config:
            # Selection is part of the independently signed config. No fallback.
            import fixed_history_pc
            fixed_history_pc.review(runtime,config,e,pin)
        else:
            need('fixed_output' not in e)
            for seed,b in config['ledgers'].items():
                item=e['environment'][seed]
                need(item['checkpoint']==b['checkpoint'] and item['payload']==b['payload'])
                need(item['producer_record_verified'] is True and item['paired_environment_resolved'] is True)
                for k in ['host','gpu','build','framework','precision','layout','record_lines']:
                    need(isinstance(item[k],str) and item[k].strip() not in ('','unknown','pending','unproven'))
    else:
        need(e['source_kind']=='synthetic_only' and e['no_truth_handle'] is True)
        need(e['independent_domain'] is True and e['plan']==config['scientific_approval'])
        # No trained residual arrays or training inputs in this control path.
        need(set(config['training_status'].values())=={'pending_control'})
    return e
def compare_private(verifier,pin,seed,view,result,scenes):
    # verifier must have built its own menu, folds and artificial targets before comparison.
    # Compare inside the protected domain. No window artifacts cross to the scientific reader.
    need(verifier.compare_fit(pin,seed,view,result,scenes) is True)
def consume_training(runtime,pin,seed,checkpoint,scope):
    if scope=='E9':return 'not applicable to K6'
    # No substitute from correction tables. Only pre-cleared aggregates or a recorded absence.
    result=runtime.training_profile_disposition(pin,seed,checkpoint)
    need(result['binding']==pin and result['seed']==seed and result['checkpoint']==checkpoint)
    need(result['status'] in ('pending','accepted_aggregate'))
    if result['status']=='pending':return 'pending'
    need(result['origin_verified'] is True and result['summary_only'] is True)
    # Store the approved reference only, not the training product.
    return {'accepted_profile_ref':digest(result['reference'])}
def break_review(samples,background):
    """Proposed disjoint reporting. This function has no success branch for a new scientific gate."""
    names={'P1a','P1b','P2'}
    need(set(samples)==names)
    N=len(samples['P2'])
    need(N in (3,19))
    evidence={}
    for name in sorted(names):
        xs=samples[name]
        need(set(xs)==set(range(1,N+1)))
        values=[]
        for j,z in xs.items():
            need(z['same_anchor'] and z['same_support'] and z['same_null_id']==background[j]['id'])
            need(z['nontrivial_vector_changes']>0 and z['shuffled_all_roles'] is True)
            if name=='P2':need(z['actual_menu_selected'] is True)
            k='W2' if name=='P2' else 'W4'
            r=z['U']-background[j][k]
            need(isfinite(r))
            values.append((r,z['recovers_still'] is True))
        evidence[name]=dict(max_abs=max(abs(v) for v,_ in values),
                            recovers_any=any(b for _,b in values))
    return evidence,'descriptive only, residual equivalence rule not signed'
def complete_cells(rows):
    need(set(rows)==set(product(('F0-29','F0-36-weight6'),('06','07','08','pooled'),('W4','W2'))))
    return 'inventory only'
