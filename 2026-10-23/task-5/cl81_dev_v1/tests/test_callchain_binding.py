"""CL v0.81 P1(a): call-chain binding on the production base_dataset.

1. Derivation: vendored upstream base_dataset.py (CRLF copy, LF-normalised = dbb15c61) + worker patch 2464fb2d
   (Task E v0_10) -> must be byte-identical to the bound c190bd89; the difference to upstream must be exactly
   patched lines 65-67 (upstream line 65).
2. The executed module is the insert-only provenance copy 8eb457b6 (run_full_autobot_h5 installs it under the module
   name W imports): every c190 line must survive unchanged; the cited line numbers are mapped into it.
3. Real code, stubbed environment (rehearsal_env stand-ins for h5py / metadrive / scenarionet / omegaconf / hydra, as
   in CL v0.75): BaseDataset.postprocess(None) -> exception text; the real process_data_chunk loop with
   ds.preprocess replaced by a stub internal format and read_scenario replaced by a stub (the only replacements), so
   process() -> get_interested_agents() hits the empty-candidate path; stdout/stderr captured exactly like
   run_full_autobot_h5 L265-267 (one StringIO).  Run for both c190bd89 and 8eb457b6, each in its own subprocess.
Nothing is written outside a temporary directory; python -B."""
import difflib
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = Path(r'D:\Codex\2026-10-23\task-5')
NL = Path(r'D:\Codex\NewsLab RTX5090\数据集')
UPSTREAM_CRLF = NL / r'writer_adapter_2026-10-22\vendor\UniTraj\unitraj\datasets\base_dataset.py'
PATCH = NL / r'research_execution_2026-10-23\task_E\v0_10\patches\base_dataset_explicit_workers.patch'
BOUND = T5 / r'task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py'
PROV = T5 / r'cl61_h5_contract\stage0\code\base_dataset_provenance.py'
SHA = {'upstream_lf': 'dbb15c61d89fbf167f6fd229a5b953cf485b6ac91a9e96eec02bf6fe19c91907',
       'patch': '2464fb2d6412e2dc37157803db0e87ce5289eab1813ac4d525038eb099cef2f2',
       'bound': 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3',
       'prov': '8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6',
       'common_utils': 'f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a'}
CITED = {  # c190bd89 line -> expected text fragment
    111: 'def process_data_chunk(self, worker_index):', 124: 'try:', 125: 'output = self.preprocess(scenario)',
    127: 'output = self.process(output)', 129: 'output = self.postprocess(output)', 131: 'except Exception as e:',
    132: "print('Warning: {} in {}'.format(e, file_name))", 133: 'output = None', 135: 'if output is None: continue',
    350: 'def process(self, internal_format):', 367: 'center_objects, track_index_to_predict = self.get_interested_agents(',
    373: 'if center_objects is None: return None', 462: 'def postprocess(self, output):',
    465: 'get_kalman_difficulty(output)', 652: 'def get_interested_agents(self,',
    660: "if obj_trajs_full[obj_idx, current_time_index, -1] == 0:",
    661: "print(f'Warning: obj_idx={obj_idx} is not valid at time step {current_time_index}, scene_id={scene_id}')",
    663: 'if obj_types[obj_idx] not in selected_type:',
    664: "print(f'Warning: object type in data is not a selected type for scene_id={scene_id}')",
    669: 'if len(center_objects_list) == 0:',
    670: "print(f'Warning: no center objects at time step {current_time_index}, scene_id={scene_id}')",
    671: 'return None, []', 315: "ret['current_time_index'] = self.config['past_len'] - 1",
    993: 'def trajectory_filter(self, data):', 1033: 'return tracks_to_preidct'}

