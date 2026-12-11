"""Assemble fixed CL436 source bindings and a one-signature review packet."""

import hashlib
import json
from pathlib import Path, PurePosixPath
import re


HERE = Path(__file__).resolve().parent
T5 = HERE.parents[3]
HEX64 = re.compile(r'[0-9a-f]{64}')


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pinned(name, expected):
    raw = (HERE/name).read_bytes()
    if sha(raw) != expected:
        raise ValueError(f'{name} SHA-256 differs')
    return json.loads(raw)


def put(name, obj):
    data = (json.dumps(obj,ensure_ascii=True,sort_keys=True,separators=(',',':'))+'\n').encode('ascii')
    with (HERE/name).open('xb') as f:
        f.write(data)
    return sha(data)


def local_ref(name):
    return {'filename':name,'sha256':sha((HERE/name).read_bytes())}


def archived_ssh(n):
    root = T5/'cl131_post_seed2_tools/phase_b/ssh_log'/f'{n}_10.4.42.241'
    record = json.loads((root/'meta.json').read_bytes())
    if sha((root/'stdout.txt').read_bytes()) != record['stdout_sha256'] or record['rc'] != 0:
        raise ValueError(f'SSH #{n} does not bind the recorded stdout')
    return {'path':str((root/'stdout.txt').relative_to(T5)).replace('\\','/'),
            'sha256':record['stdout_sha256']}


