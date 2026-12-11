"""CL522 section 3 items 2 and 3: the resolved table location -> write sites -> read sites -> what the path enters.

Curated from reading the code, then checked by this script:
  A. every cited file:line holds the token given for it (so a line number cannot be wrong unnoticed);
  B. the set of cited write sites equals the set of /home write operations that the real code made in records/s09_path_trace_1.txt;
  C. the last column is read from that trace's VARIANT lines, not typed.
Not shown by this table: third-party libraries' own caches, and readers outside this task directory.
Output: a markdown table and a CHECKED line; exit 1 on any difference."""
import collections
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
F = {'D': 'remote/formal_daemon_v3_1.py', 'MF': 'remote/make_frozen.py', 'MC': 'remote/make_config.py', 'CK': 'remote/launch_preconditions_v1.py',
     'EL': 'entry/entry_launcher.py', 'TE': 'entry/train_entry.py', 'ES': 'entry/entry_samples.py', 'LE': 'entry/entry_ledger.py',
     'ST': 'entry/entry_stop.py', 'CMP': 'checks/s06_acceptance_compare_142_v2.sh', 'LOOK': 'checks/s07_after_start_142_v1.sh',
     'FS': 'checks/s06_final_state_142_v1.sh', 'R06': 'REPORT_CL471_SUPPLEMENT_06.md'}
ROWS = [
    ('`daemon_state.json`（先写 `.part`）', 'state',
     [('D', 68, "STATE + '.part'"), ('D', 70, 'os.replace(')],
     [('D', 63, 'open(STATE)'), ('LOOK', 25, 'daemon_state.json'), ('FS', 11, 'daemon_state.json')]),
    ('`frozen/`（建目录）', None,
     [('MF', 26, 'makedirs(out_dir')], []),
    ('`frozen/acceptance_<批>.json`（20 个；0001 是覆盖）', 'acceptance_files',
     [('MF', 43, "open(bpath, 'w'")],
     [('MF', 46, 'sha(bpath)'), ('CK', 183, "basis['path']"), ('CK', 186, "basis['path']"), ('ES', 112, "basis['path']"),
      ('CMP', 14, '$W/$A'), ('LOOK', 17, 'acceptance_'), ('FS', 12, 'acceptance_')]),
    ('`frozen/frozen_h_manifest_f20.jsonl`（约 146 MB）', 'frozen_manifest',
     [('MF', 50, "open(mpath, 'wb')")],
     [('MF', 58, 'sha(mpath)'), ('MC', 94, 'sha(m)'), ('CK', 112, 'sha(path)'), ('CK', 204, 'frozen_h_manifest_f20'), ('TE', 579, "binding['path']"), ('TE', 581, "binding['path']")]),
    ('`frozen/frozen_roots_f20.json`', 'frozen_roots_record',
     [('MF', 53, "open(rpath, 'w'")],
     [('MF', 58, 'sha(rpath)'), ('MC', 95, 'sha(r)'), ('CK', 117, "expected['roots_record']"), ('TE', 587, "binding['path']"), ('TE', 589, "binding['path']")]),
    ('`frozen/train_roots_f20.json`', 'train_roots_file',
     [('MF', 56, "open(tpath, 'w'")],
     [('D', 121, "files['train_roots']"), ('MC', 91, 'train_roots_%s.json'), ('CK', 116, "expected['train_roots']")]),
    ('`frozen/FREEZE_RECORD_f20.json`', 'freeze_record',
     [('D', 123, "open(record, 'x'")],
     [('D', 125, 'sha(record)'), ('CK', 101, 'a.freeze'), ('CK', 103, 'load(a.freeze)'), ('CMP', 12, 'FREEZE_RECORD_f20')]),
    ('`configs/application_<run>.json`', 'application_file',
     [('D', 146, "open(app, 'x'")],
     [('MC', 106, "kv['application']"), ('D', 172, 'sha(app)'), ('CK', 283, 'a.application'), ('LE', 237, "binding['path']")]),
    ('`configs/<run>.json`', 'config_file',
     [('MC', 110, "open(out, 'w'")],
     [('MC', 112, 'sha(out)'), ('D', 171, 'sha(cfg)'), ('CK', 258, 'a.config'), ('EL', 110, 'sha256_file(config_path)'), ('TE', 962, 'args.config'), ('R06', 135, 'wf_train/configs/formal-s')]),
    ('`logs/<run>.preconditions.txt`', 'precondition_output',
     [('D', 183, '.preconditions.txt')], []),
    ('`control/<run>.stop_request.json`（守护只取名，由人写）', 'control_path',
     [],
     [('D', 132, '/control/'), ('CK', 245, "'control'"), ('CK', 303, 'control_path'), ('ST', 58, 'os.path.lexists(path)'), ('ST', 66, 'os.lstat(path)')]),
]
trace = (H / 'records/s09_path_trace_1.txt').read_text(encoding='utf-8')
changed = dict(re.findall(r'^VARIANT (\S+)\s+moved_path_used=\S+ changed=(\S+)$', trace, re.M))
short = {'formal_daemon_v3_1.py': 'D', 'make_frozen.py': 'MF', 'make_config.py': 'MC'}
traced = {(short[f], int(n)) for f, n in re.findall(r'^(\S+):(\d+) (?:WRITE|MKDIR|RENAME) /home/', trace, re.M)}
NAMES = {'roots_record': '根记录', 'freeze_record': '冻结记录', 'application': '申请', 'config_file': '配置', 'binding_config_sha256': '**binding_config_sha256**', 'none': '无'}
lines = {k: (H / v).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n').split('\n') for k, v in F.items()}
bad, n, cited = [], 0, set()


def cell(sites):
    by = collections.OrderedDict()
    for k, num, _ in sites:
        by.setdefault(k, []).append(str(num))
    return '；'.join('%s:%s' % (k, ','.join(v)) for k, v in by.items()) or '—'


print('| `/home/thsxw/wf_train/` 下的位置 | 写 | 读 | 改路径会改变哪些摘要 |')
print('|---|---|---|---|')
for label, var, writes, reads in ROWS:
    for k, num, token in writes + reads:
        n += 1
        if token not in lines[k][num - 1]:
            bad.append('%s:%d lacks %r' % (k, num, token))
    cited.update((k, num) for k, num, _ in writes)
    what = '（随下面各文件）' if var is None else '、'.join(NAMES[x] for x in changed[var].split(','))
    print('| %s | %s | %s | %s |' % (label, cell(writes), cell(reads), what))
print()
print('简写：' + '；'.join('%s=`%s`' % (k, v.replace('/', '\\')) for k, v in F.items()))
if cited != traced:
    bad.append('write sites differ from the trace: only cited %s, only traced %s' % (sorted(cited - traced), sorted(traced - cited)))
print()
print('CHECKED citations=%d write_sites=%d traced_write_sites=%d differences=%d %s' % (n, len(cited), len(traced), len(bad), bad))
raise SystemExit(1 if bad else 0)
