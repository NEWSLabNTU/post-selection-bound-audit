"""Discipline v3 rule 12 for correction 02 of CL436 supplement 12. Read-only; prints raw matches.

Derived from s42 (same patterns, sections and output). Changed: the window starts at the end of the S42 scan's window
(2026-11-23T02:03:47 UTC, i.e. 10:03:47 +08:00), so nothing between the two scans is skipped; the agent records of the
second review workflow wf_961812c4-951 are scanned as well; the table of delivered or fixed files adds the S41 stop report
and every check, build and draft fixed since. Not seen here: sends made inside scripts that were already running (w01
sends r14 every 15 minutes).
"""
import collections
import hashlib
import json
import pathlib
import re

SESSION = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf.jsonl')
WF = SESSION.with_suffix('') / 'subagents/workflows'
LOGS = [('main', SESSION)] + [('agent', p) for w in ('wf_d416c5a0-5db', 'wf_961812c4-951')
                              for p in sorted((WF / w).glob('agent-*.jsonl'))]
SINCE = '2026-11-23T02:03:47'
S = pathlib.Path(__file__).resolve().parent.parent
R = S.parent
PAT = [('DELETE', r'(?<![\w-])(rm|rmdir|del|Remove-Item)\s|rmtree\(|os\.(remove|unlink|rmdir)\(|\.unlink\('),
       ('MOVE', r'(?<![\w-])(mv|Move-Item)\s|os\.(replace|rename)\('),
       ('OVERWRITE', r'\bsed\s+-i|(?<![\w-])(cp|tee|truncate|Copy-Item|Set-Content|Out-File)\s'
                     r'|\.write_(bytes|text)\(|open\([^\n]*,\s*["\'][wa]b?["\']|copytree\(|copyfile\('),
       ('KILL', r'(?<![\w-])(kill|pkill|killall|taskkill|Stop-Process)\s|os\.kill\(|\.terminate\(\)')]
