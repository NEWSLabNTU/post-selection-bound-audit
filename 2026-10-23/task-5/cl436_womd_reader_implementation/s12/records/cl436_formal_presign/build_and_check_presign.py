"""Bind the offline pre-sign materials without constructing an issued release."""

import argparse
import ast
from copy import deepcopy
import hashlib
import json
from pathlib import Path, PurePosixPath
import sys


OUT = Path(__file__).resolve().parent
RECORDS = OUT.parent
T5 = OUT.parents[3]
PACKAGE = RECORDS / 'cl885_candidate_and_A/candidate/dev35'
SHORT = RECORDS / 'cl436_formal_evo_short'
REVIEW = SHORT / 'readback_5935'
CONTROLLER_PIN = '8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006'
ENTRY_PIN = '604a5dbc74adc67453be7521f88836491fd727a03ac2bc8bfa5718badb8aabee'
CONFIG_PIN = '1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1'
MANIFEST_PIN = 'c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987'
REVIEW_PIN = '6c96d48dc59e93f17d3c139c6e364625ff0236e5a9e6d2fb23db3ce536f1f940'
ANNOTATION_RECEIPT_PIN = '83419cd312ebeff2e0f9a70d2ef45786be2440d1c53644c76a5714a41abdb078'
SUPPORT = {'a_control.py': '1ec245985b8daa5bc77c0a20211080c4cc1b27c53a8fc3077eaf0f76b8ce46f7',
           'build_a_release.py': 'ddc7f12a99eb4f1ff850fc0acbb82c736a891e70b8ec43429a6f0a21df2ef34f'}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def require(ok, label):
    if not ok:
        raise ValueError(label)


def pin(path, digest):
    data = path.read_bytes()
    require(sha(data) == digest, path.name)
    return data


def ref(path, digest):
    return {'path': str(path), 'sha256': digest}


def put(name, obj):
    raw = (json.dumps(obj, indent=2, sort_keys=True) + '\n').encode()
    with (OUT / name).open('xb') as f:
        f.write(raw)
    return sha(raw)


def function(tree, name):
    return next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name)


def invoke_nodes(nodes, source, scope):
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(source), 'exec'), scope)


def argv_checks(ctrl_path, entry_path, root, cfg, rel, entry, runtime):
    ctrl_tree = ast.parse(pin(ctrl_path, CONTROLLER_PIN))
    entry_tree = ast.parse(pin(entry_path, 'aaefbc08459321f54a004c98cda12024cbecc8f9de0dc953e4c174ee2a72e17e'))
    controller_body = function(ctrl_tree, 'phase').body
    target = next(i for i, n in enumerate(controller_body) if isinstance(n, ast.Assign)
                  and isinstance(n.targets[0], ast.Name) and n.targets[0].id == 'argv')
    argv_nodes = controller_body[target:target + 2]
    entry_body = function(entry_tree, 'main').body
    end = next(i for i, n in enumerate(entry_body) if isinstance(n, ast.Assign)
               and isinstance(n.targets[0], ast.Name) and n.targets[0].id == 'a')
    parser_nodes = entry_body[:end + 1]
    require(isinstance(argv_nodes[1], ast.If), 'controller argv branch')
    require(any(isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'PHASES' for t in n.targets)
                and ast.literal_eval(n.value) == ('20261006', '20261007', '20261008', 'joint')
                for n in ctrl_tree.body), 'controller phase constant')
    rows = []
    for label in ('20261006', '20261007', '20261008', 'joint'):
        hist = root.parent / 'history' / (label + '.jsonl')
        scope = {'PY': runtime['python'], 'ENTRY': entry, 'cfg': cfg, 'mode': 'real', 'run': root, 'history': hist,
                 'label': label, 'release': rel, 'plan': {'release': {'sha256': 'PENDING_ISSUED_RELEASE_SHA256'}}}
        invoke_nodes(argv_nodes, ctrl_path, scope)
        argv = scope['argv']
        scope2 = {'argparse': argparse, 'SEEDS': (20261006, 20261007, 20261008), 'argv': argv[9:]}
        require(argv[8] == str(entry), 'entry argument index')
        invoke_nodes(parser_nodes, entry_path, scope2)
        args = vars(scope2['a'])
        require(args['mode'] == 'real' and args['root'] == str(root) and args['config'] == str(cfg)
                and args['launch_history'] == str(hist), 'reader argv bindings')
        if label == 'joint':
            require(args['step'] == 'joint' and args['release'] is None, 'joint argument scope')
        else:
            require(args['step'] == 'seed' and args['seed'] == int(label) and args['release'] == str(rel)
                    and args['release_sha'] == 'PENDING_ISSUED_RELEASE_SHA256', 'seed argument scope')
        rows.append({'phase': label, 'argv_from_controller_ast': argv,
                     'history': str(hist), 'stdout': str(root.parent/'capture'/(label+'.out')),
                     'stderr': str(root.parent/'capture'/(label+'.err'))})
    return rows


