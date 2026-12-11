"""Build FINDINGS.json from the single SSH stdout plus local source/receipt facts (local only)."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'FINDINGS.json'
T5 = Path(r'D:\Codex\2026-10-23\task-5')
RE = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23')


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


R = [json.loads(l) for l in (HERE / 'stdout.jsonl').read_text(encoding='utf-8').splitlines()]
one = lambda k: next(r for r in R if r['kind'] == k)
many = lambda k: [r for r in R if r['kind'] == k]
files = {r['path']: r for r in many('file')}
uid = one('identity')['uid']
ctl = '/sys/fs/cgroup/user.slice/user-%d.slice/user@%d.service/cgroup.controllers' % (uid, uid)

pl = one('production_ledger')
iso = many('isolation_ledger')
iso_budget = [r for r in iso if 'reservations' in (r.get('tables') or [])]
iso_other = [r for r in iso if 'reservations' not in (r.get('tables') or [])]
shm_changed = [r['path'] for r in iso if r['stat_before'].get('-shm') != r['stat_after'].get('-shm')]
other_changed = [r['path'] for r in iso if any(r['stat_before'][s] != r['stat_after'][s] for s in ('', '-wal', '-journal'))]
listing = one('batch6_autobot_sample_listing')
b6files = [e for e in listing['entries'] if e['type'] == 'file']
receipt = json.loads((T5 / 'task_D_recovery_morning_snapshot_20261026/evidence/files/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/autobot.result.json').read_text(encoding='utf-8'))
checker = json.loads((T5 / 'task_D_recovery_morning_snapshot_20261026/evidence/files/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/autobot_sample/checker.stdout.json').read_text(encoding='utf-8'))
dev = one('dev_scene_listing')

findings = {
    'schema': 'cl-v0.60-readonly-findings-v1',
    'ssh': json.loads((HERE / 'SSH_EXIT.json').read_text(encoding='utf-8')),
    'server_write_incident': {
        'status': '已核',
        'fact': 'Opening isolation ledgers with ?mode=ro changed mtime/ctime of existing -shm files; size/inode unchanged; db/-wal/-journal unchanged; no file created or removed in those directories.',
        'shm_files_changed': len(shm_changed), 'paths': shm_changed,
        'db_wal_journal_changed': other_changed,
        'production_ledger_files_unchanged': pl['stat_before'] == pl['stat_after'],
        'production_ledger_dir_names_unchanged': pl['dir_names_before'] == pl['dir_names_after'],
    },
    '2_kernel': {
        'status': '已核',
        'nvidia_smi_returncode': one('nvidia_smi')['returncode'],
        'uname_r': one('uname_r')['stdout'].strip(), 'uname_m': one('uname_m')['stdout'].strip(), 'uid': uid,
        'lsm': files['/sys/kernel/security/lsm'].get('content', '').strip(),
        'unprivileged_userns_clone': files['/proc/sys/kernel/unprivileged_userns_clone'].get('content', '').strip(),
        'max_user_namespaces': files['/proc/sys/user/max_user_namespaces'].get('content', '').strip(),
        'apparmor_restrict_unprivileged_userns': (files['/proc/sys/kernel/apparmor_restrict_unprivileged_userns'].get('content', '').strip()
                                                  if files['/proc/sys/kernel/apparmor_restrict_unprivileged_userns']['exists'] else '不存在'),
        'proc_filesystems_cgroup_lines': one('proc_filesystems_cgroup')['lines'],
        'user_service_cgroup_controllers': {'path': ctl, 'content': files[ctl].get('content', '').strip()},
        'dev_shm_mountinfo': one('dev_shm_mountinfo')['lines'],
        'dev_shm_size_bytes': one('dev_shm_statvfs')['size_bytes'],
        'dev_shm_df': one('df_dev_shm')['stdout'],
        'meminfo': one('meminfo')['lines'],
        'unshare_version': one('unshare_version')['stdout'].strip(),
        'systemd_run_version_first_line': one('systemd_run_version')['stdout'].splitlines()[0],
        'probe1_systemd_run': {k: one('probe1_systemd_run_scope')[k] for k in ('returncode', 'stdout', 'stderr')},
        'probe2_unshare': {k: one('probe2_unshare')[k] for k in ('returncode', 'stdout', 'stderr')},
        'probe3_landlock': {k: one('probe3_landlock').get(k) for k in ('return_value', 'errno', 'errno_name', 'syscall_nr', 'machine')},
        'post_probe': {'children': one('post_probe_children')['stdout'], 'user_scopes': one('post_probe_user_scopes')['stdout'],
                       'matching_user_processes': one('post_probe_user_processes_matching')['lines']},
    },
    '3_writer': {
        'writer_source': {'path': str(T5 / 'task_D_batch6_index_gate_native_v0_6/package/E/run_dynamic_autobot_sample.py'),
                          'sha256': sha(T5 / 'task_D_batch6_index_gate_native_v0_6/package/E/run_dynamic_autobot_sample.py'),
                          'server_deployed_sha256': [r['sha256'] for r in many('code_sha') if r['path'].endswith('/E/run_dynamic_autobot_sample.py')][0]},
        'native_base_dataset': {'server_path': [r['path'] for r in many('unitraj_source_sha') if r['path'].endswith('base_dataset.py')][0],
                                'server_sha256': [r['sha256'] for r in many('unitraj_source_sha') if r['path'].endswith('base_dataset.py')][0],
                                'local_copy': str(T5 / 'readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py'),
                                'local_sha256': sha(T5 / 'readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py')},
        '3_1_batch6_listing': {'status': '已核', 'h5_files': sum(e['rel'].endswith('.h5') for e in b6files),
                               'files': [{k: e[k] for k in ('rel', 'size', 'allocated')} for e in b6files],
                               'dirs': [e['rel'] for e in listing['entries'] if e['type'] == 'dir'],
                               'file_logical_sum': sum(e['size'] for e in b6files),
                               'receipt_actual_bytes': receipt['native_e_receipt']['actual_bytes']},
        '3_5_avg_bytes': {'status': '已核', 'h5_logical_bytes': receipt['native_e_receipt']['actual_bytes']['h5_logical_bytes'],
                          'targets': checker['targets_actual'],
                          'server_stat_size': one('batch6_h5_stat')['stat']['size']},
    },
    '6_ledger': {
        'status': '已核', 'path': pl['path'], 'open': pl['open'],
        'state_counts': pl['state_counts'], 'non_terminal': pl['non_terminal'],
        'budgets': pl['budgets'], 'stage_usage': pl['stage_usage'],
        'active_held_reserved_sum': pl['active_held_reserved_sum'], 'inflight_unwritten': pl['inflight_unwritten'],
        'last_event': pl['last_event'],
        'free_bytes': one('free_bytes')['shutil_disk_usage']['free'],
        'isolation': {
            'sqlite_files_found': len(iso),
            'budget_ledgers_with_reservations_table': len(iso_budget),
            'other_schema_files_not_summed': [r['path'] for r in iso_other],
            'active_held_reserved_sum_total': sum(r.get('active_held_reserved_sum') or 0 for r in iso_budget),
            'active_held_unwritten_sum_total': sum(r.get('inflight_unwritten') or 0 for r in iso_budget),
            'per_ledger': [{'path': r['path'], 'open': r['open'], 'active_held_reserved_sum': r.get('active_held_reserved_sum'),
                            'inflight_unwritten': r.get('inflight_unwritten'),
                            'non_terminal': [{k: x[k] for k in ('token', 'task_id', 'stage', 'state', 'reserved_bytes', 'actual_written_bytes')}
                                             for x in r.get('non_terminal') or []]} for r in iso_budget],
        },
    },
    '5_dev': {
        'root': dev['root'], 'per_dir': dev['per_dir'], 'total_files': dev['total_files'],
        'scenario_pkl_files': dev['per_dir'].get('scenarios', {}).get('pkl'),
        'root_files': dev['root_files'], 'manifest_like_files': dev['manifest_like_files'],
        'index_sha': [{k: r[k] for k in ('path', 'sha256')} for r in many('dev_index_sha')],
        'runtime_listing': one('dev_runtime_listing')['files'],
    },
}
OUT.write_text(json.dumps(findings, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({k: findings['6_ledger']['isolation'][k] for k in ('sqlite_files_found', 'budget_ledgers_with_reservations_table',
      'active_held_reserved_sum_total', 'active_held_unwritten_sum_total')}))
print(findings['3_writer']['3_1_batch6_listing']['file_logical_sum'], findings['3_writer']['3_5_avg_bytes'])
print(findings['server_write_incident']['shm_files_changed'], findings['server_write_incident']['db_wal_journal_changed'])
