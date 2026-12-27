"""CL1014 P4a: the builder config against the training writer's configuration, on the keys the bound
base_dataset.py reads (the writer-path keys).  Prints every key with both values.
usage: python -I -B config_check.py BUILDER_CONFIG   (exit 0 PASS, 3 REFUSED)
Expected (governing text): against CL211's resolved config the builder differs in exactly the four Wayformer
fields of the S3 step-4/5 receipt plus only_train_on_ego; against the Wayformer resolved config of the S3 P5
rehearsal (womd_resolved.json) in exactly cache_path, train_data_path and only_train_on_ego."""
import hashlib, json, re, sys, pathlib
T5 = pathlib.Path('D:/Codex/2026-10-23/task-5')
PB = T5 / 'cl992_wayformer_womd_training_package/s3_exec/phase_b'
BASE = PB / 'code_from_142/unitraj/datasets/base_dataset.py'
CL211 = PB / 'step45_inputs/cl211_womd_resolved_00008.json'
WFRES = PB / 'rehearsal_r2/p5_142/womd_resolved.json'
SHA = {BASE: 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3',
       CL211: '48e87fe56a7088514cdc925fe607e8d574e0b53efd4d04ac46a1f6cee15577f5',
       WFRES: '788528b2c67f0a5d0b56ae6fdc0f91c5f0875144d3680253d0dbe9f180b1a340'}
EXP_CL211 = {'max_num_agents', 'max_num_roads', 'max_points_per_lane', 'method.model_name', 'only_train_on_ego'}
EXP_WF = {'cache_path', 'train_data_path', 'only_train_on_ego'}


def keys_read(src):
    ks = set(re.findall(r"config\[\s*['\"]([A-Za-z_]+)['\"]\s*\]", src))
    ks |= set(re.findall(r"config\.get\(\s*['\"]([A-Za-z_]+)['\"]", src))
    ks |= set(re.findall(r"config\.([A-Za-z_]+)\b(?!\()", src)) - {'get'}
    if re.search(r"config\s*\[\s*[\"']method[\"']\s*\]\s*\[\s*[\"']model_name", src):
        ks.discard('method'); ks.add('method.model_name')
    return sorted(ks)


def val(cfg, k):
    if k == 'method.model_name':
        return cfg.get('method', {}).get('model_name', '<absent>')
    return cfg.get(k, '<absent>')


def main(builder):
    bad = 0
    for p, h in SHA.items():
        got = hashlib.sha256(p.read_bytes()).hexdigest()
        print('BOUND', p.name, got, 'OK' if got == h else 'FAIL expected ' + h); bad += got != h
    keys = keys_read(BASE.read_text(encoding='utf-8'))
    print('WRITER_PATH_KEYS', len(keys), keys)
    b = json.loads(pathlib.Path(builder).read_text(encoding='utf-8'))
    for name, ref, exp in (('CL211', json.loads(CL211.read_text()), EXP_CL211), ('WF_RESOLVED', json.loads(WFRES.read_text()), EXP_WF)):
        diff = set()
        for k in keys:
            same = val(b, k) == val(ref, k)
            print('%s %-28s builder=%s ref=%s %s' % (name, k, json.dumps(val(b, k))[:70], json.dumps(val(ref, k))[:70], 'same' if same else 'DIFF'))
            if not same:
                diff.add(k)
        ok = diff == exp
        print('%s differing=%s expected=%s %s' % (name, sorted(diff), sorted(exp), 'OK' if ok else 'FAIL'))
        bad += not ok
    if b.get('only_train_on_ego') is not True:
        print('FAIL only_train_on_ego not true'); bad += 1
    if bad:
        print('REFUSED P4a'); sys.exit(3)
    print('P4a_PASS')


if __name__ == '__main__':
    main(sys.argv[1])
