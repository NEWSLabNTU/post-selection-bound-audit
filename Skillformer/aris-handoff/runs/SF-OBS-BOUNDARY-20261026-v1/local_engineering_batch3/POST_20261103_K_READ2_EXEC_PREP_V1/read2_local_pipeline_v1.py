"""Pinned local post-return pipeline; can recompute without writing at record-result."""
import json
import time
from pathlib import Path


def run(plan,record,c,write=False):
    deps=json.loads(c.read_pin(plan['pipeline_dependencies']))
    def module(name):
        pin=deps[name];return c.load_exact(Path(pin['path']),pin['sha256'],'kr2_'+name.replace('.','_'))
    r=module('formal_anchor_grid_rekey_v1.py');builder=module('formal_lidar_proxy_build_v2.py')
    bridge=module('formal_anchor_inventory_assemble_v4.py');comp=module('formal_anchor_rule_compare_v2.py')
    limits=dict(r.LIMITS);artifacts={}
    def emit(name,raw):
        c.require(len(raw)<=c.REPORT_CAP,'local pipeline artifact cap exceeded')
        path=record/name
        if write:
            with path.open('xb') as out:out.write(raw)
        else:c.require(path.read_bytes()==raw,'local pipeline artifact changed: '+name)
        pin={'path':str(path),'sha256':c.digest(raw)};artifacts[name]=dict(pin,size_bytes=len(raw));return pin
    report=json.loads((record/'report.json').read_bytes())
    source=emit('d1_source.json',r.canonical(report['d1_source']))
    cert=plan['local_inputs']['certificate'];roles=['D0','V0'];ap=deps['formal_anchor_inventory_assemble_v1.py']
    def rekey(kind,pin):
        action={'schema':r.SPEC_SCHEMA,'contract_id':c.CONTRACT,'action_id':'read2_'+kind.lower(),
            'kind':kind,'roles':roles,'input_source':pin,'mapping_acceptance':plan['local_inputs']['acceptance'],
            'timeline_certificate':cert,'assembler_v1':ap,'limits':limits}
        emit(kind.lower()+'_rekey_action.json',r.canonical(action))
        return emit(kind.lower()+'_rekey.json',r.canonical(r.run(action)))
    d1=rekey('D1',source);d2=rekey('D2',plan['local_inputs']['d2_report'])
    bs={'schema':builder.SPEC_SCHEMA,'contract_id':c.CONTRACT,'action_id':'read2_proxy',
        'roles':roles,'rekeyed_d2':d2,'timeline_certificate':cert,
        'certificate_action':plan['local_inputs']['certificate_action'],
        'certificate_tool':deps['formal_anchor_timeline_certificate_v1.py'],'assembler_v1':ap,'limits':limits}
    emit('proxy_builder_action.json',r.canonical(bs))
    proxy_source=emit('proxy_source.json',builder.run(bs))
    inv={}
    for rule,pin in [('LIDAR_PROXY',proxy_source),('FULL_TIME_RULE',d1)]:
        spec={'schema':bridge.SPEC_SCHEMA,'contract_id':c.CONTRACT,'action_id':'read2_'+rule.lower(),
            'rule':rule,'roles':roles,'normalized_source':pin,'timeline_certificate':cert,
            'assembler_v1':ap,'limits':limits}
        emit(rule.lower()+'_assemble_action.json',r.canonical(spec))
        inv[rule]=emit(rule.lower()+'_inventory.json',bridge.run(spec,bridge.load_rekey()))
    cs={'schema':comp.SPEC_SCHEMA,'contract_id':c.CONTRACT,'action_id':'read2_anchor_comparison',
        'roles':roles,'proxy_inventory':inv['LIDAR_PROXY'],'full_inventory':inv['FULL_TIME_RULE'],
        'limits':dict(comp.COMPILED_LIMITS)}
    cs_pin=emit('comparison_action.json',r.canonical(cs))
    checked,bounds=comp.load_spec(cs_pin['path'],cs_pin['sha256'])
    comparison=comp.run(checked,bounds,cs_pin['sha256'])
    emit('comparison.json',comparison)
    counts=emit('reason_counts.json',r.canonical(report['reason_counts']))
    result={'schema':'skillformer_read2_local_acceptance_v1','status':'COMPARISON_REQUIRES_USER',
        'comparison_status':json.loads(comparison)['status'],'difference_count':json.loads(comparison)['difference_count'],
        'materiality_decision_made':False,'K_frozen':False,'artifacts':artifacts,
        'A_acceptance_snapshot':plan['A_acceptance_snapshot'],
        'counted_A_parent_count':sum(x['role']=='A' for x in report['parents'])}
    return result