REDIR = re.compile(r'(?<![-=<>&\d])>>?\s*(?!/dev/null|&)(["$/.][^\s;|)]*|[A-Za-z_][\w./-]*)')
FIXED = {
    'REPORT_CL436_SUPPLEMENT_10.md': '432332e39c9e79d02e0a09c60c90d1697b58b0a121cb5d1a0a4c17f21dffaa7e',
    'FREEZE_CANDIDATE_CL436_dev32.md': 'd5ae1f9373144091333f82e4640298c76b21dcb7c0dd033e5125750fa0681c14',
    'SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md': '322b14268f0fb9000ed6c40614139d93f0b038d11310d21ef038bd59b1b0983c',
    'CODE_SHA256SUMS_CL436_dev32.txt': '097e00a79f87615be8fc80e7d5cc2a0d530d3212f009c2e0b73caefae775219c',
    's10/stage/dev32.tar': '9285466893a08a1bd3680a9258e957719e0c49a61aed482eb5717f729601ea3b',
    'STOP_REPORT_CL436_SUPPLEMENT_12_ITEM_J.md': 'be48f03454c332b844aec56b7cc513af62034a4d84514e1ce9b1ae2e3a8a57c5',
    'STOP_REPORT_CL436_SUPPLEMENT_12_ITEM_J_r2.md': '25080095c106c9e16384a96c920f7bad75901e9613c82a00545566fe015935e6',
    'STOP_REPORT_CL436_SUPPLEMENT_12_RULE13.md': '5c046ffa7170f92daa715f0a26af502eec9ddb421e3e9827531e04159c3e1c58',
    'STOP_REPORT_CL436_SUPPLEMENT_12_SSH_COLLISION.md': 'd4a05788bbe1537d2a0f51a19273370862f3064eed52036297b81a82806555cb',
    'CORRECTION_01_CL436_STOP_REPORT_SSH_COLLISION.md': 'aa875d69fd688a7052e2b82078275312d42eb1037af8dc1cb68d0533688141a9',
    'STOP_REPORT_CL436_SUPPLEMENT_12_S35.md': '0f6d1ed1c785d48ddb822f25fdb79e527912f58a1d5d64492180a46a3fd92829',
    'STOP_REPORT_CL436_SUPPLEMENT_12_CL559_S41.md': '8d7753c40d97ea36123a44bcb1d350d0b3e62a6c0649b3f852510eb6cb01545b',
    's12/stage/dev33.tar': '07f382a5455e6d9dfb0d0a4fa60fc4378c7d222369ccb7917a6163ecd0e78d7e',
    's12/stage/dev33.tar.sha256': 'eb1202d990af1455e5449f12dd4f4da0f088e0230bfd516fff5b1ab0e9c782a5',
    's12/stage/dev33_vs_dev32.diff': 'ecdb9d73c35e434b5ebfaa9bb09a952ec114ac8978a78166b8091d485a8e5411',
    's12/stage/dev33_vs_dev29.diff': 'b3d9118511c96a5700bbb4eaa42f034f6651c19ceccf40fd46cea87251f02772',
    's12/preaccess/s1_prepare_check_r2.py': '2dc8d5fefc28e6e2819c0adf73b165476090bd4dec5bb3f72b2d7df9cd9500aa',
    's12/tests/TESTS.sha256': '19fc760f0e040a2c4ff8772e812ea14714d82622f4f2797a43c2fc7a6fbea560',
    's12/remote/master33.sh': '76486414889187834bb67e58e3567022ff57c38661f118626f6d9c1e19e640a4',
    's12/src/SKETCH_D_dev33_not_applied_r2.diff': '19f352043a4cc7a87f7893a17a1a4396d97800f66fe07b13ef4888ae294f1c25',
    's12/src/CL559_ADD_r1.md': 'd4f4d58c6faa14678f6d052441cb135514381a2c88b008bb9eb3a5eeb8a67686',
    's12/src/SECTION_12_ITEMS_A_TO_F_r4.md': 'f80be5e21588d86feeee3e212c485f4d4c9f82bc6013e1efb44d76c27a694556',
    's12/src/SECTION_12_ITEMS_A_TO_F_r5.md': '0824a02ec7bd9d54a3e2878e043b6361e24193af3fa3f85b309894b06424f328',
    's12/src/SECTION_12_ITEMS_A_TO_F_r6.md': 'c926c1a0f6394b2c6b5cde5857619f2a7e365f92be1ce87c1a8ce45f96535a8f',
    's12/src/SECTION_RELEASE_GAPS_r6.md': 'edc6cf928e0b7ef01de11c0d21895a2bd318ec21192f17845a1ae0e2aa7e1c3d',
    's12/src/SECTION_RELEASE_GAPS_r7.md': '4aaa710cea74273053f7a2a9b6973d3009ceb6e9c34c2076685da5c2d03bfd1e',
    's12/src/SECTION_PROCESS_ORDER_r3.md': 'b28ac4efa80497c20622cd6be1800d4eb84149cce97cca5ebb42a03a6bf0c26c',
    's12/src/SECTION_PROCESS_ORDER_r4.md': 'e01af499fcec99c38373dedda987229bf0b5e126f3e634bc2fed468dcc060d3a',
    's12/src/CL436_REVIEW_FIX_r1.md': 'ef5770da5d1e325f0845fcf6130f64f6a030f2efd930de44ef8572dfb85accd2',
    's12/src/STOP_BODY_12_S41.md': 'a93d5f7038b0e233ede855bcadb8bd0adcd7aa1bfaf0003d183e7f91549f0acd',
    's12/check/s41_cl559_points.py': 'a1c849b90d64702fe53da824bf0b4712fa005f4f4b2e8933cc881ca88d961228',
    's12/check/s41_cl559_points_r2.py': '8d315a1a5eb0d5354adfe8eca6aad583e81cf6110f9adf6ff5820dbc7c34bd93',
    's12/check/d41_joint_import_lines.py': '41d6a50e128f335abc6403341166d4d00427a1105e3315e969f870e31d15c8af',
    's12/check/d42_ast_imports.py': 'cbbe569e7b9ce4ec0a4ad41a28847d0120cf73f388d9e4b5b6ffec4594911bad',
    's12/check/s42_scan_commands.py': '285ec354ea0167221cd6a049f8e2039147392002b3fc32331a941ba0efd380ae',
    's12/check/s43_assemble_cl559_stop.py': '0a1d109e9e7ea774cc42d850124b3fe6b621dd85cc500815fa375792f1a3f22c',
    's12/check/s44_workflow_scope.py': 'f2345de54b3f371a10df2d4b51c5615df40d559ac1d172de7014a2c14a368963',
    's12/check/s45_review_evidence.py': 'e13b6f96aed8ad96353b718bcdc47a4ace45d4ce1d6593663b2a280b8d8bf0c2',
    's12/check/s46_review_record.py': 'da6a9a5a0fd2331f91b7b2110345d3fc26cbc69ff45cc76ca7afa9abe510eb90',
    's12/check/s47_review_rederive.py': 'd1e5d47e9343498f12caff98668c18bd2050a43450297cd83946f6c7e2a024f4',
    's12/check/s48_review_fix_drafts.py': '02a8fdfa10f24c8da6b7e62a69da734c71b9fe2497e2a4a04b100044e364633e',
    's12/build/build_cl559_drafts.py': '9c74f5fa2e092591fdb81bc94ef7b024f2bcc63ab1cfcdec2121a3edceefbf5f',
    's12/build/build_cl567.py': '77262b3b0a9b4d89e716ca6a657639f4efc732551abde990d7718acb449ab35f',
    's12/build/build_review_fix.py': 'bb0aa01cec3baad7864e23aa402900d0bd87a58105ff02772ef9602768724962',
    's12/records/L01_ast_imports_joint_main.txt': '3a899b7140ab2df09d729e7f90165ffb84ad74171314bac79a539ec31acf10b7',
    's12/records/L02_ast_imports_dev33.txt': '2b6f0431b51cc94c56923b5ad3924e7ac939de25bcc19e434119d82158eb987d',
}


