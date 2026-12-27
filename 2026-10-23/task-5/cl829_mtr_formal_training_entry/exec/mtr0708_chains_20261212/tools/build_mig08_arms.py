"""Build the MTR nuPlan 08 MIG acceptance arms on the PC from the accepted whole-card arms of nuplan_142_short_20261202_a.
Changes per arm: roots under the MIG acceptance root, new identity and registration, MIG UUID + parent PCI as torch reports
it, checkpoint replica = the a0002 'mounted' lab-drive block with an own directory per arm.  Everything else (seed 20261006,
the fixed 512-example prefix, microbatch, steps, determinism switch, entry code) stays as accepted.
usage: python -B tools/build_mig08_arms.py OUT_DIR"""
import copy
import hashlib
import json
import sys
from pathlib import Path

E = Path(__file__).resolve().parents[2]
OLD = E / 'records' / 'nuplan_142_short_20261202_a'
A2 = E.parents[1] / 'cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002/MTR_NUPLAN_S20261006_NAS_A0002.json'
ROOT = '/tmp3/thsxw_mtr_formal/mig08_acceptance_20261206'
NAS = '/home/thsxw/labdrive_home/mtr_formal/nuplan/mig08_acceptance_20261206'
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
BUS = '00000000:01:00.0'
ARMS = ('s1', 's2', 'ref_a', 'ref_b', 'native_a', 'native_b', 'timing_non_strict')
enc = lambda o: (json.dumps(o, sort_keys=True, indent=2) + '\n').encode()
sha = lambda b: hashlib.sha256(b).hexdigest()


def main():
    out = Path(sys.argv[1]).resolve()
    out.mkdir(parents=True, exist_ok=False)
    rep = json.loads(A2.read_bytes())['mtr']['replica']
    build = {}
    for arm in ARMS:
        doc = json.loads((OLD / arm / 's2_bound.json').read_bytes())
        before = copy.deepcopy(doc)
        f, m = doc['fields'], doc['mtr']
        base, ident = ROOT + '/' + arm, 'cl829-nuplan-mig08-' + arm
        attempt = ident + '-a'
        reg = json.loads((OLD / arm / 'registration.json').read_bytes())
        reg.update(identity=ident, attempt_ids=[attempt] + ([ident + '-c'] if arm == 'ref_a' else []))
        indices = (OLD / arm / 'indices.json').read_bytes()
        if json.loads(indices) != list(range(512)):
            sys.exit('indices differ')
        raw_reg = enc(reg)
        f['write_domain']['value'] = base
        f['output_dir']['value'] = base + '/runs/' + attempt
        f['run_identity']['value'] = attempt
        f['segment']['value']['sample_indices_file'] = {'path': base + '/indices.json', 'sha256': sha(indices)}
        f['required_process_env']['value']['CUDA_VISIBLE_DEVICES'] = MIG
        f['gpu_bus_id']['value'] = BUS
        m['registered_identity'] = ident
        m['registration'] = {'path': base + '/registration.json', 'sha256': sha(raw_reg)}
        m['mount_status_path'] = base + '/control/mount_status.json'
        m['replica'] = dict(copy.deepcopy(rep), path=NAS + '/' + arm)
        d = out / arm
        d.mkdir()
        raw = enc(doc)
        for name, b in (('s2_bound.json', raw), ('registration.json', raw_reg), ('indices.json', indices)):
            (d / name).write_bytes(b)
        changed = []

        def walk(a, b, p):
            if isinstance(a, dict) and isinstance(b, dict):
                for k in sorted(set(a) | set(b)):
                    walk(a.get(k, '<absent>'), b.get(k, '<absent>'), p + '/' + k)
            elif a != b:
                changed.append(p)
        walk(before, doc, '')
        build[arm] = {'config_sha256': sha(raw), 'registration_sha256': sha(raw_reg), 'old_config_sha256': sha((OLD / arm / 's2_bound.json').read_bytes()),
                      'changed_paths': changed, 'entry_train_sha256': f['entry_code_sha256']['value']['train_entry.py'],
                      'deterministic': f['deterministic']['value'], 'reference_backward': m['reference_backward'], 'purpose': m['purpose']}
    (out / 'ARMS.json').write_bytes(enc(build))
    for arm, b in build.items():
        print(b['config_sha256'], arm, 'entry', b['entry_train_sha256'][:8], 'det', b['deterministic'], 'ref', b['reference_backward'], b['purpose'], 'changed', len(b['changed_paths']))
    print(json.dumps(sorted({p for b in build.values() for p in b['changed_paths']}), indent=0))


if __name__ == '__main__':
    main()
