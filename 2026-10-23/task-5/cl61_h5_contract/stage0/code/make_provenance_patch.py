"""Build base_dataset_provenance.py from the bound base_dataset.py (c190bd89...) by insert-only edits.

Every inserted line ends with `# CL61-PROVENANCE`; removing those lines gives back the original
file byte-for-byte (asserted below)."""
import difflib
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = Path(r'D:\Codex\2026-10-23\task-5\readonly_consumer_binding_20261026\originals\project\unitraj\datasets\base_dataset.py')
SOURCE_SHA = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
TAG = '  # CL61-PROVENANCE'

raw = SOURCE.read_bytes()
assert hashlib.sha256(raw).hexdigest() == SOURCE_SHA
original = raw.decode('utf-8')
lines = original.split('\n')


def insert(anchor, new_lines, before=False):
    hits = [i for i, line in enumerate(lines) if line == anchor]
    assert len(hits) == 1, (anchor, hits)
    at = hits[0] if before else hits[0] + 1
    lines[at:at] = [line + TAG for line in new_lines]


# process_data_chunk: provenance.jsonl next to the H5 (exclusive create), one line per written group.
insert("        hdf5_path = os.path.join(self.cache_path, f'{worker_index}.h5')",
       ["        provenance = open(os.path.join(self.cache_path, 'provenance.jsonl'), 'x', encoding='utf-8')"])
insert("                scenario = read_scenario(data_path, mapping, file_name)",
       ["                self._cl61_slots = None"])
insert("                if output is None: continue",
       ["                cl61_slots = _cl61_take_slots(self, len(output))"])
insert("                    file_list[grp_name] = file_info",
       ["                    _cl61_write_line(provenance, grp_name, record, cl61_slots[i])"])
insert("        return file_list", ["        provenance.close()"], before=True)
# process: keep the scene's object ids for the slot mapping.
insert("        track_infos = info['track_infos']",
       ["        self._cl61_object_ids = list(track_infos['object_id'])"])
# get_agent_data: slot -> original object id, right after the native top-k (unchanged).
insert("        topk_idxs = np.argsort(object_dist_to_center, axis=-1)[:, :max_num_agents]",
       ["        self._cl61_slots = _cl61_slot_rows(self, valid_past_mask, topk_idxs, track_index_to_predict, max_num_agents)"])

HELPERS = '''
def _cl61_slot_rows(ds, valid_past_mask, topk_idxs, track_index_to_predict, max_num_agents):
    """Side list only: slot -> original object id from the native top-k indices, padding -> None."""
    ids = getattr(ds, '_cl61_object_ids', None)
    if ids is None:
        raise RuntimeError('CL61 provenance: scene object ids unavailable')
    kept = np.nonzero(valid_past_mask)[0]
    rows = []
    for center, row in enumerate(topk_idxs):
        original = [int(kept[j]) for j in row]
        rows.append({'slot_object_ids': [str(ids[j]) for j in original] + [None] * (max_num_agents - len(original)),
                     'n_valid_slots': len(original),
                     'center_object_id': str(ids[int(track_index_to_predict[center])])})
    return rows

def _cl61_take_slots(ds, count):
    rows, ds._cl61_slots = getattr(ds, '_cl61_slots', None), None
    if rows is None or len(rows) != count:
        raise RuntimeError('CL61 provenance: side list missing or record count differs')
    return rows

def _cl61_write_line(handle, group_name, record, row):
    import json
    center = str(record['center_objects_id'])
    if center != row['center_object_id']:
        raise RuntimeError('CL61 provenance: side list center differs from record center_objects_id')
    handle.write(json.dumps({'group_name': group_name, 'scenario_id': str(record['scenario_id']),
                             'center_objects_id': center, 'slot_object_ids': row['slot_object_ids'],
                             'n_valid_slots': row['n_valid_slots']}, sort_keys=True) + '\\n')'''
assert lines[-1] == ''
lines[-1:-1] = [line + TAG for line in HELPERS.split('\n')]
patched = '\n'.join(lines)

kept = '\n'.join(line for line in patched.split('\n') if not line.endswith(TAG))
assert kept == original, 'patch is not insert-only'
diff = ''.join(difflib.unified_diff(original.splitlines(True), patched.splitlines(True),
                                    'base_dataset.py (c190bd89)', 'base_dataset_provenance.py'))
assert not [l for l in diff.splitlines() if l.startswith('-') and not l.startswith('---')]
(HERE / 'base_dataset_provenance.py').write_bytes(patched.encode('utf-8'))
(HERE / 'PROVENANCE_PATCH.diff').write_bytes(diff.encode('utf-8'))
print(hashlib.sha256(patched.encode('utf-8')).hexdigest(), len(diff.splitlines()))
