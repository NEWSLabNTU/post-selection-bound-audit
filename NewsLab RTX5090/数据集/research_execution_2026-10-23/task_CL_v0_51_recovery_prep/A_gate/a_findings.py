"""CL v0.51 step A: assemble static + server read-only findings into A_FINDINGS.json (local only)."""
import json,datetime,hashlib
from pathlib import Path
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent
tz=datetime.timezone(datetime.timedelta(hours=8))
def t(ns):return datetime.datetime.fromtimestamp(ns/1e9,tz).isoformat()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
R=json.loads((HERE/'server_readonly/RESULT.json').read_text(encoding='utf-8'));d=R['result']
g=d['envs']['gate_unitraj_cu128']['data'];w=d['envs']['writer_convert_nuplan']['data']
hist={b:{'writer_identity_time':t(r['writer_identity_mtime_ns']) if r.get('writer_identity_mtime_ns') else None,
         'accepted_batch_time':t(r['ACCEPTED_BATCH.json']['stat']['mtime_ns']) if r.get('ACCEPTED_BATCH.json') else None,
         'e_python':r.get('e_runtime_plan_python'),'native_log_mentions':(r.get('native_log') or {}).get('mentions')}
      for b,r in d['production_gate_history'].items()}
v27=ROOT/'task_D_v0_27_production_contract/code';v46=ROOT/'task_D_v0_46_c1103_final_isolated_acceptance/package/D'
F={'schema':'cl51-A-gate-path-findings-v1',
 'static':{
  'gate_entry_chain':[
   'D production_cli.py run(): per batch, after conversion+index -> e_writer_adapter.run_writer(plan,ereq,work) (v0.27 production_cli.py L479-481)',
   'run_writer: RPC reserve autobot_h5 token -> subprocess [native_E.python, -B, E/code/run_dynamic_autobot_sample.py, --plan ...], env=os.environ+E.ENV',
   'E: TMPDIR/TMP/TEMP/MPLCONFIGDIR/XDG_CACHE_HOME := <autobot_sample>/.work/{tmp,mpl,cache}; native_write(): stub unitraj and unitraj.datasets package modules, then import unitraj.datasets.base_dataset',
   'base_dataset.py:9 from metadrive.scenario.scenario_description import MetaDriveType -> metadrive/__init__.py:3 ... engine/base_engine.py:15 -> pull_asset.py:9 import filelock -> filelock/__init__.py:38 -> _strict.py:79 module-level _probe_link_follow_symlinks() -> _strict.py:73 os.link inside tempfile.TemporaryDirectory()',
   'E then runs corrected_target_gate.py as a subprocess with the same python'],
  'gate_interpreter':d['envs']['gate_unitraj_cu128']['python'],'gate_python_version':g['version'].split()[0],
  'gate_env_vars':"E.ENV CUDA_VISIBLE_DEVICES='' and OMP/MKL/OPENBLAS/NUMEXPR/VECLIB threads=1, PYTHONDONTWRITEBYTECODE=1; TMPDIR=<autobot_sample>/.work/tmp",
  'C_RuntimeGuard_installed_in_gate':False,'C_install_no_detach_boundary_in_gate':False,'any_audit_hook_in_E_entry':False,
  'E_entry_guard_tokens_present_on_server':d['E_entry_guard_tokens_present'],
  'guard_install_order':'NOT_APPLICABLE: E installs neither; no link prohibition exists in the gate process',
  'same_as_v0_27_gate':{
   'E_entry_sha256':'5139a1c87e1457383bb0391b14f667817acc050cdccd7f571373a6685d9d7d1f in v0.27 plan, v0.46 isolation plan and deployed file today',
   'E_deployed_code_sha256_today':d['E_deployed_code_sha256'],
   'E_python':'unitraj_cu128 in both plans and in batch 2-5 e_runtime_plan.json',
   'e_writer_adapter.py':{'v0_27':sha(v27/'e_writer_adapter.py'),'v0_46':sha(v46/'e_writer_adapter.py')},
   'production_cli.py':{'v0_27':sha(v27/'production_cli.py'),'v0_46':sha(v46/'production_cli.py'),
     'differences':['isolation_stop_after_index guard (ISOLATION_E2E only)','LOCKED_COMPLETE_RECORDING_V039 test cohort binding',
       'per-recording runtime reservation binding (67,108,864 logical)','index_maximum_reservation_bytes=134,217,728 replaces index_logical/reservation',
       'sync_font_discovery and readonly_maps sidecar read_bound','isolated runtime residual-close approval field',
       'committed_receipts(expected_state) + runtime CLOSED_RESIDUAL receipts in charge sum','isolation stop after index returns before E (gate NOT_RUN in v0.46)'],
     'gate_call_site_changed':False},
   'note':'No approved v1.10.3 PRODUCTION plan exists; the v0.46 plan is ISOLATION_E2E with isolation_stop_after_index=true, so its gate path was never executed.'}},
 'server':{
  'gate_env':{'python':g['realpath'],'version':g['version'],'filelock_version':g['filelock']['version'],'filelock_path':g['filelock']['package_dir'],
     '_strict_exists':g['filelock']['_strict_exists'],'_strict_sha256':g['filelock'].get('_strict_sha256'),
     '_strict_mtime':t(g['filelock']['_strict_stat']['mtime_ns']),'dist_info_metadata_mtime':t(g['filelock']['metadata_stat']['mtime_ns']),
     '_strict_lines_61_79':[l for l in g['filelock']['_strict_lines_50_85'] if 61<=l[0]<=79],
     'metadrive_root':g['metadrive']['realpath'],'metadrive_to_filelock_chain_present_top_level':g['metadrive']['chain_complete_top_level'],
     'metadrive_chain':g['metadrive']['chain']},
  'writer_env':{'python':w['realpath'],'version':w['version'],'filelock_version':w['filelock']['version'],'filelock_path':w['filelock']['package_dir'],
     '_strict_exists':w['filelock']['_strict_exists'],'init_imports__strict':bool(w['filelock']['init_strict_import_lines']),
     'dist_info_metadata_mtime':t(w['filelock']['metadata_stat']['mtime_ns']),
     'metadrive_root':w['metadrive']['realpath'],'metadrive_to_filelock_chain_present_top_level':w['metadrive']['chain_complete_top_level'],
     'metadrive_chain':w['metadrive']['chain']},
  'same_python':g['realpath']==w['realpath'],
  'gate_unitraj_base_dataset_metadrive_import':d['gate_unitraj']['metadrive_import_lines'],
  'production_gate_history':hist},
 'writer_explanation':{'claim':'The v1.10.3 scene writer (convert_nuplan) does import metadrive -> pull_asset -> import filelock after installing the guard, but that env has filelock 3.19.1 with no _strict.py and no _strict import in filelock/__init__.py, so its process contains no import-time os.link probe.',
     'evidence':'server source and dist-info reads in this step; no SDK import performed','status':'SOURCE_AND_ENVIRONMENT_EVIDENCE_NOT_SPECULATION'},
 'gate_history_note':'filelock 3.32.3 dist-info and _strict.py mtimes predate the batch 2-5 gate runs; those gates passed without any guard. mtime is filesystem metadata, not proof the files were never replaced. native.log has no filelock/link mentions (the probe is silent on success), so the probe execution in those runs is inferred, not logged.',
 'determination':{'production_gate_blocked_by_link_prohibition':False,
   'reason':'The gate process (E writer in unitraj_cu128) installs no C RuntimeGuard, install_no_detach_boundary or audit hook, so the import-time filelock os.link probe does not run under the link prohibition; code/interpreter path equal to the batch 2-5 gates.',
   'caveats':['The probe performs a transient temp-dir create/touch/link/delete inside E TMPDIR=<autobot_sample>/.work/tmp (E-accounted root); E Quota does not count it as a file unit.',
     'If a later version installs the C RuntimeGuard in the gate process (as the v0.50 comparison worker did), the same probe would be rejected; that would be a blocking change.',
     'No gate was executed in this task (out of scope).']}}
(HERE/'A_FINDINGS.json').write_text(json.dumps(F,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({'gate':{k:F['server']['gate_env'][k] for k in ('version','filelock_version','_strict_exists','_strict_mtime')},
  'writer':{k:F['server']['writer_env'][k] for k in ('version','filelock_version','_strict_exists')},'hist':hist},indent=1,ensure_ascii=False))