def main():
    cfg_raw = pin(REVIEW/'FORMAL_CONFIG.json', CONFIG_PIN)
    manifest_raw = pin(REVIEW/'FORMAL_CODE_MANIFEST.json', MANIFEST_PIN)
    review_raw = pin(REVIEW/'FORMAL_RELEASE_REVIEW.json', REVIEW_PIN)
    cfg, manifest, review = map(json.loads, (cfg_raw, manifest_raw, review_raw))
    standby = json.loads(pin(REVIEW/'STANDIN_CODE_MANIFEST.json',
                            '5378951aeaf9fc10dbcd2653c4043566a11c3fb0f1262cf1065d3610245bfef5'))
    witness = json.loads(pin(REVIEW/'SHORT_REHEARSAL_RECEIPT.json',
                             '4efb8189d79c108b4c654eba1dce37c795c8754e54ec1335a4083d2eac37f256'))
    admin = json.loads(pin(OUT/'ADMIN_READBACK_241.json',
                           'aac020f68b8844eff01a752b761f96b2ec165e0f04596ec286f14b69fff88974'))
    runtime = json.loads(pin(OUT/'RUNTIME_READBACK_241.json',
                             '84d83cf7288b5c58fff7f37960338e643d92b31bba2115664a27ef12f34a3fd7'))
    historical = T5/'cl196_womd_probe_stage0/remote_raw_hash_verification_supp01.json'
    annotation_rows = json.loads(pin(historical, ANNOTATION_RECEIPT_PIN))
    ann_path = '/mnt/evo/thsxw/womd_probe/raw/causal_labels.tfrecord'
    ann, = [v for v in annotation_rows if v.get('path') == ann_path]
    require(ann['match'] is True and ann['expected'] == ann['actual'] and ann['bytes'] == 6072957,
            'annotation historical receipt')
    proto = runtime['source_bytes']['compiled_proto']
    require(proto['matches'] and runtime['stage0_unitraj_matches'], 'label-free runtime identity')
    pin(PACKAGE/'womdr/release.py', 'eff5a314389f556c0b5c170df13d9a8495ea97ca6369108fe8335afc6d1c6e27')
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(PACKAGE))
    from womdr import release
    from womdr.receipts import REGISTERED_POPULATION

    require(cfg['population']['registered'] == REGISTERED_POPULATION, 'registered scientific population')
    require(witness['controller_exit'] == 0 and witness['match_manifest']['manifest']['sha256']
            == sha((REVIEW/'STANDIN_CODE_MANIFEST.json').read_bytes()), 'previous code match')
    for part in ('files', 'versions'):
        require(manifest[part] == standby[part], 'manifest ' + part)
    require(manifest['inputs'] == release.cfg_inputs(cfg), 'formal inputs manifest')
    require(cfg['budget'] == {'disk_bytes': 8500000000, 'ram_bytes': 25769803776}
            and 'standin_truth' not in cfg, 'formal configuration')
    root = PurePosixPath(review['run_root'])
    task = root.parent
    require(str(task) == cfg['task_root'] and root == task/'run-root' and review['mode'] == 'real',
            'formal mode and root')
    target = task/'bindings'
    final_config, final_manifest, final_release = target/'config.json', target/'CODE_MANIFEST.json', target/'RELEASE.json'
    ctrl_path = SHORT/'formal_serial_controller.py'
    for filename, digest in SUPPORT.items():
        pin(RECORDS/'cl875_a_prep_r3'/filename, digest)
    entry = task/'tools/formal_evo_entry.py'
    require(runtime['source_bytes']['entry']['sha256'] == ENTRY_PIN, 'formal entry readback')
    rows = argv_checks(ctrl_path, PACKAGE/'womdr/entry.py', root, final_config, final_release, entry, runtime)
    require(review['seed_order'] == list(release.SEEDS) and
            runtime['cl308']['seed_seals'] == cfg['noise']['seal_sha256'] and runtime['cl308']['keys_exact'],
            'seed and CL308 root membership')
    items = deepcopy(review['items'])
    require(items['final_code_freeze'][0]['sha256'] == MANIFEST_PIN, 'draft manifest link')
    item_pins = {key: {r['sha256'] for r in entries} for key, entries in items.items()}
    for seed in release.SEEDS:
        for key, digests in release.configured_digests(cfg, seed).items():
            require(set(digests) <= item_pins[key], f'seed {seed}, release item {key}')
    for key in release.PER_SEED_ITEMS:
        require(admin['credentials'][key]['seeds'] == list(release.SEEDS), 'credential seed coverage')
    for key in ('standin_pass','independent_recomputation','scorer_equivalence'):
        ident = admin['credentials'][key]['identities']
        require(ident['result']=='pass' and ident['checks_failed']==0 and type(ident['checks_total']) is int
                and ident['checks_total']>0 and ident['evidence_sha256'] in item_pins[key], key)
    require({int(k): v for k, v in admin['credentials']['checkpoints']['identities']['final_checkpoint_sha256'].items()}
            == release.REGISTERED_CHECKPOINTS, 'registered checkpoint identities')
    require(admin['credentials']['scientific_freeze']['identities']['push_commit']
            == release.SCIENTIFIC_FREEZE_COMMIT, 'historical scientific freeze')
    governing = admin['credentials']['governing_specifications']['identities']
    require(governing['reader_spec_sha256'] == release.READER_SPEC_SHA256
            and governing['addendum_sha256'] == cfg['addendum'][1]
            and governing['projection_sign'] == release.PB.release_identity()
            and {d for _, d in release.PB.evidence_files()} <= item_pins['governing_specifications'],
            'governing identity bindings')

    items['final_code_freeze'] = [ref(final_manifest, MANIFEST_PIN)]
    label_free_roots = [x for x in review['label_free_roots']
                        if x != str(task.with_name(task.name + '_short01')/'review')] + [str(target)]
    path_roots = list(map(PurePosixPath, label_free_roots))
    for protected in map(PurePosixPath, [*cfg['protected_roots'], str(PurePosixPath(ann_path).parent)]):
        require(all(r != protected and r not in protected.parents and protected not in r.parents for r in path_roots),
                'known protected root overlap')
    for entries in items.values():
        for ref_entry in entries:
            require(any(r in PurePosixPath(ref_entry['path']).parents for r in path_roots), 'item path lexical scope')

    missing_items = sorted(set(release.REQUIRED_RELEASE_ITEMS) - items.keys())
    require(missing_items == ['fresh_run_state', 'release_for_this_read'], 'missing item set')
    controller = ref(task/'control/formal_serial_controller.py', CONTROLLER_PIN)
    prepared = {
        'kind': 'CL436 unsigned pre-sign review. Blocked. This document is not a reader release.',
        'configuration_candidate': ref(final_config, CONFIG_PIN),
        'formal_release_target': ref(final_release, None),
        'formal_manifest': ref(final_manifest, MANIFEST_PIN),
        'mode': 'real',
        'run_root': str(root),
        'seed_order': list(release.SEEDS),
        'items': items,
        'proposed_label_free_roots': label_free_roots,
        'signed_label_free_inventory': ref(target/'SIGNED_INPUT_INVENTORY.json', None),
        'credential_review': {
            'final_code_freeze': {'target': ref(target/'CREDENTIAL_final_code_freeze.json', None),
                                  'item': 'final_code_freeze', 'status': None, 'date': None,
                                  'evidence_sha256': [MANIFEST_PIN],
                                  'identities': {**manifest, 'manifest_sha256': MANIFEST_PIN}},
            'release_for_this_read': {'target': ref(target/'CREDENTIAL_release_for_this_read.json', None),
                                     'item': 'release_for_this_read', 'status': None, 'date': None,
                                     'evidence_sha256': None, 'identities': {'run_root': str(root)}},
            'fresh_run_state': {'target': ref(target/'CREDENTIAL_fresh_run_state.json', None),
                                'item': 'fresh_run_state', 'status': None, 'date': None,
                                'evidence_sha256': None, 'identities': {'run_root': str(root)}},
        },
        'user_release_ruling': ref(target/'USER_RELEASE_RULING.md', None),
        'timestamp_record': ref(target/'TIMESTAMP_RECORD.md', None),
        'push_commit': None,
        'locators': None,
        'annotations': {
            'path': ann_path, 'sha256': ann['actual'], 'proto_dir': str(PurePosixPath(proto['path']).parent),
            'track_id_counts': None,
        },
        'existence_check': {'identity': 'annotation', 'path': ann_path, 'operation': 'exists_regular_file'},
        'controller_plan_review': {
            'purpose': 'CL436-issued-formal', 'mode': 'real', 'run_root': str(root),
            'phases': [r['phase'] for r in rows], 'prior_identity_claim': False,
            'config': ref(final_config, CONFIG_PIN), 'release': ref(final_release, None),
            'code_manifest': ref(final_manifest, MANIFEST_PIN), 'controller': controller,
            'entry': ref(entry, ENTRY_PIN),
            'formal_issuance': ref(target/'FORMAL_ISSUANCE.json', None),
            'support': {n: ref(task/'control'/n, h) for n, h in SUPPORT.items()},
        },
        'controller_plan_target': ref(target/'FORMAL_LAUNCH.json', None),
    }
    for name, raw in (('FORMAL_CONFIG.json', cfg_raw), ('FORMAL_CODE_MANIFEST.json', manifest_raw)):
        with (OUT / name).open('xb') as f:
            f.write(raw)
    bridge_pin = put('FORMAL_PRESIGN_REVIEW.json', prepared)
    put('EXECUTABILITY_RECEIPT.json', {
        'formal_launch_status': 'held',
        'presign_review_sha256': bridge_pin,
        'manifest_file_count': len(manifest['files']), 'manifest_versions': manifest['versions'],
        'manifest_input_count': len(manifest['inputs']), 'formal_inputs_equal_cfg_inputs': True,
        'standin_formal_code_and_versions_equal': True, 'previous_standin_match': witness['match_manifest'],
        'reused_item_digests_cover_configured_digests': True,
        'reused_credential_envelopes': len(admin['credentials']),
        'missing_reader_release_items': missing_items,
        'formal_layout': runtime['formal_layout'], 'formal_controller': runtime['formal_controller'],
        'known_protected_root_lexical_overlap': False, 'complete_protected_root_resolved_check': 'pending',
        'controller_phase_arguments_and_original_cli_parse': rows,
        'annotation_receipt': {'source': str(historical.relative_to(T5)), 'receipt_sha256': ANNOTATION_RECEIPT_PIN,
                               'bound_asset_bytes': ann['bytes'], 'bound_asset': ref(ann_path, ann['actual']),
                               'current_payload_observation': 'none'},
        'checks_requiring_later_evidence': [
            'CL250 S1 trusted track counts and S3 converted-file SHA registry',
            'complete original check_source_metadata',
            'owner-issued release credentials, exact ruling and genuine timestamp',
            'formal controller and its two support files on the final home device with final output parents',
            'full original verify_release against the issued bytes and authorized evidence',
        ],
    })


if __name__ == '__main__':
    main()
