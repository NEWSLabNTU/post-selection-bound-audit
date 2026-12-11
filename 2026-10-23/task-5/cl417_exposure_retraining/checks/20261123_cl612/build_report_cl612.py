"""CL612: build the report from report_body_cl612.md.  Every placeholder is filled from a file, nothing typed:
  {{SHA:X/path}}     the SHA-256 of that file (X: T5 = task-5, C = cl417_exposure_retraining, G3 = its checks/20261123_cl612); a missing
                     file stops the build
  {{CLOCK}}          the local time of the build
  {{REBUILD_PARAM}}, {{REBUILD_STATE}}   param_bytes_sha256 and initial_model_state_sha256 of the 11-22 rebuild, read from verdict_AB.txt
                     after its SHA is checked; the RECORD lines of mx_v2 and my must be one each and equal
  {{RELEASE_MX}}, {{RELEASE_MY}}         the release lines watch_241_v5r2.py expects (expected_release), built from installer_r2/SCRIPT_SHA256.json
  {{FILE_TABLE}}     a table of the delivery's main files with bytes and SHA-256 (FILES below)
  {{SCAN_SECTION}}   the summary lines of the rule-12 scan (SCAN_FILE); the whole scan is appended as Appendix A
Any other '{{' left stops the build.  Writes OUT only, as a new file.

usage: python -I -B build_report_cl612.py BODY SCAN_FILE OUT"""
import datetime, hashlib, json, os, re, sys

T5 = 'D:/Codex/2026-10-23/task-5/'
ROOT = {'T5': T5, 'C': T5 + 'cl417_exposure_retraining/', 'G3': T5 + 'cl417_exposure_retraining/checks/20261123_cl612/'}
VERDICT = ROOT['C'] + 'checks/20261122_cl526/records/rebuild_01/verdict_AB.txt'
VERDICT_SHA = '8d8b53b28321179e66c5cd932683d7e11023d3301a8f47c10daea7ea1d7d3f85'
PINS = ROOT['G3'] + 'packages/installer_r2/SCRIPT_SHA256.json'
BUS = '00000000_04_00.0'
RUN_IDS = {'mx': ['cl417-mx-s20261007-v3'], 'my': ['cl417-my-smokeb2-s20261007-v3', 'cl417-my-smokeb3-s20261007-v3', 'cl417-my-s20261007-v3']}
FILES = [
    ('revision', 'C/entry_rev11_cl612_r3/src/train_entry.py'),
    ('revision check', 'G3/revision_diff_cl612_r3.py'),
    ('walk facts', 'G3/walk_evidence_cl612.py'),
    ('code facts', 'G3/code_facts_cl612_r2.py'),
    ('revision test', 'G3/revtest/harness_revtest_cl612_r2.py'),
    ('revision test', 'G3/revtest/run_revtest_cl612_r2.py'),
    ('revision test', 'G3/revtest/cases_revtest_cl612_r2.json'),
    ('source query', 'G3/query/build_source_query_cl612.py'),
    ('source query', 'G3/script/query_sources_cl612_241.sh'),
    ('source query', 'G3/query/parse_source_query_cl612.py'),
    ('packages', 'G3/packages/make_payload_cl612_r2.py'),
    ('packages', 'G3/packages/build_packages_cl612_r2.py'),
    ('packages', 'G3/packages/diff_lists_cl612_r2.py'),
    ('packages', 'G3/records/packages_02/CONFIG_DIFF_LISTS_CL612_r2.json'),
    ('packages', 'G3/packages/out_r3/241/00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh'),
    ('packages', 'G3/packages/out_r3/241/00000000_04_00.0/cl417-my-smokeb2-s20261007-v3/start_241.sh'),
    ('packages', 'G3/packages/out_r3/241/00000000_04_00.0/cl417-my-smokeb3-s20261007-v3/start_241.sh'),
    ('packages', 'G3/packages/out_r3/241/00000000_04_00.0/cl417-my-s20261007-v3/start_241.sh'),
    ('watcher', 'G3/packages/watch_241_v5r2.py'),
    ('installer', 'G3/packages/build_installer_cl612_r2.py'),
    ('installer', 'G3/packages/installer_r2/install_watch5_241.sh'),
    ('installer', 'G3/packages/installer_r2/SCRIPT_SHA256.json'),
    ('installer', 'G3/packages/package_checks_cl612_r2.py'),
    ('rehearsal', 'G3/packages/localtest/world_watch5_cl612_r3.py'),
    ('rehearsal', 'G3/packages/localtest/cases_watch5_cl612_r2.json'),
    ('rehearsal', 'G3/packages/localtest/check_watch5_cl612_r2.py'),
    ('rehearsal', 'G3/packages/localtest/wsl_run_watch5_cl612_r3.sh'),
    ('rehearsal', 'G3/packages/localtest/fake_job_cl612.py'),
    ('comparison', 'G3/compare/derive_compare_cl612.py'),
    ('comparison', 'G3/compare/derived/build_v3v2_cl612.py'),
    ('comparison', 'G3/compare/derived/build_smoke_cl612.py'),
    ('comparison', 'G3/script/cmp_v3v2_cl612_241.sh'),
    ('comparison', 'G3/script/cmp_smoke_cl612_241.sh'),
    ('comparison', 'G3/compare/judge_v3v2_cl612_r2.py'),
    ('comparison', 'G3/compare/judge_smoke_cl612_r2.py'),
    ('comparison', 'G3/compare/build_init_records_cl612_r3.py'),
    ('comparison', 'G3/script/read_init_records_cl612_r3_241.sh'),
    ('comparison', 'G3/compare/judge_init_records_cl612_r2.py'),
    ('comparison test', 'G3/compare/localtest/world_cmp_cl612_r2.py'),
    ('comparison test', 'G3/compare/localtest/cases_cmp_cl612_r2.json'),
    ('comparison test', 'G3/compare/localtest/judge_cases_cmp_cl612_r2.py'),
    ('comparison test', 'G3/compare/localtest/wsl_run_cmp_cl612_r2.sh'),
    ('comparison test', 'G3/compare/localtest/world_init_cl612_r2.py'),
    ('comparison test', 'G3/compare/localtest/cases_init_cl612_r2.json'),
    ('comparison test', 'G3/compare/localtest/judge_cases_init_cl612_r2.py'),
    ('comparison test', 'G3/compare/localtest/wsl_run_init_cl612_r2.sh'),
    ('comparison test', 'G3/compare/localtest/standin_verdict_init_r2.txt'),
    ('numbers', 'G3/numbers_cl612_r2.py'),
    ('CL526 check', 'G3/cl526_step6b_check_cl612.py'),
    ('scope', 'G3/agent_scope_cl612_r2.py'),
    ('scope', 'G3/scope_detail_cl612.py'),
    ('agent reports', 'G3/save_map_cl612.py'),
    ('review', 'G3/records/review_01/review_revision.md'),
    ('review', 'G3/records/review_01/review_packages.md'),
    ('review', 'G3/records/review_01/review_judges.md'),
    ('report', 'G3/report_body_cl612.md'),
    ('report', 'G3/build_report_cl612.py'),
    ('report', 'G3/finish_cl612.sh'),
]
sha_bytes = lambda b: hashlib.sha256(b).hexdigest()


