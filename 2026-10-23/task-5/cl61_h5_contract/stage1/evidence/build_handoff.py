"""Assemble stage1/HANDOFF.json from the evidence (local only)."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
S1 = HERE.parent


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p): return json.loads(Path(p).read_text(encoding='utf-8'))


final = {}
for line in (HERE / 'final/stdout.jsonl').read_text(encoding='utf-8').splitlines():
    row = json.loads(line)
    final.setdefault(row['kind'], []).append(row)
launch = {json.loads(l)['kind']: json.loads(l) for l in (HERE / 'launch/stdout.jsonl').read_text(encoding='utf-8').splitlines()}
d = load(HERE / 'final/files/control/D_PARENT_RECEIPT.json')
gate = load(HERE / 'final/files/product/gate_report.json')
ver = load(HERE / 'final/files/product/verification.json')
wrx = load(HERE / 'final/files/product/supervisor_receipt.json')
vrx = load(HERE / 'final/files/product/supervisor_receipt_verify.json')
steps = {s['step']: s for s in d['steps']}
g = steps['budget_four_gates']['result']
ab = g['stages']['autobot_h5']
h5 = next(e for e in wrx['product_listing'] if e['rel'] == '0.h5')['size']
listing = {L['label']: L for L in final['listing']}
handoff = {
    'schema': 'cl62-stage1-handoff-v1', 'status': 'HELD_CLOSED', 'driver_status': d['status'], 'failure': d['failure'],
    'prompt_sha256': '15a36756a8980ffbea78fb9e11f81d9dcf62e3c8dde19ae4aa03c2bb1d202e0d',
    'config_sha256': launch['driver_started']['argv'][-1], 'ledger_token': d['token'], 'reservation_bytes': d['reservation_bytes'],
    'budget_four_gates': {'as_run': {k: g[k] for k in ('passed', 'free', 'all_unique_unwritten', 'future', 'next',
                                                       'projected_realtime_free', 'projected_completion_free', 'gates')},
                          'autobot_h5_as_run': ab,
                          'inflight_parts': d['stage1']['status_calls'][0],
                          'including_this_batch': {
                              'completion_free': g['free'] - g['all_unique_unwritten'] - g['next'] - g['future'],
                              'autobot_h5_total': ab['committed'] + ab['reserved'] + ab['fixed'] + ab['next'] + ab['future']}},
    'criteria': {
        '1_inputs': {'scene_reads_verified': gate['scene_reads_verified'], 'scenes': gate['scenes']},
        '2_write': {'provenance': gate['provenance'], 'checker': gate['checker'], 'checker_returncode': gate['checker_returncode'],
                    'gate_status': gate['status'], 'h5': gate['h5']},
        '3_resources': {'write': {'cgroup_final': wrx['cgroup_final'], 'sampled': wrx['sampled']},
                        'verify': {'cgroup_final': vrx['cgroup_final'], 'sampled': vrx['sampled']},
                        'product_files': listing['product']['files'], 'product_allocated': listing['product']['allocated']},
        '4_readback': {'census': ver['census'], 'census_status': ver['census_status'],
                       'sample_comparison': ver['sample_comparison'], 'status': ver['status']},
        '5_commit': 'not reached',
        '6_failure_path': {'hold': steps['hold']['result'], 'close_held': steps['close_held']['result'],
                           'exit_proofs': {'WRITE': steps['exit_proof_WRITE']['result'], 'VERIFY': steps['exit_proof_VERIFY']['result']}},
    },
    'timing': {'write_shell_seconds': (d['runs']['WRITE']['ended_unix_ns'] - d['runs']['WRITE']['started_unix_ns']) / 1e9,
               'write_worker_seconds': (wrx['worker_end_unix_ns'] - wrx['worker_start_unix_ns']) / 1e9,
               'verify_shell_seconds': (d['runs']['VERIFY']['ended_unix_ns'] - d['runs']['VERIFY']['started_unix_ns']) / 1e9,
               'verify_worker_seconds': (vrx['worker_end_unix_ns'] - vrx['worker_start_unix_ns']) / 1e9,
               'driver_elapsed_seconds': d['elapsed_seconds']},
    'h5_bytes': h5, 'targets': 41600, 'bytes_per_target': {'numerator': h5, 'denominator': 41600},
    'old_held': d['stage1']['old_held'], 'naming_trace': d['stage1']['naming_trace'],
    'commit_tokens': {'recordings': d['stage1']['commit_tokens']['recordings'], 'index': d['stage1']['commit_tokens']['index'],
                      'states': sorted(set(d['stage1']['commit_tokens']['states'].values()))},
    'driver_detach': {k: launch['driver_started'][k] for k in ('pid', 'stat', 'ppid_is_1', 'own_sid')},
    'loginctl': {'launch': launch['loginctl_at_launch'], 'end': final['loginctl_at_end'][0]},
    'code_dir_unbilled_fixed_overhead': {k: listing['code'][k] for k in ('root', 'files', 'logical', 'allocated')},
    'ledger_after': final['ledger'][0],
    'server_files_left': {k: {'root': v['root'], 'files': v['files'], 'logical': v['logical'], 'allocated': v['allocated'],
                              'entries': [{x: e[x] for x in ('rel', 'type', 'size', 'sha256')} for e in v['entries']]}
                          for k, v in listing.items()},
    'polls': [load(p) for p in sorted((HERE / 'polls').glob('poll_*.json'))],
    'not_known': ['which keys/records make up the 273 signature mismatches (verification.json records only the count)'],
}
raw = json.dumps(handoff, ensure_ascii=False, indent=1, default=str).encode('utf-8')
(S1 / 'HANDOFF.json').write_bytes(raw)
print(sha(S1 / 'HANDOFF.json'))
print(json.dumps({k: handoff[k] for k in ('timing', 'h5_bytes')}, indent=0))
print(json.dumps(handoff['budget_four_gates']['including_this_batch']))
