"""Check the fixed signing packet or fill the formal envelope after genuine approval."""

import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path, PurePosixPath
import re


HERE = Path(__file__).resolve().parent
HEX40 = re.compile(r'[0-9a-f]{40}')
HEX64 = re.compile(r'[0-9a-f]{64}')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def bound(path, expected):
    data = path.read_bytes()
    require(HEX64.fullmatch(expected or '') and sha(data) == expected, f'{path.name} SHA-256 differs')
    return data


def json_bytes(value):
    return (json.dumps(value,ensure_ascii=True,sort_keys=True,separators=(',',':'))+'\n').encode('ascii')


def object_block(raw, tag):
    pattern = r'^\x60{3}' + tag + r'\r?\n([\s\S]*?)^\x60{3}[ \t]*\r?$'
    matches = re.findall(pattern,raw.decode('utf-8-sig'),flags=re.MULTILINE)
    require(len(matches) == 1, f'expected one {tag} block')
    return json.loads(matches[0])


def issued_time(value):
    t = datetime.fromisoformat(value)
    require(t.tzinfo is not None and t <= datetime.now().astimezone(),'missing or future genuine issue time')
    return t


def file_ref(path, raw):
    return {'path':str(path),'sha256':sha(raw)}


def credential(name, issued_at, evidence, identities):
    return json_bytes({'item':name,'status':'pass','date':issued_at,
                       'evidence_sha256':sorted(x['sha256'] for x in evidence),'identities':identities})


def read_packet(expected_sha):
    packet_raw = bound(HERE/'FORMAL_RELEASE_SIGNING_PACKET.json',expected_sha)
    p = json.loads(packet_raw)
    refs = p['fixed_local_files']
    documents = {name:bound(HERE/row['filename'],row['sha256']) for name,row in refs.items()}
    require('issuer' in documents and documents['issuer'] == Path(__file__).read_bytes(),'issuance tool binding')
    body = json.loads(documents['release_body'])
    cfg = json.loads(documents['configuration'])
    manifest = json.loads(documents['code_manifest'])
    plan = p['control_plan_fixed']
    destinations = p['placement_241']
    root = PurePosixPath(p['run_root'])
    inventory = json.loads(documents['input_inventory'])
    require(p['mode'] == body['mode'] == plan['mode'] == 'real' and
            p['run_root'] == body['run_root'] == plan['run_root'] and str(root.parent) == cfg['task_root'] and
            plan['phases'] == ['20261006','20261007','20261008','joint'] and
            body['seed_order'] == [20261006,20261007,20261008] and plan['prior_identity_claim'] is False,
            'formal scope differs')
    for k in ('configuration','code_manifest'):
        plan_key = 'config' if k == 'configuration' else k
        require(plan[plan_key] == {'path':destinations[k],'sha256':refs[k]['sha256']},'fixed plan pointer differs')
    require(body['items']['final_code_freeze'] == [plan['code_manifest']] and
            set(p['credential_inputs']) == {'final_code_freeze','fresh_run_state','release_for_this_read'},
            'formal credential specification differs')
    evidence_roles = {key:value['evidence'] for key,value in p['credential_inputs'].items()}
    require(evidence_roles == {'final_code_freeze':['code_manifest'],'fresh_run_state':['freshness_evidence'],
                               'release_for_this_read':['owner_ruling','signing_packet']},
            'credential evidence recipes differ')
    require(inventory['fixed_release_body_sha256'] == refs['release_body']['sha256'] and
            inventory['code_manifest'] == plan['code_manifest'] and inventory['formal_configuration'] == plan['config'],
            'fixed input inventory does not bind the release body, code and configuration')
    require(set(body['locators']) == set(body['annotations']['track_id_counts']) and len(body['locators']) == 5867,
            'complete source metadata required')
    require(body['existence_check'] == {'identity':'annotation','path':body['annotations']['path'],
                                         'operation':'exists_regular_file'},'annotation designation')
    require('user_release_ruling' not in body and 'timestamp_record' not in body and 'push_commit' not in body,
            'unexpected pre-signed value')
    require(all(len(manifest[x]) == n for x,n in [('files',101),('inputs',75),('versions',2)]),
            'manifest shape')
    return p, documents, body, manifest, packet_raw