RUNNER = r'''
import contextlib, io, json, os, pickle, sys, types
stubs, uroot, work, cache = sys.argv[1:5]
sys.path[:0] = [stubs, uroot]
for name, path in (('unitraj', uroot + '/unitraj'), ('unitraj.datasets', uroot + '/unitraj/datasets')):
    m = types.ModuleType(name); m.__path__, m.__package__ = [path], name; sys.modules[name] = m
import numpy as np
import unitraj.datasets.base_dataset as base
out = {'module_file_sha256': __import__('hashlib').sha256(open(base.__file__, 'rb').read()).hexdigest()}
ds = base.BaseDataset.__new__(base.BaseDataset)
ds.config = {'object_type': ['VEHICLE'], 'past_len': 21}
ds.cache_path, ds.is_validation, ds.starting_frame = cache, False, 0
# (1) postprocess(None)
try:
    ds.postprocess(None)
    out['postprocess_none'] = {'raised': False}
except Exception as exc:
    out['postprocess_none'] = {'raised': True, 'type': type(exc).__name__, 'text': str(exc)}
# (2) the real process_data_chunk loop; only preprocess and read_scenario are replaced
SCEN = {'S_EMPTY': 'aaaaaaaaaaaaaaaa', 'S_INVALID': 'bbbbbbbbbbbbbbbb', 'S_TYPE': 'cccccccccccccccc'}
def internal(kind):
    sid = SCEN[kind]
    trajs = np.zeros((2, 81, 10), dtype=np.float32)
    trajs[:, :, -1] = 1.0
    if kind == 'S_INVALID':
        trajs[0, 20, -1] = 0.0
    types_ = [1, 1] if kind != 'S_TYPE' else [2, 1]   # unitraj types: 1 VEHICLE, 2 PEDESTRIAN
    tti = [] if kind == 'S_EMPTY' else [0]
    return {'scenario_id': sid, 'sdc_track_index': 0, 'current_time_index': 20, 'timestamps_seconds': list(np.arange(81) * 0.1),
            'track_infos': {'object_id': ['ego', 'x'], 'object_type': types_, 'trajs': trajs},
            'tracks_to_predict': {'track_index': tti}}
names = ['sd_nuplan_v1.1_%s.pkl' % SCEN[k] for k in ('S_EMPTY', 'S_INVALID', 'S_TYPE')]
kinds = dict(zip(names, ('S_EMPTY', 'S_INVALID', 'S_TYPE')))
base.read_scenario = lambda data_path, mapping, file_name: {'file_name': file_name}
ds.preprocess = lambda scenario: internal(kinds[scenario['file_name']])
class F:
    def __init__(self, *a, **k): pass
    def __enter__(self): return self
    def __exit__(self, *a): return False
    def create_group(self, n): raise AssertionError('no record expected')
base.h5py = types.SimpleNamespace(File=F)
os.makedirs(os.path.join(work, 'tmp'), exist_ok=True)
pickle.dump(('root', {n: '.' for n in names}, names, 'dev-v1_sample'), open(os.path.join(work, 'tmp', '0.pkl'), 'wb'))
os.chdir(work)
log = io.StringIO()
with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
    result = ds.process_data_chunk(0)
out['file_list'] = result
out['native_log_lines'] = log.getvalue().splitlines()
print(json.dumps(out))
'''


def sha(b):
    return hashlib.sha256(b).hexdigest()


def apply_unified(text_lines, patch_text):
    """Minimal single-file unified-diff application with offset search (enough for this one-hunk patch)."""
    out, hunks = list(text_lines), []
    lines = patch_text.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].startswith('@@'):
            body = []
            i += 1
            while i < len(lines) and not lines[i].startswith('@@'):
                body.append(lines[i])
                i += 1
            hunks.append(body)
        else:
            i += 1
    applied = []
    for body in hunks:
        old = [l[1:] for l in body if l[:1] in (' ', '-')]
        new = [l[1:] for l in body if l[:1] in (' ', '+')]
        pos = [k for k in range(len(out) - len(old) + 1) if out[k:k + len(old)] == old]
        if len(pos) != 1:
            raise ValueError('hunk context found %d times' % len(pos))
        out[pos[0]:pos[0] + len(old)] = new
        applied.append(pos[0] + 1)
    return out, applied


