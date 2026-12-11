nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES=''
nice -n 19 python3 -B - <<'PY'
import hashlib,json,pathlib
root=pathlib.Path('/mnt/evo/thsxw/womd_probe/stage0')
p=root/'label_join_summary.json'
s=json.loads(p.read_text())
assert s['duplicate_scenario_records']==0
assert s['join']['annotated_converted_scenarios']==5932
assert all(k.startswith('91_frames_') for k in s['matched_scenario_duration_distribution'])
assert sum(s['matched_scenario_duration_distribution'].values())==5932
assert s['join']['uniquely_matched_ids']==s['join']['union_id_denominator']==30477
gate=dict(confirmed=True,scope='fixed 20-shard probe intersection only',
    mapping='Exact equality of released CausalLabels.scenario_id and original Scenario.scenario_id; no substring, index, or parent-segment inference.',
    matched_short_scenarios=5932,short_scenario_frames=91,
    label_semantics='Labels refer to any time in the 20-second annotation segment, per bound CL193 Q2 and rules. The released keys in this probe intersection identify the 91-frame short scenarios directly.',
    not_asserted='No claim about unmatched label records outside the probe or reconstruction of the original 20-second parent segment.',
    evidence_path=str(p),evidence_sha256=hashlib.sha256(p.read_bytes()).hexdigest())
with (root/'scenario_mapping_gate.json').open('x') as f: json.dump(gate,f,indent=2)
print(json.dumps(gate))
PY
