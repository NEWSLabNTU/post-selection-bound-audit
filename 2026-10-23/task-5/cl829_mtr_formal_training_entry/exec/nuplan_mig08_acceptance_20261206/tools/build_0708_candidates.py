"""Build nuPlan 07/08 formal-config candidates (not launchable; each seed needs its own release).

Base: each seed's LANDED binding from nuplan_142_short_20261202_a (frozen order, membership, anchors, roots, seed env).
Carried from the released 06 a0002 config (the NAS variant): budget fields, formal_stage_cap_bytes, local_budget, the
mounted lab-drive replica block (seed path /home/thsxw/labdrive_home/mtr_formal/nuplan/<seed>), and the application /
registration file shapes. Device per AMEND_CL824_CL829_NUPLAN_08_MIG: 07 keeps GPU1 (LANDED value); 08 gets explicit
on-site markers for the MIG UUID and parent PCI unless they are given from the on-site handover record.
first_seed_lineage_sha256 stays pending until given (the completed 06 RUN_LINEAGE.jsonl digest).

usage: python -B tools/build_0708_candidates.py TAG [--first-seed-lineage-sha256 H] [--mig-uuid MIG-...] [--mig-parent-pci P]
Writes configs/<TAG>/: MTR_NUPLAN_S<seed>_CANDIDATE.json, application_s<ss>_a0001.json, registration_s<ss>.json and
BUILD.json (inputs, outputs, SHA-256, pending fields).
"""
import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
HERE = Path(__file__).resolve().parents[1]
SHORT = T5 / 'cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a'
A2 = T5 / 'cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002'
CTRL = '/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s%d'
NAS = '/home/thsxw/labdrive_home/mtr_formal/nuplan/%d'
PENDING_MIG = '__PENDING_ONSITE_MIG_UUID__'
PENDING_PCI = '__PENDING_ONSITE_MIG_PARENT_PCI__'
PENDING = '__PENDING_DECISION__'
CARRIED_FIELDS = ('budget_failure_retention_reserve_bytes', 'budget_log_reserve_bytes', 'budget_recovery_copy_reserve_bytes',
                  'budget_reservation_bytes', 'budget_save_hard_limit_bytes', 'budget_verification_reserve_bytes',
                  'formal_stage_cap_bytes', 'local_budget')


def enc(obj):
    return (json.dumps(obj, sort_keys=True, indent=2, ensure_ascii=False) + '\n').encode('utf-8')


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tag')
    ap.add_argument('--first-seed-lineage-sha256')
    ap.add_argument('--mig-uuid')
    ap.add_argument('--mig-parent-pci')
    a = ap.parse_args()
    out = HERE / 'configs' / a.tag
    out.mkdir(parents=True, exist_ok=False)
    a2_path = A2 / 'MTR_NUPLAN_S20261006_NAS_A0002.json'
    a2 = json.loads(a2_path.read_bytes())
    app2 = json.loads((A2 / 'application_s06_a0002.json').read_bytes())
    reg2 = json.loads((A2 / 'registration_a0002.json').read_bytes())
    build = {'inputs': {str(p): sha(p.read_bytes()) for p in (a2_path, A2 / 'application_s06_a0002.json', A2 / 'registration_a0002.json')},
             'outputs': {}, 'pending': {}}
    for seed in (20261007, 20261008):
        ss = str(seed)[-2:]
        landed_path = SHORT / ('MTR_NUPLAN_S%d_LANDED.json' % seed)
        build['inputs'][str(landed_path)] = sha(landed_path.read_bytes())
        doc = json.loads(landed_path.read_bytes())
        f, m = doc['fields'], doc['mtr']
        ident = 'cl829-mtr-nuplan-s%d' % seed
        attempt = ident + '-a0001'
        ctrl = CTRL % seed
        if f['run_identity']['value'] != attempt or f['seed']['value'] != seed:
            raise SystemExit('LANDED %d identity differs: %r' % (seed, f['run_identity']['value']))
        for k in CARRIED_FIELDS:
            f[k]['value'] = copy.deepcopy(a2['fields'][k]['value'])
        app = copy.deepcopy(app2)
        run = app['runs'][0]
        run.update(output_dir=f['output_dir']['value'], run_identity=attempt, seed=seed,
                   controlled_stop={'control_path': f['controlled_stop']['value']['control_path']})
        app_raw = enc(app)
        app_name = 'application_s%s_a0001.json' % ss
        f['formal_run_application']['value'] = {'path': ctrl + '/' + app_name, 'sha256': sha(app_raw)}
        reg = dict(reg2, identity=ident, seed=seed, attempt_ids=[attempt])
        reg_raw = enc(reg)
        reg_name = 'registration_s%s.json' % ss
        m['registration'] = {'path': ctrl + '/' + reg_name, 'sha256': sha(reg_raw)}
        m['replica'] = dict(copy.deepcopy(a2['mtr']['replica']), path=NAS % seed)
        doc['notice'] = ('NAS candidate for seed %d built from LANDED plus the released 06 a0002 NAS fields. Not launchable: '
                         'needs its own release, target parse and the pending fields listed in BUILD.json.' % seed)
        doc['status'] = 'CL829_NUPLAN_%s_TARGET_PREPARATION' % ss
        pend = []
        if a.first_seed_lineage_sha256:
            f['first_seed_lineage_sha256']['value'] = a.first_seed_lineage_sha256
        elif f['first_seed_lineage_sha256']['value'] == PENDING:
            pend.append('fields.first_seed_lineage_sha256: the completed 06 RUN_LINEAGE.jsonl digest')
        if seed == 20261008:
            env = f['required_process_env']['value']
            env['CUDA_VISIBLE_DEVICES'] = a.mig_uuid or PENDING_MIG
            f['gpu_bus_id']['value'] = a.mig_parent_pci or PENDING_PCI
            if not a.mig_uuid:
                pend.append('fields.required_process_env.CUDA_VISIBLE_DEVICES: MIG UUID from the on-site handover record')
            if not a.mig_parent_pci:
                pend.append('fields.gpu_bus_id: parent card PCI as torch reports it under MIG (confirmed in the MIG acceptance)')
        pend += ['launch: own seed release, launcher bound to this config, on-site admission',
                 'device: 07 waits for the last S2 WOMD on GPU1 to hand back; 08 for the MIG acceptance after the last MIG WOMD']
        build['pending'][str(seed)] = pend
        cfg_raw = enc(doc)
        for name, raw in (('MTR_NUPLAN_S%d_CANDIDATE.json' % seed, cfg_raw), (app_name, app_raw), (reg_name, reg_raw)):
            (out / name).write_bytes(raw)
            build['outputs'][name] = sha(raw)
    (out / 'BUILD.json').write_bytes(enc(build))
    for k, v in sorted(build['outputs'].items()):
        print(v, k)
    for seed, pend in build['pending'].items():
        for p in pend:
            print('PENDING', seed, p)
    return 0


if __name__ == '__main__':
    sys.exit(main())
