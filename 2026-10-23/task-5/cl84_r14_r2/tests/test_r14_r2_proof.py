"""CL v0.84 P1: tests of the R14-r2 source proof paths (tools/r14_r2_proof.py).  The real bound copies must give
CLOSED for both proofs; each variant (a modified copy in a temporary directory, never the bound files) must open
exactly the link it targets and leave every other link closed."""
import hashlib
import json
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
import r14_r2_proof as P  # noqa: E402

NS_PRINT = "                print(f'Warning: object type in data is not a selected type for scene_id={scene_id}')"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def variant(tmp, label, key, old, new, count=1, keep_expected=False, read_config=None):
    files = dict(P.DEFAULT_FILES)
    expected = P.expected_from_config(json.loads(P.V4_CONFIG.read_text(encoding='utf-8')))
    rc = P.READ_CONFIG
    if key == 'read_config':
        text = rc.read_text(encoding='utf-8')
        assert text.count(old) == count, (label, text.count(old))
        rc = Path(tmp) / (label + '_autobot_read_config.json')
        rc.write_text(text.replace(old, new), encoding='utf-8')
        expected['read_config'] = sha(rc)
    else:
        path, binding, role = files[key]
        text = Path(path).read_bytes().decode('utf-8')
        assert text.count(old) == count, (label, text.count(old))
        dst = Path(tmp) / label / Path(key).name
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(text.replace(old, new).encode('utf-8'))
        files[key] = (dst, binding, role)
        if not keep_expected and key in expected:
            expected[key] = sha(dst)
    return P.build(files=files, expected=expected, read_config=rc, sweep=False)


def open_links(doc):
    return sorted(set(doc['type_condition_proof']['open_links']) | set(doc['context_code_proof']['open_links']))


def main():
    before = {k: sha(v[0]) for k, v in P.DEFAULT_FILES.items()}
    before['read_config'] = sha(P.READ_CONFIG)
    real = P.build(sweep=False)
    cases = {'real_bound_copies': {'want_open': [], 'got_open': open_links(real),
                                   'type': real['type_condition_proof']['status'],
                                   'context': real['context_code_proof']['status']}}
    specs = [
        ('second_print_site_in_common_utils', 'unitraj/datasets/common_utils.py', 'import math\n',
         "import math\n\n\ndef _cl84_probe(scene_id):\n    print(f'Warning: object type in data is not a selected type "
         "for scene_id={scene_id}')\n", ['T1_unique_print_site', 'T2_branch'], {}),  # T2 checks the one site T1 names
        ('branch_tests_in_selected', 'base_dataset_provenance.py', 'if obj_types[obj_idx] not in selected_type:',
         'if obj_types[obj_idx] in selected_type:', ['T2_branch'], {}),
        ('print_moved_to_validity_branch', 'base_dataset_provenance.py',
         "                print(f'Warning: obj_idx={obj_idx} is not valid at time step {current_time_index}, "
         "scene_id={scene_id}')\n", NS_PRINT + '\n', ['T1_unique_print_site', 'T2_branch'], {}),
        ('selected_type_reassigned', 'base_dataset_provenance.py',
         '        selected_type = [object_type[x] for x in selected_type]\n',
         '        selected_type = [object_type[x] for x in selected_type]\n        selected_type = list(object_type.values())\n',
         ['T3_selected_set'], {}),
        ('read_config_object_type_differs', 'read_config', '"VEHICLE"', '"VEHICLE", "PEDESTRIAN"',
         ['T4_configured_set'], {}),
        ('CONFIG_mutated_in_E', 'E/run_dynamic_autobot_sample.py', "READ_CONFIG_SHA = '",
         "def _cl84_probe():\n    CONFIG['object_type'] = ['PEDESTRIAN']\n\n\nREAD_CONFIG_SHA = '",
         ['T4_configured_set'], {}),
        ('second_process_data_chunk_call', 'E/run_dynamic_autobot_sample.py', '        return ds.process_data_chunk(0)\n',
         '        ds.process_data_chunk(1)\n        return ds.process_data_chunk(0)\n', ['C1_single_call_no_workers'], {}),
        ('pool_in_native_write', 'E/run_dynamic_autobot_sample.py', '        return ds.process_data_chunk(0)\n',
         '        import multiprocessing\n        return multiprocessing.Pool(1).map(ds.process_data_chunk, [0])\n',
         ['C1_single_call_no_workers'], {}),
        ('stderr_not_into_log', 'run_full_autobot_h5.py', 'contextlib.redirect_stdout(log), contextlib.redirect_stderr(log)',
         'contextlib.redirect_stdout(log)', ['C3_one_log_stream'], {}),
        ('scenario_id_guard_removed', 'run_full_autobot_h5.py',
         "        if str(scenario['metadata']['scenario_id']) != row['scenario_id']:\n",
         '        if False:\n', ['C4_scene_id_binding', 'T6_scene_id_binding'], {}),
        ('read_inside_swallowing_try', 'base_dataset_provenance.py',
         "                scenario = read_scenario(data_path, mapping, file_name)\n",
         "                try:\n                    scenario = read_scenario(data_path, mapping, file_name)\n"
         "                except Exception:\n                    continue\n",
         ['C4_scene_id_binding', 'T6_scene_id_binding'], {}),
        ('bound_file_bytes_differ', 'base_dataset_provenance.py', 'import os\n', 'import os  # changed\n',
         ['T0_sha_bound'], {'keep_expected': True}),
    ]
    with tempfile.TemporaryDirectory(prefix='cl84_proof_') as tmp:
        for label, key, old, new, want, kw in specs:
            doc = variant(tmp, label, key, old, new, **kw)
            cases[label] = {'file': key, 'want_open': sorted(want), 'got_open': open_links(doc),
                            'type': doc['type_condition_proof']['status'],
                            'context': doc['context_code_proof']['status']}
    for v in cases.values():
        v['ok'] = v['want_open'] == v['got_open']
    after = {k: sha(v[0]) for k, v in P.DEFAULT_FILES.items()}
    after['read_config'] = sha(P.READ_CONFIG)
    summary = {'status': 'PASS' if all(v['ok'] for v in cases.values()) and before == after else 'FAIL',
               'cases': len(cases), 'as_expected': sum(v['ok'] for v in cases.values()),
               'bound_files_unchanged': before == after,
               'real': {'type_condition_proof': real['type_condition_proof']['status'],
                        'context_code_proof': real['context_code_proof']['status'],
                        'print_site': real['type_condition_proof']['print_site']}}
    print(json.dumps({'summary': summary, 'cases': cases}, indent=1, ensure_ascii=False))
    return 0 if summary['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