def main():
    review = pinned('FORMAL_PRESIGN_REVIEW.json','387398fc4a414749aa3d5d7201581deb4be90fc6a1ae324eacc028dca11b1e82')
    s1 = pinned('SOURCE_S1_METADATA_241.json','b09125ae8f819b6aea0601c2107fd39fb5fbe83161399d90f77dd55e72815d53')
    s2 = pinned('SOURCE_S2_STAT_241.json','c4dae83fa071ec0c95185662388f0ae9057d624f720c5a28ef18e4a563e34078')
    s3 = pinned('SOURCE_S3_SHA256_REGISTRY_241.json','09154626d404f0a6fd7498ff701bcc9b3ffb0e197c163416102ba4d8b064ac34')
    config = pinned('FORMAL_CONFIG.json','1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1')
    first = json.loads((HERE/'S3_LOG_intent_RECEIPT.json').read_bytes())
    last = json.loads((HERE/'S3_LOG_result_RECEIPT.json').read_bytes())
    result = json.loads((HERE/'S3_RESULT_FOR_LOG.json').read_bytes())
    loc, counts = s1['locators_without_sha256'], s1['track_id_counts']
    if not (len(loc) == result['completed_files'] == 5867 and
            loc.keys() == counts.keys() == s3['digests'].keys() == s2['source_stats'].keys() and
            all(HEX64.fullmatch(x) for x in s3['digests'].values()) and
            first['after_sha256'] == last['before_sha256'] and last['entry_number'] == first['entry_number']+1 and
            result['exit_code'] == 0 and result['registry_sha256'] == local_ref('SOURCE_S3_SHA256_REGISTRY_241.json')['sha256']
            and first['script_sha256'] == s3['script_sha256'] == local_ref('SOURCE_S3_HASH_R2.py')['sha256']):
        raise ValueError('S1/S2/S3 or single intent/result chain is incomplete')
    if s3['s1_sha256'] != s2['s1_sha256'] or s3['s2_sha256'] != local_ref('SOURCE_S2_STAT_241.json')['sha256']:
        raise ValueError('S2 digest linkage differs')
    run = PurePosixPath(review['run_root'])
    task = run.parent
    target = task/'bindings'
    release_keys = ('mode','run_root','seed_order','items','existence_check')
    body = {k:review[k] for k in release_keys}
    body['label_free_roots'] = review['proposed_label_free_roots']
    body['locators'] = {sid:{**row,'sha256':s3['digests'][sid]} for sid,row in loc.items()}
    body['annotations'] = {**review['annotations'],'track_id_counts':counts}
    body_sha = put('FORMAL_RELEASE_PRESIGN_BODY.json',body)
    raw_ssh = {str(n):archived_ssh(n) for n in (5600,5605,5616,5945,5946,5947,5949,5950,5951)}
    sources = {k:local_ref(v) for k,v in {
        'stage0_check_projection':'PRENATIVE_STAGE0_METADATA.json',
        's1_metadata':'SOURCE_S1_METADATA_241.json','s2_stat_baseline':'SOURCE_S2_STAT_241.json',
        's3_digest_registry':'SOURCE_S3_SHA256_REGISTRY_241.json','s3_read_set':'S3_READ_SET_241.json',
        's3_script':'SOURCE_S3_HASH_R2.py','s3_fixture':'S3_SYNTHETIC_RECEIPT_R2.json',
        's3_site_stat':'S3_STAT_SEMANTICS_241.json','s3_intent_receipt':'S3_LOG_intent_RECEIPT.json',
        's3_result_receipt':'S3_LOG_result_RECEIPT.json','s3_result':'S3_RESULT_FOR_LOG.json',
        'annotation_runtime':'RUNTIME_READBACK_241.json',
    }.items()}
    inventory = {
        'schema':'CL436-formal-input-inventory-v1',
        'scope':{'mode':'real','run_root':str(run),'seeds':body['seed_order']},
        'formal_configuration':review['configuration_candidate'],
        'code_manifest':review['formal_manifest'],
        'fixed_release_body_sha256':body_sha,
        'reader_evidence_item_roots':body['label_free_roots'],
        'reused_exact_item_refs':{k:v for k,v in body['items'].items() if k!='final_code_freeze'},
        'scientific_input_binding_sections':{k:config[k] for k in (
            'stage0','excluded','cache','folds','formal_root','stage_a','population','ledgers','receipts','cl429','history',
            's0_features','noise','noise_gates','protected_roots','real')},
        'census_retain_until_formal_complete':config['formal_root'],
        'converted_source_root':s1['root'],
        'converted_source_count':len(loc),
        'annotation_and_existence_binding':{k:v for k,v in body['annotations'].items() if k!='track_id_counts'},
        'source_binding_evidence':sources,
        'ssh_administrative_receipts':raw_ssh,
        'source_postconditions':{'s4':'Compare the full S2 scene and anchor stat tuples immediately before formal reading and after joint.',
                                 'reader':'Authenticate the actual bytes again inside each seed single authorized scan.'},
        'administrative_scope':'Roots admit exact release evidence entries. CL893 prediction partitions and real source payloads retain their separate program-only scopes.',
    }
    put('FORMAL_INPUT_INVENTORY_PRESIGN.json',inventory)
    fixed = {k:local_ref(n) for k,n in {
        'release_body':'FORMAL_RELEASE_PRESIGN_BODY.json','input_inventory':'FORMAL_INPUT_INVENTORY_PRESIGN.json',
        'configuration':'FORMAL_CONFIG.json','code_manifest':'FORMAL_CODE_MANIFEST.json',
        'freshness_evidence':'FORMAL_CONTROL_LAYOUT_241.json','issuer':'ISSUE_CL436_FORMAL_RELEASE.py',
    }.items()}
    fixed.update(sources)
    placement = {k:str(target/n) for k,n in {
        'configuration':'config.json','code_manifest':'CODE_MANIFEST.json',
        'freshness_evidence':'FRESH_RUN_STATE_EVIDENCE.json','input_inventory':'SIGNED_INPUT_INVENTORY.json',
        'signing_packet':'FORMAL_RELEASE_SIGNING_PACKET.json','owner_ruling':'USER_RELEASE_RULING.md',
        'timestamp_record':'TIMESTAMP_RECORD.md','release':'RELEASE.json','issuance':'FORMAL_ISSUANCE.json',
        'launch_plan':'FORMAL_LAUNCH.json','final_code_freeze':'CREDENTIAL_final_code_freeze.json',
        'fresh_run_state':'CREDENTIAL_fresh_run_state.json','release_for_this_read':'CREDENTIAL_release_for_this_read.json',
    }.items()}
    plan_fixed = {k:v for k,v in review['controller_plan_review'].items() if k not in ('release','formal_issuance')}
    cred = {
        'final_code_freeze':{'evidence':['code_manifest'],'identities':'exact files, inputs, versions and manifest digest'},
        'fresh_run_state':{'evidence':['freshness_evidence'],'identities':{'run_root':str(run)}},
        'release_for_this_read':{'evidence':['owner_ruling','signing_packet'],'identities':{'run_root':str(run)}},
    }
    packet = {
        'schema':'CL436-formal-signing-packet-v1','mode':'real','run_root':str(run),
        'owner_approval_scope':'CL436 one formal WOMD read sequence',
        'fixed_local_files':fixed,'credential_inputs':cred,'control_plan_fixed':plan_fixed,'placement_241':placement,
        'post_sign_order':['genuine_ruling','genuine_push_and_timestamp_record','three_credentials',
                           'release','formal_issuance','launch_plan','externally_pin_launch_plan'],
        'notices':['Credential dates come from the actual approved_at in the owner ruling.',
                   'The human signer approves this packet SHA-256 and authorized scope once.',
                   'Fresh capacities, S4 and final access/log disposition are runtime checks.',
                   'Review assets before issuance; no authorization to start a reader arises from this packet alone.'],
    }
    packet_sha = put('FORMAL_RELEASE_SIGNING_PACKET.json',packet)
    print(json.dumps({'signing_packet_sha256':packet_sha,'release_body_sha256':body_sha,
                      'inventory_sha256':fixed['input_inventory']['sha256'],'source_bindings':len(loc)},sort_keys=True))


if __name__ == '__main__':
    main()
