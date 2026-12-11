"""Discipline v3 rule 12 for the CL604 part-3 package of CL436 supplement 12. Read-only; prints raw
matches.

Derived from s56 (same patterns, sections and output). Changed: the window starts at the end of the S56 scan's window
(2026-11-23T11:34:48.295 UTC), so nothing between the two scans is skipped; no workflow ran in this window, so only
the main record is scanned; the table of delivered or fixed files adds the stop report T33S_WAIT and every
script, record and draft fixed since. Not seen here: sends made inside scripts that were already running (w01 sent r14
every 15 minutes until 18:55; w02 sends r14 every 15 minutes from 20:04).
"""
import collections
import hashlib
import json
import pathlib
import re

SESSION = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf.jsonl')
WF = SESSION.with_suffix('') / 'subagents/workflows'
LOGS = [('main', SESSION)] + [('agent', p) for w in ()
                              for p in sorted((WF / w).glob('agent-*.jsonl'))]
SINCE = '2026-11-23T11:34:48.295'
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
    'CORRECTION_02_CL436_STOP_REPORT_CL559_S41.md': 'cb72da8ef9f7278ead202c50477e18c69f09a866d26f998ec45b3a7a2ff248aa',
    's12/src/CORRECTION_02_BODY.md': 'c45649bff0b0a0ca88b19f10d217d8263cfe0bb8fa2450439de9cc2662b0abe8',
    's12/check/s49_scan_commands.py': '5337471861b2e554f0b0e4475d0e02c6b4cd38b3ae1e2b2f9a0ae47159506ca3',
    's12/records/S49_scan_correction02.txt': '800958d61fa3bead873145e03c30c40f7b1777613240011ce3832977053f564b',
    's12/check/s50_assemble_correction02.py': '4cb9747c7819facc5305bb43386e83636f73133f893479162c9eae32cb531320',
    's12/check/w01_poll_241.py': '69ec8feceed145f1d0ee852153eaf96ac08b8e20e4f035d7a0b84b51ebc551ef',
    's12/remote/r18_state_at_t33s_stop.sh': 'fde151a9e461349d430cb46e53d8b3ef148eed3cdc5fafd1735b908742058505',
    's12/records/SSH_r18_state_at_t33s_stop.txt': '6535ddaffcb6201f81cad08d48868525e3a09636f6ff76571870c6aff6c79aa2',
    's12/check/s51_t33s_stop_facts.py': '7d41789389b19135daa0bf5418a0d3bb4df15e53722b179d0b80f284ceb1d8e7',
    's12/records/S51_t33s_stop_facts.txt': '663226241a56b9e877ef28784665122cd767ddc7a2c99045146b4eea0428d74c',
    's12/check/s52_assemble_t33s_stop.py': 'e98144fd62f80044d1cffd7fe7ba338d86fc20c0382df71db61ea1f869571f4d',
    's12/records/PREVIEW_STOP_T33S_r1.md': 'e9da59145d36a5fe5c1e1bc024a3daf0ca81150299b4014dea812c96c26d9c7e',
    's12/src/STOP_BODY_12_T33S.md': '3412365b686c4016019682fb0e184bd607efdbd684c5f849747603f5e31dd3c9',
    's12/check/s53_workflow_scope.py': '00f11a2cda9094eb50fe3ee2fc92d519b9b7e5f1a74491c21eb41f286d18245a',
    's12/check/s54_review_evidence.py': '482c50601d3ee82c048774abffe883dd86d2e6887eb9e2faf17227594805095a',
    's12/check/s55_review_record.py': 'b7d7f6d0402d1ef30061181049eea00b6f05c8dc927b3bfbdefdc4d7dea0f88b',
    's12/src/STOP_BODY_12_T33S_r2.md': '432cbd41d29857e5affd2c28da13bf8417c104e9f527ecb442c94cd537f3e759',
    's12/check/s58_assemble_t33s_stop_r2.py': '532c26b2d19a909f4804db43e8887556964786981437a72afa7e56f2cf0619a7',
    's12/check/s57_review_rederive.py': '6ecb7313e150c661e1d0a435ab6efcc7bb93bf4be35136b82961b4eb0ac0b6ee',
    's12/records/S57_review_rederive.txt': 'ec2f6503cec331be145446784214a699b9a58a8e3e9f7ef5e318b1f16c8017b1',
    's12/records/S53_workflow_scope.txt': 'c6ea8938cb4829920fa8def0c43532de17270fc400d7a52598502f4d38b7f7dd',
    's12/records/S54_review_evidence.txt': '48166d0b494bda65126d9982d67aac139148ebcbcf924a43306cc6dcdb545157',
    's12/records/S55_review_record.txt': '399e1638404ff94504d0b81f125df3ffb466ca0dddd59a460fd1243debf774cb',
    's12/records/A05_review_facts.txt': '6107031b3196009edb966d84f9c53453a00fa620ca55434097b0a37f6d230b74',
    's12/records/A05_review_proposal.txt': '929b496daf1eb8f75faaa96dd38776cf59a9f96a3762fd5ad59a1f4572c526b9',
    's12/records/A05_review_discipline.txt': '029e01519adada59de6ad651a1cceb57c8b9b32a5bc283209d5c903618e190be',
    's12/records/B18_preview_t33s_stop.txt': '1c62db04a47db4c0800bb3250cadada452070b8efd9306849715a04578d292eb',
    's12/records/T13_r18_before_send.txt': '48fb9194435971b842b35cdf5445be8994b5ef1cebfa2375173dfc53ff37966f',
    's12/records/T14_s51_before_run.txt': '7489f1b471691b50da0a37efcca653253b11cd6d5817c18cc12b7afb111d1c92',
    's12/records/T15_review_t33s_before_run.txt': 'cbe07414a6bfc0d4280e1362e8175f728294090e782d3d17d39fec1f8ddeeb61',
    's12/records/T16_s57_before_run.txt': '59941485f089366478e0f52f9d7663f44c79fa5d37f3c59ad33787f6d60e577d',
    'STOP_REPORT_CL436_SUPPLEMENT_12_T33S_WAIT.md': '04f0d931909f17b3860c5819b22fcc21983d0d0ecb1a31720fb91c891a702e19',
    's12/check/s56_scan_commands.py': '380c44e43fd64929ff0d34d76321c89ca85631f46d4b7ce97007e2379a53b604',
    's12/records/S56_scan_t33s_stop.txt': 'd0d121550689fb051994d97cac6474bf32cebd40c0d9cff0081224075750c436',
    's12/records/B19_assemble_t33s_stop.txt': 'd264318355fb6267583a96f09afd735a6cac975f51b059a6d4e1a84fe4c9f3fc',
    's12/src/STOP_T33S_SCAN_NOTES.md': '326696e560433d9c3462da6f0011eee74c03d451dc3307768e1b26fc8eb27c9b',
    's12/records/T17_s56_before_run.txt': 'b916e93dab63280e86f54f4384b1e359b91ab16bcc23de49238f6800d2e7cf7a',
    's12/check/w02_poll_dev32.py': '85eaf7d1eca438f552aa0810d7d3acde6f3f0dffebbc59de43bc9c6bedc7b533',
    's12/records/T18_w02_before_start.txt': '6ce91f9c2dae5b6e73c6488c52074a9803581e031fd1fdcb7781003c735754db',
    's12/records/W02_poll_selftest.txt': '726641282550c79ebc06517ef98b63c2746b6675256fef3cd961a229f24d9a30',
    's12/remote/r19_fetch_dev32_formal_r2.sh': '52d0211e693238875523701dfdf93931403a305866159f6dacbaf6998b69083d',
    's12/check/s59_dev32_formal_check_r2.py': 'c4d101836a049fae5fe516f4f6fd4cc762c3486fc3c1a1f01e12d5af3f81bf45',
    's12/records/T19_dev32_fetch_check_before_done.txt': 'b297f8aa1352f50d16ca660a21813fc00e6f395e63ca47533995aeb103c96ff2',
    's12/records/T20_part3_package.txt': 'c84e3e9dad9c7e5d77ee75b13a34b6829decb47655a2a96cb8ca4941448f4975',
    's12/remote/part3/master33_part3.sh': '97b1bd33ed2be6ba04131a40bfacf259657dec41119833c5b14957f7ff93dba5',
    's12/remote/part3/launch33_part3.sh': '17b46a2a0c39353e6afd40fe201dac7ce25b322b2aee8854fadd179b0c15d380',
    's12/remote/part3/TESTS_PART3.sha256': 'afae7f15d1f317c538f5c5550ec68834c69c6ca5931898a9763c77fe6b877153',
    's12/remote/r21_deploy_part3.sh': '34cb5f64a325ddc27f5cfe3a30259ac91a4ebfde0e6f4137aeee0334e9209738',
    's12/remote/r22_launch_part3.sh': '5177b86f8a8cc901f4d48ffd6dce555b3a371aaafe0810ae7c167dd72b1482d1',
    's12/remote/r20_state_part3_oneshot.sh': 'b2b7ea6f39532f1d4f2086e772b471dd2dff5dbc6b3821ba1212a3b9747d0bc2',
    's12/check/w03_poll_part3.py': 'e0270c81b1d88ccfa58c4e9a40747769ed53b291369e0de53dca809f5d25206f',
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
