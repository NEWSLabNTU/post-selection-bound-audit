"""Bridge rekeyed D1/proxy sources into the unchanged SHA-pinned assembler v1."""
import argparse
import hashlib
import importlib.util
import json
import sys
import time
from pathlib import Path

REKEY_SHA = '7bf40973dc8e22ed3c1f4905170668b6f64f006963251a561336d4f88f8cf6ba'
BUILDER_SHA = 'd0e200cc61041fe3af10414822fdac009ff0ceb827cb5990ef8fdad02588b783'
BRIDGE_V3_SHA = 'e6933c4620ba4d4efc1dd89d794e0a77e764359ac51c557fc5fffb41677eb04a'
SPEC_SCHEMA = 'skillformer_anchor_inventory_assemble_action_v4'


def load_rekey():
    path = Path(__file__).with_name('formal_anchor_grid_rekey_v1.py')
    if hashlib.sha256(path.read_bytes()).hexdigest() != REKEY_SHA:
        raise ValueError('rekey module SHA differs')
    spec = importlib.util.spec_from_file_location('bridge_pinned_rekey', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(spec, r):
    r.require(isinstance(spec, dict) and set(spec) == {'schema', 'contract_id', 'action_id',
        'rule', 'roles', 'normalized_source', 'timeline_certificate', 'assembler_v1', 'limits'},
        'bridge action fields differ')
    r.require(spec['schema'] == SPEC_SCHEMA and spec['contract_id'] == r.CONTRACT
              and isinstance(spec['action_id'], str) and spec['action_id'].strip(), 'bridge identity differs')
    limits = r.bounds(spec['limits'])
    deadline = time.monotonic()+limits['max_seconds']
    v1 = r.module(spec['assembler_v1'], r.ASSEMBLER_SHA, 'ideal_bridge_pinned_assembler_v1')
    r.require(spec['rule'] in v1.RULES and isinstance(spec['roles'], list) and spec['roles']
              and spec['roles'] == sorted(set(spec['roles'])) and set(spec['roles']) <= v1.ROLES,
              'bridge rule/roles differ')
    certificate = v1._read_entry(spec['timeline_certificate'], limits['max_input_bytes'], deadline, 'certificate')
    parents, index, total = v1._certificate_index(certificate, spec['roles'], limits, deadline)
    source = v1._read_entry(spec['normalized_source'], limits['max_input_bytes'], deadline, 'source', normalized=True)
    if source.get('schema') == r.RESULT_SCHEMA:
        r.require(spec['rule'] == 'FULL_TIME_RULE', 'rekeyed D1 allowed only for FULL_TIME_RULE')
        validated = r.authenticate_result(spec['normalized_source'], 'D1', spec['timeline_certificate'], limits, deadline)
        r.require(validated['parents'] == parents and validated['roles'] == spec['roles'], 'rekeyed D1 scope differs')
        rows = validated['rows']
        shadow = {'schema': v1.SOURCE_SCHEMA, 'contract_id': r.CONTRACT,
                  'rule': 'FULL_TIME_RULE', 'roles': spec['roles'], 'parents': parents, 'rows': rows,
                  'source_mode': 'SYNTHETIC_OR_PRENORMALIZED_METADATA_ONLY',
                  'server_file_read': False, 'array_read': False, 'exclusion_file_read': False}
    elif source.get('source_mode') == r.PROXY_MODE:
        r.require(spec['rule'] == 'LIDAR_PROXY' and set(source) == {
            'schema', 'contract_id', 'rule', 'roles', 'parents', 'rows', 'source_mode',
            'server_file_read', 'array_read', 'exclusion_file_read', 'grid_rekey', 'builder_tool_sha256'},
            'rekeyed proxy provenance/rule differs')
        r.require(source['server_file_read'] is True and source['array_read'] is False
                  and source['exclusion_file_read'] is False and source['builder_tool_sha256'] == BUILDER_SHA,
                  'proxy builder/provenance differs')
        validated = r.authenticate_result(source['grid_rekey'], 'D2', spec['timeline_certificate'], limits, deadline)
        r.require(validated['parents'] == parents and validated['roles'] == spec['roles'], 'rekeyed D2 scope differs')
        anchors = {(x['role'], x['parent_log'], x['grid_timestamp_us']): x['anchor_timestamp_us']
                   for x in validated['rows']}
        r.require(isinstance(source['rows'], list) and len(source['rows']) == total, 'proxy row count differs')
        for row in source['rows']:
            r.tick(deadline)
            key = (row['role'], row['parent_log'], row['grid_timestamp_us'])
            r.require(key in anchors and row['anchor_timestamp_us'] == anchors[key],
                      'proxy anchor changed relative to rekeyed D2')
        shadow = dict(source, source_mode='SYNTHETIC_OR_PRENORMALIZED_METADATA_ONLY',
                      server_file_read=False, array_read=False, exclusion_file_read=False)
        shadow.pop('grid_rekey')
        shadow.pop('builder_tool_sha256')
    else:
        # Preserve every old provenance gate by delegating legacy modes unchanged.
        path = Path(__file__).resolve().parent.parent/'POST_20261102_K_READ_TOOLS_V1/formal_anchor_inventory_assemble_v3.py'
        old = r.module({'path': str(path), 'sha256': BRIDGE_V3_SHA}, BRIDGE_V3_SHA, 'ideal_legacy_bridge_v3')
        return old.run(spec, v1)
    rows = v1._validate_source(shadow, spec['rule'], spec['roles'], parents, index, total, limits, deadline)
    output = r.canonical({'schema': v1.INVENTORY_SCHEMA, 'contract_id': r.CONTRACT,
                          'rule': spec['rule'], 'roles': spec['roles'], 'parents': parents, 'rows': rows})
    r.require(len(output) <= limits['max_output_bytes'], 'bridge output byte limit exceeded')
    r.tick(deadline)
    return output


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--spec', type=Path, required=True)
    p.add_argument('--spec-sha256', required=True)
    args = p.parse_args(argv)
    try:
        r = load_rekey()
        spec = r.read_json({'path': str(args.spec.resolve()), 'sha256': args.spec_sha256}, r.MAX_SPEC, time.monotonic()+30)
        output = run(spec, r)
    except (ValueError, OSError, KeyError, TypeError, ImportError) as exc:
        print('REFUSED: '+str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(output)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