def hits(text, shell):
    for line in text.split('\n'):
        kinds = [k for k, rx in PAT if re.search(rx, line)]
        if shell and REDIR.search(line):
            kinds.append('REDIRECT')
        if kinds:
            yield '+'.join(kinds), line.strip()[:220]


calls, results, seen = [], {}, set()
for who, path in LOGS:
    with open(str(path), encoding='utf-8') as f:
        for raw in f:
            try:
                r = json.loads(raw)
            except ValueError:
                continue
            if (r.get('timestamp') or '') < SINCE:
                continue
            c = (r.get('message') or {}).get('content')
            for x in c if isinstance(c, list) else ():
                if not isinstance(x, dict):
                    continue
                if x.get('type') == 'tool_use' and x['id'] not in seen:
                    seen.add(x['id'])
                    calls.append((r['timestamp'], x['name'], x.get('input', {}), x['id'], who))
                elif x.get('type') == 'tool_result':
                    results[x.get('tool_use_id')] = (str(x.get('content')), bool(x.get('is_error')))
calls.sort(key=lambda c: c[0])
print('window (UTC)', calls[0][0], 'to', calls[-1][0], '| distinct tool calls', len(calls))
print('by record', dict(collections.Counter(c[4] for c in calls)))
print('tools', dict(collections.Counter(c[1] for c in calls)))
count, named = collections.Counter(), set()
shell = [c for c in calls if c[1] in ('Bash', 'PowerShell')]
writes = [c for c in calls if c[1] in ('Write', 'Edit', 'NotebookEdit')]
print('## 1 shell commands', len(shell))
for ts, name, i, uid, who in shell:
    cmd = i.get('command', '')
    named |= {re.split(r'[/\\]', m)[-1] for m in re.findall(r'[\w./:\\-]+\.(?:py|sh)\b', cmd)}
    for k, line in hits(cmd, True):
        count.update('1:' + x for x in k.split('+'))
        print(ts[11:19], who, k, '|', line)
for c in writes:
    base = re.split(r'[/\\]', c[2].get('file_path', ''))[-1]
    if base.endswith(('.py', '.sh')):
        named.add(base)
print('## 2 script bodies')
missing = []
for base in sorted(named):
    found = [p for p in (S / sub / base for sub in ('check', 'remote', 'build', 'tests')) if p.is_file()]
    if not found:
        missing.append(base)
    for p in found:
        print('#', p.relative_to(R).as_posix(), hashlib.sha256(p.read_bytes()).hexdigest())
        if 'scan_commands' in base:
            print('  (a scanner: its own patterns are not printed again)')
            continue
        for k, line in hits(p.read_text(encoding='utf-8', errors='replace'), p.suffix == '.sh'):
            count.update('2:' + x for x in k.split('+'))
            print('  ', k, '|', line)
print('named in a command, not a script of s12/{check,remote,build,tests}:', missing)
print('## 3 file-writing tools')
for ts, name, i, uid, who in writes:
    how = 'created' if 'created successfully' in results.get(uid, ('',))[0] else 'changed_or_failed_or_pending'
    count['3:' + how] += 1
    print(ts[11:19], who, name, how, i.get('file_path'))
other = [c for c in calls if c[1] in ('TaskStop', 'KillShell', 'Agent', 'Workflow', 'Skill')]
print('## 4 stop, agent, workflow, skill tools', len(other))
for c in other:
    print(c[0][11:19], c[4], c[1], c[2].get('description'))
print('## 5 remote calls in shell commands')
for ts, name, i, uid, who in shell:
    for m in re.finditer(r'ssh_log\.py (\S+) --(script|cmd) (\S+)', i.get('command', '')):
        count['5:remote'] += 1
        print(ts[11:19], who, m.group(1), m.group(3))
errors = [c for c in calls if results.get(c[3], ('', False))[1] or 'Traceback (most recent call last)' in
          (results.get(c[3], ('', False))[0] if c[1] in ('Bash', 'PowerShell') else '')]
print('## 6 tool calls refused, denied or failed, and shell outputs holding a traceback', len(errors))
for c in errors:
    print(c[0][11:19], c[4], c[1], c[2].get('description'))
print('## 7 files delivered or fixed, recomputed')
bad = 0
for rel, want in FIXED.items():
    same = hashlib.sha256((R / rel).read_bytes()).hexdigest() == want
    bad += not same
    print('same' if same else 'DIFF', want, rel)
print('compared %d | different %d' % (len(FIXED), bad))
print('## counts', json.dumps(dict(sorted(count.items()))))