def issue(args, packet, content, body, manifest, packet_raw):
    require(all((args.owner_ruling,args.owner_sha256,args.timestamp_record,args.timestamp_sha256,
                 args.push_commit,args.out)),'issuance needs genuine ruling, timestamp, push and fresh output')
    ruling_raw = bound(args.owner_ruling,args.owner_sha256)
    stamp_raw = bound(args.timestamp_record,args.timestamp_sha256)
    ruling = object_block(ruling_raw,'cl436-approval')
    stamp = object_block(stamp_raw,'cl436-timestamp')
    require(ruling['decision'] == 'approved' and ruling['scope'] == 'CL436 one formal WOMD read sequence' and
            ruling['signing_packet_sha256'] == args.packet_sha256 and ruling['run_root'] == packet['run_root'],
            'actual owner ruling does not approve this exact packet and root')
    require(HEX40.fullmatch(args.push_commit) and stamp['push_commit'] == args.push_commit and
            stamp['ruling_sha256'] == args.owner_sha256 and stamp['signing_packet_sha256'] == args.packet_sha256,
            'genuine timestamp does not bind this ruling, packet and push')
    approval_time = issued_time(ruling['approved_at'])
    push_time = issued_time(stamp['pushed_at'])
    require(approval_time <= push_time, 'timestamp predates approval')
    when = ruling['approved_at']
    dest = {k:PurePosixPath(v) for k,v in packet['placement_241'].items()}
    target = dest['release'].parent
    require(all(p.parent == target for p in dest.values()),'issuance output outside formal bindings')

    ruling_ref = file_ref(dest['owner_ruling'],ruling_raw)
    stamp_ref = file_ref(dest['timestamp_record'],stamp_raw)
    packet_ref = file_ref(dest['signing_packet'],packet_raw)
    expected_evidence = {
        'final_code_freeze':[file_ref(dest['code_manifest'],content['code_manifest'])],
        'fresh_run_state':[file_ref(dest['freshness_evidence'],content['freshness_evidence'])],
        'release_for_this_read':[ruling_ref,packet_ref],
    }
    identity = {'run_root':packet['run_root']}
    identities = {'final_code_freeze':{**manifest,'manifest_sha256':expected_evidence['final_code_freeze'][0]['sha256']},
                  'fresh_run_state':identity,'release_for_this_read':identity}
    cred_raw = {}
    for name, evidence in expected_evidence.items():
        cred_raw[name] = credential(name,when,evidence,identities[name])
        body['items'][name] = [*evidence,file_ref(dest[name],cred_raw[name])]
    body['user_release_ruling'] = ruling_ref
    body['timestamp_record'] = stamp_ref
    body['push_commit'] = args.push_commit
    release_raw = json_bytes(body)
    rel_ref = file_ref(dest['release'],release_raw)
    signed_inventory_ref = file_ref(dest['input_inventory'],content['input_inventory'])
    issuance = {
        'schema':'CL436-formal-issuance-v1','mode':'real','run_root':packet['run_root'],'issued_at':when,
        'signing_packet':packet_ref,'user_release_ruling':ruling_ref,'timestamp_record':stamp_ref,
        'push_commit':args.push_commit,'release':rel_ref,'input_inventory':signed_inventory_ref,
        'config':packet['control_plan_fixed']['config'],'code_manifest':packet['control_plan_fixed']['code_manifest'],
        'controller':packet['control_plan_fixed']['controller'],
        'freshness_evidence':file_ref(dest['freshness_evidence'],content['freshness_evidence']),
    }
    issuance_raw = json_bytes(issuance)
    launch = {**packet['control_plan_fixed'],'release':rel_ref,'formal_issuance':file_ref(dest['issuance'],issuance_raw)}
    launch_raw = json_bytes(launch)
    outputs = {dest[k]:(content[k]) for k in
               ('configuration','code_manifest','input_inventory','freshness_evidence')}
    outputs.update({dest[k]:v for k,v in cred_raw.items()})
    outputs.update({dest['signing_packet']:packet_raw,dest['owner_ruling']:ruling_raw,dest['timestamp_record']:stamp_raw,
                    dest['release']:release_raw,dest['issuance']:issuance_raw,dest['launch_plan']:launch_raw})
    args.out.mkdir(mode=0o700,exist_ok=False)
    for path, raw in outputs.items():
        with (args.out/path.name).open('xb') as file:
            file.write(raw)
    output_index = {'placement':{path.name:file_ref(path,raw) for path,raw in outputs.items()},
                    'launch_plan_digest_for_external_argument':sha(launch_raw)}
    with (args.out/'LOCAL_ISSUANCE_FILE_INDEX.json').open('xb') as file:
        file.write(json_bytes(output_index))
    print(json.dumps(output_index,sort_keys=True))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('operation',choices=('check-ready','issue'))
    p.add_argument('--packet-sha256',required=True)
    p.add_argument('--owner-ruling',type=Path)
    p.add_argument('--owner-sha256')
    p.add_argument('--timestamp-record',type=Path)
    p.add_argument('--timestamp-sha256')
    p.add_argument('--push-commit')
    p.add_argument('--out',type=Path)
    args = p.parse_args()
    package = read_packet(args.packet_sha256)
    if args.operation == 'check-ready':
        print(json.dumps({'packet_sha256':args.packet_sha256,'locators':len(package[2]['locators']),
                          'fixed_files':len(package[1]),'result':'ready for owner review'},sort_keys=True))
    else:
        issue(args,*package)


if __name__ == '__main__':
    main()