def main():
    res, ok = {}, True
    up_lf = UPSTREAM_CRLF.read_bytes().replace(b'\r\n', b'\n')
    patch = PATCH.read_bytes()
    bound, prov = BOUND.read_bytes(), PROV.read_bytes()
    res['input_sha'] = {'upstream_crlf_file': sha(UPSTREAM_CRLF.read_bytes()), 'upstream_lf': sha(up_lf), 'patch': sha(patch),
                        'bound': sha(bound), 'provenance_copy': sha(prov)}
    ok &= (sha(up_lf), sha(patch), sha(bound), sha(prov)) == (SHA['upstream_lf'], SHA['patch'], SHA['bound'], SHA['prov'])
    up_lines = up_lf.decode('utf-8').split('\n')
    derived, starts = apply_unified(up_lines, patch.decode('utf-8'))
    derived_b = '\n'.join(derived).encode('utf-8')
    sm = difflib.SequenceMatcher(a=up_lines, b=derived, autojunk=False)
    ops = [(t, i1 + 1, i2, j1 + 1, j2) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal']
    res['derivation'] = {'hunk_context_start_line_in_upstream': starts, 'derived_sha256': sha(derived_b),
                         'derived_equals_bound': derived_b == bound,
                         'diff_ops_upstream_to_derived': ops,
                         'patched_lines_65_67': derived[64:67], 'upstream_line_65': up_lines[64]}
    ok &= derived_b == bound and ops == [('replace', 65, 65, 65, 67)]
    # cited lines in c190 and their position in the provenance copy (insert-only)
    b_lines, p_lines = bound.decode('utf-8').split('\n'), prov.decode('utf-8').split('\n')
    sm2 = difflib.SequenceMatcher(a=b_lines, b=p_lines, autojunk=False)
    kinds = sorted({t for t, *_ in sm2.get_opcodes() if t != 'equal'})
    inserted = [l for t, i1, i2, j1, j2 in sm2.get_opcodes() if t == 'insert' for l in p_lines[j1:j2]]
    mapping = {}
    for t, i1, i2, j1, j2 in sm2.get_opcodes():
        if t == 'equal':
            for k in range(i2 - i1):
                mapping[i1 + k + 1] = j1 + k + 1
    cited = {}
    for n, frag in CITED.items():
        cited[n] = {'c190_text': b_lines[n - 1].strip(), 'c190_ok': frag in b_lines[n - 1],
                    'prov_line': mapping.get(n), 'prov_text_equal': mapping.get(n) is not None and p_lines[mapping[n] - 1] == b_lines[n - 1]}
    res['provenance_copy'] = {'diff_kinds_c190_to_8eb457b6': kinds, 'inserted_lines': len(inserted),
                              'all_inserted_marked': all('CL61-PROVENANCE' in l for l in inserted if l.strip()),
                              'cited_lines': cited}
    ok &= kinds == ['insert'] and all(v['c190_ok'] and v['prov_text_equal'] for v in cited.values())
    # real-code runs
    sys.path.insert(0, str(T5 / r'cl75_driver_v4\tests'))
    import rehearsal_env as RE  # read-only import, -B
    res['common_utils_sha256'] = sha((RE.SRC / 'unitraj/datasets/common_utils.py').read_bytes())
    ok &= res['common_utils_sha256'] == SHA['common_utils']
    tmp = Path(tempfile.mkdtemp(prefix='cl81_chain_'))
    try:
        stubs = RE.build_stubs(tmp / 'stubs')
        runs = {}
        for label, src in (('c190bd89', BOUND), ('provenance_8eb457b6', PROV)):
            u = RE.build_unitraj(tmp / ('u_' + label))
            shutil.copy(src, u / 'unitraj/datasets/base_dataset.py')
            work, cache = tmp / ('work_' + label), tmp / ('cache_' + label)
            work.mkdir()
            cache.mkdir()
            cp = subprocess.run([sys.executable, '-B', '-c', RUNNER, str(stubs), str(u), str(work), str(cache)],
                                capture_output=True, text=True, timeout=600)
            if cp.returncode != 0:
                runs[label] = {'returncode': cp.returncode, 'stderr': cp.stderr[-3000:]}
                ok = False
                continue
            r = json.loads(cp.stdout.strip().splitlines()[-1])
            lines = r['native_log_lines']
            want = ['0/3 data processed',
                    'Warning: no center objects at time step 20, scene_id=aaaaaaaaaaaaaaaa',
                    "Warning: 'NoneType' object is not iterable in sd_nuplan_v1.1_aaaaaaaaaaaaaaaa.pkl",
                    '1/3 data processed',
                    'Warning: obj_idx=0 is not valid at time step 20, scene_id=bbbbbbbbbbbbbbbb',
                    'Warning: no center objects at time step 20, scene_id=bbbbbbbbbbbbbbbb',
                    "Warning: 'NoneType' object is not iterable in sd_nuplan_v1.1_bbbbbbbbbbbbbbbb.pkl",
                    '2/3 data processed',
                    'Warning: object type in data is not a selected type for scene_id=cccccccccccccccc',
                    'Warning: no center objects at time step 20, scene_id=cccccccccccccccc',
                    "Warning: 'NoneType' object is not iterable in sd_nuplan_v1.1_cccccccccccccccc.pkl"]
            r['as_expected'] = (r['module_file_sha256'] == (SHA['bound'] if label == 'c190bd89' else SHA['prov'])
                                and r['postprocess_none'] == {'raised': True, 'type': 'TypeError',
                                                              'text': "'NoneType' object is not iterable"}
                                and lines == want and r['file_list'] == {})
            r['order_no_center_before_nonetype'] = all(
                lines.index('Warning: no center objects at time step 20, scene_id=%s' % s)
                < lines.index("Warning: 'NoneType' object is not iterable in sd_nuplan_v1.1_%s.pkl" % s)
                for s in ('aaaaaaaaaaaaaaaa', 'bbbbbbbbbbbbbbbb', 'cccccccccccccccc'))
            runs[label] = r
            ok &= r['as_expected'] and r['order_no_center_before_nonetype']
            if label == 'provenance_8eb457b6':
                pj = cache / 'provenance.jsonl'
                r['provenance_jsonl_bytes'] = pj.stat().st_size if pj.exists() else None
        res['real_code_runs'] = runs
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    res['conclusion_wording'] = 'the call chain holds on the bound source (c190bd89 and the executed insert-only copy 8eb457b6)'
    res['status'] = 'PASS' if ok else 'FAIL'
    print(json.dumps(res, indent=1, ensure_ascii=False, default=str))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
