# -*- coding: utf-8 -*-
"""Rules 12 and 13 over the subagent transcripts of the two seal-check workflows (wf_bbcdb194-5fd, wf_cd2f1bed-268).

Supersedes scan_agent_calls_02.py for these two runs only (that file is kept and still serves the earlier runs).
Why, written before this runs: _02 takes each agent's allowed files from a 'FILES YOU MAY READ:' block, which these two
prompts did not use; their prompts named files in prose lists.  Change: the allowed set is written out below, file by
file, as the union of the files the workflow's prompts named (rule 13 note: explicit file lists in scripts).  A call is
OUTSIDE unless it is StructuredOutput, or Read / Grep whose path is one of those files.  Same printing and exit rule.
usage: scan_agent_calls_03.py WORKFLOW_DIR
"""
import collections
import hashlib
import json
import pathlib
import sys

T = 'D:\\Codex\\2026-10-23\\task-5\\'
C = T + 'cl308_womd_noise_controls_presealing\\'
G1 = C + 'wave1\\fetched\\final\\'
ALLOWED = {
    'wf_bbcdb194-5fd': [C + 'wave1\\code\\' + n for n in ('cl308_gpu.py', 'cl308_common.py', 'cl308_config.json', 'stage.sh',
                                                       'chain.sh', 'cl308_consumer.py')] +
    [C + 'wave2\\records\\manifest_w2.sha256', C + 'wave2_plan\\WAVE2_RUN_PLAN.md', C + 'wave2\\records\\ARCHIVE_WAVE1.json'] +
    [G1 + 'gates\\' + n for n in ('SEED_SEAL_20261006.json', 'SEED_SEAL_20261007.json', 'ACCEPT_20261006.json',
                                  'ACCEPT_20261007.json', 'CODE_PIN.json', 'GATE_R_20261006.json', 'GATE_V_20261006.json')] +
    [G1 + 'logs\\' + n for n in ('seal_20261006.log', 'seal_20261007.log', 'accept_20261006.log', 'accept_20261007.log')] +
    [G1 + 'status\\H5GUARD.jsonl', G1 + 'remote_listing.txt'] +
    [T + 'cl477_cl308_wave2\\PROMPT_CL477_cl308_wave2_run.md', T + 'cl539_rulings_0054\\RULING_CL308_W2_SIX_QUESTIONS.md',
     T + 'cl541_cl308_hold_script\\RULING_CL308_W2_HOLD_SCRIPT_APPROVED.md',
     T + 'cl552_cl308_outage_0209\\RULING_CL308_OUTAGE_0209_ACKNOWLEDGED.md'] +
    [C + 'wave2\\resume01\\' + n for n in ('s89_partition.template.sh', 'fetch_partition.py', 'check_partition.py',
                                           'check_partition_02.py')],
    'wf_cd2f1bed-268': [C + 'wave2\\resume01\\' + n for n in ('s91_seal_accept.template.sh', 'fetch_seal.py', 'check_seal.py',
                                                              'check_seal_02.py')] +
    [C + 'wave2\\records\\review_seal_20261007_20261123_080915\\RAW.txt',
     C + 'wave2\\records\\SEAL_REHEARSAL_20261007_CHECK_02_OUTPUT.txt', C + 'wave1\\code\\cl308_gpu.py',
     C + 'wave1\\code\\cl308_consumer.py', C + 'wave2_plan\\proposed\\cl308_common.py', C + 'wave1\\code\\stage.sh',
     C + 'wave1\\code\\chain.sh', C + 'wave2\\launcher\\built\\cl308_w2_launcher.py',
     C + 'wave2\\records\\PARTITION_REVIEW_N1_0_CHECK_OUTPUT.txt', C + 'wave2\\records\\review_binding_now\\RAW.txt'],
}

if len(sys.argv) != 2:
    sys.exit('usage')
D = pathlib.Path(sys.argv[1])
allowed = {x.lower() for x in ALLOWED[D.name]}
paths = sorted(D.glob('agent-*.jsonl'))


def norm(p):
    return str(p).replace('/', '\\').lower()


count, outside = collections.Counter(), []
for path in paths:
    data = path.read_bytes()
    calls, results = [], {}
    for line in data.decode('utf-8', 'replace').splitlines():
        try:
            r = json.loads(line)
        except ValueError:
            continue
        c = (r.get('message') or {}).get('content')
        if not isinstance(c, list):
            continue
        for x in c:
            if isinstance(x, dict) and x.get('type') == 'tool_use':
                calls.append((r.get('timestamp'), x['name'], x.get('input', {}), x['id']))
            elif isinstance(x, dict) and x.get('type') == 'tool_result':
                results[x.get('tool_use_id')] = len(str(x.get('content')))
    print('#', path.name, hashlib.sha256(data).hexdigest(), 'calls', len(calls))
    for ts, name, args, uid in calls:
        p = args.get('file_path') if name == 'Read' else args.get('path') if name == 'Grep' else None
        ok = name == 'StructuredOutput' or (name in ('Read', 'Grep') and p is not None and norm(p) in allowed)
        count[name] += 1
        what = (p or '') + ('' if name != 'Grep' else ' pattern=%r' % args.get('pattern', '')[:80])
        if not ok:
            what = json.dumps(args, ensure_ascii=False)[:300]
        print('  ', 'listed ' if ok else 'OUTSIDE', ts, name, what, '' if ok else 'result length %s' % results.get(uid))
        if not ok:
            outside.append((path.name, ts, name))
print('allowed files', len(allowed), 'transcripts', len(paths), 'calls', json.dumps(dict(sorted(count.items()))),
      'outside', len(outside))
print('not covered: what an agent was shown inside its prompt; line ranges inside a listed file (opening a named file is '
      'allowed, note 01 point 4)')
sys.exit(1 if outside or not paths else 0)
