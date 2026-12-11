"""Bind local preprocessing bytes to the designated nuPlan formal config."""
import ast
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'cl829_mtr_formal_training_entry').is_dir())
CONFIG = ROOT / 'cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002/MTR_NUPLAN_S20261006_NAS_A0002.json'
BASE = ROOT / 'cl829_mtr_formal_training_entry/exec/formal_training_241_20261202/evo_preparation/a0002_failure_20261203/observed/upstream/base_dataset.py'
SNAPSHOT = ROOT / 'cl649_three_model_tech_survey/repos/UniTraj'


def digest(b):
    return hashlib.sha256(b).hexdigest()


def main():
    raw = CONFIG.read_bytes()
    if digest(raw) != '844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24':
        raise ValueError('formal config differs from recorded launch binding')
    config = json.loads(raw)
    expected = config['fields']['bound_source_sha256']['value']
    names = ['unitraj/configs/config.yaml', 'unitraj/configs/method/MTR.yaml',
             'unitraj/datasets/base_dataset.py', 'unitraj/datasets/MTR_dataset.py',
             'unitraj/datasets/common_utils.py', 'unitraj/datasets/types.py']
    result = dict(formal_config=str(CONFIG.relative_to(ROOT)), formal_config_sha256=digest(raw),
                  designated_attempt=config['fields']['run_identity']['value'], sources=[])
    for name in names:
        source = BASE if name.endswith('/base_dataset.py') else SNAPSHOT / name
        data = source.read_bytes()
        normal = data.replace(b'\r\n', b'\n')
        chosen = data if digest(data) == expected[name] else normal
        if digest(chosen) != expected[name]:
            raise ValueError('source mismatch: ' + name)
        target = HERE / 'bound_source' / name
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists() and target.read_bytes() != chosen:
            raise ValueError('existing bound source differs')
        target.write_bytes(chosen)
        result['sources'].append(dict(name=name, source=str(source.relative_to(ROOT)),
                                     original_sha256=digest(data), bound_sha256=digest(chosen),
                                     normalization='none' if chosen == data else 'CRLF to LF'))
    # Parse the specific flat scalar/list settings consumed by preprocessing;
    # no YAML parser/dependency install or interpolation is needed for these keys.
    keys = ['past_len', 'future_len', 'object_type', 'line_type', 'masked_attributes',
            'trajectory_sample_interval', 'only_train_on_ego', 'center_offset_of_map',
            'max_num_agents', 'map_range', 'max_num_roads', 'max_points_per_lane',
            'manually_split_lane', 'point_sampled_interval', 'num_points_each_polyline',
            'vector_break_dist_thresh']
    read = {}
    for name in names[:2]:
        for line in (HERE / 'bound_source' / name).read_text(encoding='utf-8').splitlines():
            if not line or line[0].isspace() or ':' not in line:
                continue
            key, value = line.split(':', 1)
            if key in keys:
                read[key] = ast.literal_eval(value.split('#', 1)[0].strip())
    read.update(config['mtr']['fixed_read_settings'])
    read['remove_outliers'] = config['fields']['remove_outliers']['value']
    read['starting_frame'] = 0
    result['resolved_read_settings'] = read
    result['scope'] = 'formal configuration and exact source bytes; no exported scene processed yet'
    (HERE / 'CONFIG_BINDING.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
