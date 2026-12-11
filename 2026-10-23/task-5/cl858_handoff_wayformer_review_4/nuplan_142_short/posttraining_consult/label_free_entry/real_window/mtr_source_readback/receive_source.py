"""Receive the delivered partial packet without converting it to native MTR input."""
import hashlib
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
import numpy as np

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'source_export'
sys.path.insert(0, str(HERE.parent.parent / 'work'))
import entry


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def main():
    handoff = SOURCE / 'HANDOFF.md'
    if sha(handoff) != '4d1864ea47de9a5adb626e02e1109317e3edc1ab259152087b442f166198cfc1':
        raise ValueError('handoff differs from received publication')
    receipts = sorted(SOURCE.glob('CLAIMS_HANDOFF*.txt'), key=lambda p: p.stat().st_mtime_ns)
    receipt = receipts[-1].read_text(encoding='utf-8')
    if not receipt.rstrip().endswith('RESULT: PASS') or 'draft sha256 after fill: ' + sha(handoff) not in receipt:
        raise ValueError('no exact-text PASS receipt')
    manifest = SOURCE / 'PACKET_MANIFEST.json'
    text = handoff.read_text(encoding='utf-8')
    if not re.search(r'C03 \| sha \| [^\n]+ \| ' + sha(manifest), text):
        raise ValueError('manifest is not bound by this handoff')
    checked = []
    for name, record in read(manifest)['files'].items():
        path = (SOURCE / name).resolve()
        if SOURCE.resolve() not in path.parents:
            raise ValueError('manifest escaped packet')
        if path.stat().st_size != record['bytes'] or sha(path) != record['sha256']:
            raise ValueError('packet file differs: ' + name)
        checked.append(name)
    index, = read(SOURCE / 'CACHE_INDEX_SELECTED.json')['windows']
    window = read(SOURCE / 'WINDOW.json')
    provenance = read(SOURCE / 'NATIVE_SLOT_PROVENANCE.json')['selected'][0]['fields']
    prior = read(HERE.parent / 'run_01/READBACK.json')
    if index['slot_ids'] != provenance['slot_object_ids']:
        raise ValueError('deployed slot identity differs from delivered cache')
    if window['key'] != prior['key'] or window['action']['action_key'] != prior['replacement_action_key']:
        raise ValueError('different window or action')
    if (index['slot_ids'][1] != window['action']['remove_id'] or
            index['candidate_ids'][0] != window['action']['insert_id']):
        raise ValueError('named object is not the designated source row')
    source_sha = sha(SOURCE / 'CACHED_HISTORY_INPUTS.npz')
    if source_sha != prior['source_shard_sha256']:
        raise ValueError('previous cached-row evidence cannot be reused at changed bytes')
    with np.load(SOURCE / 'CACHED_HISTORY_INPUTS.npz', allow_pickle=False) as z:
        fields = {p + f for p in ('s0_', 'cand_') for f in entry.AGENT_FIELDS}
        maps = {'map_polylines', 'map_polylines_mask', 'track_index_to_predict'}
        if set(z.files) != fields | maps:
            raise ValueError('unexpected packet array schema')
        arrays = {('w_' + k if k in maps else k): z[k] for k in z.files}
        missing = sorted(entry.INPUT_FIELDS - arrays.keys())
        # Exercise the existing receiver's schema boundary. It rejects before
        # accessing missing metadata or constructing a model.
        try:
            entry.validate_window({}, arrays)
        except ValueError as exc:
            refusal = str(exc)
        else:
            raise ValueError('partial packet unexpectedly admitted')
        shapes = {k: list(v.shape) for k, v in arrays.items()}
    binding = read(HERE / 'CONFIG_BINDING.json')
    result = dict(status='PARTIAL_SOURCE_RECEIVED; NATIVE_MTR_INPUT_AND_PREDICTION_OPEN',
                  source_handoff_sha256=sha(handoff), packet_manifest_sha256=sha(manifest),
                  checked_files=checked, native_slot_provenance_matches=True,
                  cached_history_unchanged=True, prior_readback_sha256=sha(HERE.parent / 'run_01/READBACK.json'),
                  action=window['action'], key=window['key'], shapes=shapes,
                  cached_replacement_digest=prior['replacement']['agent_tensor_sha256'],
                  reused_four_field_readback=prior['fields'],
                  formal_config_sha256=binding['formal_config_sha256'],
                  config_binding_sha256=sha(HERE / 'CONFIG_BINDING.json'),
                  missing_array_keys=missing, existing_entry_refusal=refusal,
                  original_source_order=window['source_order'],
                  actual_timestamps=window['time']['per_frame_timestamps_us'],
                  absolute_anchor_pose=window['target']['absolute_anchor_pose'],
                  complete_static_map=window['map']['complete_static_map'],
                  native_MTR_membership_comparison='UNAVAILABLE: cannot infer equality or difference',
                  predictions_written=False, standin_forward_executed=False, labels_read=False,
                  invocation=sys.argv)
    (HERE / 'SOURCE_RECEIPT.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: result[k] for k in ('status', 'native_slot_provenance_matches',
          'cached_history_unchanged', 'missing_array_keys', 'existing_entry_refusal', 'predictions_written')}, indent=2))


if __name__ == '__main__':
    main()
