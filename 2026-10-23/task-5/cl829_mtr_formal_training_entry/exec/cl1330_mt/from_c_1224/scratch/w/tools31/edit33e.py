from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
t = (F / 'drive32.py').read_text('utf-8')
for a, b in (
("records/r3/.\nUsage: drive32.py", "records/r4/.\nUsage: drive33.py"), ("'records/r3'", "'records/r4'"),
("for f in ('paths_stream', 'paths_compute', 'bias_stream', 'bias_compute', 'big_D', 'other_donor', 'drop_outside'):",
 "for f in ('paths_stream', 'paths_compute', 'bias_stream', 'bias_compute', 'big_D', 'small_D', 'big_D_top1', 'other_donor',\n          'drop_outside', 'paths_call', 'donor_digest', 'bias_call', 'cert_stream', 'cert_call', 'C_breaks', 'shift_FDE'):"),
("(six, 'good', 'raw', 'F_statistics', 'F_projection', 'F_profile')", "(six, 'good', 'raw', 'F_statistics', 'F_projection', 'F_profile', 'C_profile')"),
("'F_projection', 'F_projection_2', 'F_profile', 'F_profile_2')", "'F_projection', 'F_projection_2', 'F_profile', 'F_profile_2',\n                           'C_profile', 'C_profile_2')"),
("          'refuse': ", "          **{'records' + s: ['run_records33.py', *D('s' + s, 'records' + s)] for s in ('06', '07', '08')},\n          'records_refused': ['check_records33.py', *D('s07_refused')], 'records_shifted': ['check_records33.py', *D('s06_shift_FDE')],\n          'refuse': "),
("    return '%-18s exit", "    want = 1 if name == 'records_shifted' else 0\n    return ('  ' if r.returncode == want else '!!') + ' %-18s exit"),
):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
for k in ('run_seed', 'run_memory', 'run_joint', 'run_ndpnet', 'run_reference', 'run_refuse', 'run_missing', 'run_scale', 'check_code'):
    t = t.replace(k + '32', k + '33')
(F / 'drive33.py').write_text(t, 'utf-8', newline='\n')
