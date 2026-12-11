"""Immutable one-seed extension of the completed two-seed protocol."""
import copy
from pathlib import Path
from .common import checked,code_hashes,load,require,sha,signed

SEED = 20261005
OLD_IDS = ['skillformer_seed_20261003','skillformer_seed_20261004']
NEW_ID = 'skillformer_seed_20261005'
IDS = OLD_IDS + [NEW_ID]
INVARIANTS = ('training','input','runtime_expected','native','template_config',
              'template_config_sha256','data_manifest_signature','confirmation')


def build_contract(parent,workspace,extension):
    result=copy.deepcopy(parent)
    result.pop('signature')
    result.update(protocol='controlled_predictor_seed_extension_v1',workspace=str(Path(workspace).resolve()),
                  seeds=[SEED],harness_sha256=code_hashes(),extension=extension)
    result['limitations']=[x for x in result['limitations'] if not x.startswith('Two new runs')]
    result['limitations'].append('Adds one prespecified seed to two completed runs; three runs do not estimate a population of seed effects.')
    return signed(result)


def check_invariants(parent,current):
    require(current['protocol']=='controlled_predictor_seed_extension_v1' and current['seeds']==[SEED],
            'Third seed must remain exactly 20261005')
    for key in INVARIANTS:
        require(current[key]==parent[key],'Scientific training setting changed: '+key)
    require(current['harness_sha256']==code_hashes(),'Extension implementation changed')


def verify_plan(root):
    root=Path(root).resolve()
    plan=checked(load(root/'plan.json'))
    require(plan['workspace']==str(root) and plan['code_sha256']==code_hashes(), 'Extension plan/code changed')
    from controlled_seed_diagnostics_v1.__main__ import verify_binding
    b,parent,gate,panel=verify_binding(plan['previous_diagnostics'])
    require(b['signature']==plan['previous_diagnostic_binding_signature']
            and parent['signature']==plan['parent_training_contract_signature']
            and sha(Path(plan['previous_diagnostics'])/'binding.json')==plan['previous_binding_sha256'],
            'Parent training/diagnostic binding changed')
    for name,expected in plan['previous_result_files'].items():
        require(sha(Path(plan['previous_diagnostics'])/name)==expected,'Previous result changed: '+name)
    require(panel['signature']==plan['panel_signature'] and panel['total_r1_swaps']==33624,
            'Original 100-scene panel changed')
    return plan,parent,gate,panel


def verify_prepared(workspace):
    workspace=Path(workspace).resolve()
    plan,parent,gate,panel=verify_plan(workspace.parent)
    from controlled_seed_training_v1_1.protocol import verify_prepared as verify_parent_data
    old_c,old_d,data=verify_parent_data(plan['parent_training'])
    c=checked(load(workspace/'training_contract.json'))
    d=checked(load(workspace/'data_manifest.json'))
    check_invariants(old_c,c)
    require(c['workspace']==str(workspace) and d==old_d,'Extended workspace/data manifest differs')
    require(c['extension']['plan_signature']==plan['signature']
            and c['extension']['parent_contract_signature']==parent['signature'], 'Extension parent provenance changed')
    require(c['extension']['reference_seed']==20261003
            and c['extension']['reference_initial_predictor_sha256']==gate['initial_predictor_sha256_by_seed']['20261003'],
            'Reference initialization binding changed')
    return c,d,data
