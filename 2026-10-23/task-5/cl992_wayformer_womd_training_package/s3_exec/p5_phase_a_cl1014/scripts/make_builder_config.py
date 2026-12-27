"""Builder config = CL211's resolved config of 00008 (48e87fe5..., the base the training writer started from) with
the four Wayformer fields the writer set (WF.make_config: max_num_agents 32, max_num_roads 384,
max_points_per_lane 30, method.model_name wayformer) and the evaluation branch (only_train_on_ego true)."""
import hashlib, json, pathlib
T5 = pathlib.Path('D:/Codex/2026-10-23/task-5')
src = T5 / 'cl992_wayformer_womd_training_package/s3_exec/phase_b/step45_inputs/cl211_womd_resolved_00008.json'
assert hashlib.sha256(src.read_bytes()).hexdigest() == '48e87fe56a7088514cdc925fe607e8d574e0b53efd4d04ac46a1f6cee15577f5'
cfg = json.loads(src.read_text(encoding='utf-8'))
cfg.update(max_num_agents=32, max_num_roads=384, max_points_per_lane=30, only_train_on_ego=True)
cfg['method'] = dict(cfg['method'], model_name='wayformer')
out = pathlib.Path(__file__).resolve().parent / 'p5code' / 'builder_config.json'
with open(out, 'w', encoding='utf-8', newline='\n') as h:
    json.dump(cfg, h, indent=1, sort_keys=True); h.write('\n')
print(out, hashlib.sha256(out.read_bytes()).hexdigest())