def resolve(ref):
    prefix, rest = ref.split('/', 1)
    path = ROOT[prefix] + rest
    if not os.path.isfile(path):
        sys.exit('STOP: %s is not a file' % path)
    return path


body_path, scan_path, out = sys.argv[1:4]
text = open(body_path, encoding='utf-8').read()
text = re.sub(r'\{\{SHA:([^}]+)\}\}', lambda m: sha_bytes(open(resolve(m.group(1)), 'rb').read()), text)
vraw = open(VERDICT, 'rb').read()
if sha_bytes(vraw) != VERDICT_SHA:
    sys.exit('STOP: verdict_AB.txt is not the bound file')
rows = {}
for ln in vraw.decode('utf-8').split('\n'):
    m = re.match(r'^RECORD (\S+) cpu_capability=\S+ .* param_bytes_sha256=([0-9a-f]{64}) initial_model_state_sha256=([0-9a-f]{64})', ln)
    if m:
        rows.setdefault(m.group(1), []).append((m.group(2), m.group(3)))
if len(rows.get('mx_v2', [])) != 1 or rows.get('mx_v2') != rows.get('my'):
    sys.exit('STOP: the rebuild lines of mx_v2 and my are not one each and equal: %r' % rows)
text = text.replace('{{REBUILD_PARAM}}', rows['mx_v2'][0][0]).replace('{{REBUILD_STATE}}', rows['mx_v2'][0][1])
pins = json.load(open(PINS, encoding='utf-8'))
release = lambda arm: ' '.join(['RELEASE', arm] + [x for rid in RUN_IDS[arm] for x in (rid, pins['%s/%s/start_241.sh' % (BUS, rid)])])
text = text.replace('{{RELEASE_MX}}', '`%s`' % release('mx')).replace('{{RELEASE_MY}}', '`%s`' % release('my'))
text = text.replace('{{CLOCK}}', 'Built %s (local time).' % datetime.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M %z'))
table = ['| Part | File (`T5\\...`) | Bytes | SHA-256 |', '|---|---|---|---|']
for part, ref in FILES:
    data = open(resolve(ref), 'rb').read()
    shown = (ROOT[ref.split('/', 1)[0]] + ref.split('/', 1)[1])[len(T5):].replace('/', '\\')
    table.append('| %s | `%s` | %d | `%s` |' % (part, shown, len(data), sha_bytes(data)))
text = text.replace('{{FILE_TABLE}}', '\n'.join(table))
scan = open(scan_path, encoding='utf-8').read()
summary = [ln for ln in scan.split('\n') if ln.startswith(('==', 'window', 'tool_calls_scanned', 'agent_records_found', 'session_record', 'delivered_manifests',
                                                           'not covered', 'scan_end', 'script_sha256'))]
section = ('The scan (`%s`, sha256 %s) lists every tool call of this session and its subagents since the CL587 delivery, matched against '
           'the destructive patterns; nothing is filtered by judgement.  Its summary lines:\n\n~~~~~~~~text\n%s\n~~~~~~~~\n\nThe whole scan is '
           'Appendix A.  The finishing script stops if the scan shows a delivered file rewritten.' % (
               os.path.basename(scan_path), sha_bytes(scan.encode('utf-8')), '\n'.join(summary)))
text = text.replace('{{SCAN_SECTION}}', section)
if '{{' in text:
    sys.exit('STOP: a placeholder is left: %s' % text[text.index('{{'):text.index('{{') + 60])
text += '\n## Appendix A. Rule 12 scan, verbatim\n\n~~~~~~~~text\n%s\n~~~~~~~~\n' % scan.rstrip('\n')
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print('REPORT %s bytes=%d sha256=%s placeholders filled; files in table %d' % (out, len(text.encode('utf-8')), sha_bytes(text.encode('utf-8')), len(FILES)))
