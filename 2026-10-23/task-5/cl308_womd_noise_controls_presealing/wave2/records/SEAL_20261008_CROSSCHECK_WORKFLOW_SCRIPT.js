export const meta = {
  name: 'cl308-seal08-crosscheck',
  description: 'Read-only independent recomputation of the seed-08 seal and acceptance check outputs, with skeptic verification',
  phases: [
    { title: 'Recompute', detail: 'six read-only lenses over named files' },
    { title: 'Verify', detail: 'one skeptic per mismatch or concern' },
  ],
}

const T5 = 'D:\\Codex\\2026-10-23\\task-5\\'
const B = T5 + 'cl308_womd_noise_controls_presealing\\'
const W = B + 'wave2\\'
const R = W + 'records\\'
const X = W + 'resume01\\'
const WW = R + 'watch_w2b\\'
const D = R + 'review_seal_20261008_20261123_230034\\'
const RAW = D + 'RAW.txt'
const REQ = D + 'REQUEST.sh'
const CHK = R + 'SEAL_20261008_CHECK_03_OUTPUT.txt'
const VAL = R + 'SEAL_20261008_VALUES_OUTPUT.txt'
const CMP = R + 'SEAL_20261008_VALUES_COMPARE_OUTPUT.txt'
const FET = R + 'SEAL_20261008_FETCH_OUTPUT.txt'
const PARTS = ['N1_0', 'N1_1', 'N1_2', 'N1_3', 'N1b_0', 'N1b_1', 'N1b_2', 'N1b_3', 'N2_0', 'N2_1'].map(p => R + 'PARTITION_REVIEW_' + p + '_CHECK_OUTPUT.txt')
const LOCAL = [R + 'manifest_w2.sha256', R + 'review_w2a_close\\CODE_PIN.json', R + 'review_w2a_close\\GATE_V_20261008.json',
  R + 'review_r_20261008\\GATE_R_20261008.json', B + 'wave2_plan\\proposed\\cl308_common.py', R + 'ARCHIVE_WAVE1.json',
  R + 'review_binding_now\\RAW.txt']
const CODE = [X + 'check_seal.py', X + 'check_seal_03.py']

const RULE13 = '**检索只在点名的范围内做。** 内容检索（`grep -r`、Grep、`find` 加内容匹配、任何递归读文件的工具）只对派发点名的文件和目录做；派发没有点名而你认为需要的，先停下问。不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做递归检索或遍历。交给子代理或工作流的提示里原样带上这一条。发现自己或代理越了范围：立即停下，列出每一次越界的命令、范围、输出里出现了什么，写进报告，由审查方裁定是否需要登记。'

const HEADER = [
  'You are an independent read-only checker for the seal and acceptance of seed 20261008 in CL308 wave 2. The chain W2B ran ten positive partitions, then seal_20261008 (22:08:38 to 22:35:40) and accept_20261008 (22:35:40 to 22:59:42), and the launcher wrote CHAIN_ENDED at 23:00:08. A saved fetch (fetch_seal_02.py, template s91_seal_accept_02) read the result once into RAW.txt; check_seal_03.py (which amends check_seal.py in memory) checked it with --self-test; seal_branch_values.py printed observed and expected values; compare_check_lines.py compared the two. Your job is to recompute what you can from the source files and report every mismatch. You change nothing.',
  '',
  'Tool rule: use only the Read tool, and only on the exact paths listed under FILES YOU MAY READ. Do not use Grep, Glob, Bash, PowerShell, Write, Edit, or any other tool, and do not read any other path. If a claim needs a file that is not listed, do not look for it: put it in not_verifiable and name the file. Large files: read them in parts with offset/limit.',
  '',
  'Rule 13 of the check discipline (verbatim; it applies to you; the file list below is the named scope):',
  RULE13,
  '',
  'Do not try to compute SHA-256 digests or decompress anything (you cannot); comparing two digest strings as text is fine. The main thread recomputes all digests itself.',
  'The check output has a real-run section that ends with the line "checks N, different D", followed by self-test runs on deliberately mutated inputs, in which DIFFERENT lines are expected; only DIFFERENT lines before the summary line would be failures.',
  'Severity: "mismatch" = a value in a record differs from what the sources give; "concern" = a possible problem you could not settle; "note" = an observation only. Every finding cites the file name and quotes the exact line(s). In checked, list every item you compared and its result, so the scope of your check is on record. If everything matches, return an empty findings list. Do not report style or wording preferences.',
  '',
].join('\n')

const fileBlock = files => 'FILES YOU MAY READ:\n' + files.join('\n') + '\n\n'

const LENSES = [
  {
    key: 'seal-side',
    files: [CHK, RAW].concat(CODE, LOCAL),
    task: [
      'TASK (lens: the seal-side checks, P* and S*). From check_seal.py and its _03 amendment, learn how each P and S check reads RAW.txt and the local files. Then, for every P* and S* line in the real-run section of SEAL_20261008_CHECK_03_OUTPUT.txt, recompute the comparison from RAW.txt and the listed local files where you can (rc lines, STOP/YIELD and hold record, code on 241 vs manifest_w2.sha256, receipts sent and their digests and sizes, seal identity and pass fields, R/V/K/roster/pseudotruth receipt bindings, code pin, identity map, seal constants vs cl308_common.py, seal log partition lines and result, seal H5GUARD line). State for each check: recomputed / matches, or which input you lacked.',
    ].join('\n'),
  },
  {
    key: 'accept-guard-side',
    files: [CHK, RAW].concat(CODE, [R + 'manifest_w2.sha256', B + 'wave2_plan\\proposed\\cl308_common.py']),
    task: [
      'TASK (lens: the acceptance-side and guard checks, A1, A3, H5GUARD, G1, G2 and the /home check). From check_seal.py and its _03 amendment, learn how each reads RAW.txt. Then recompute each of these lines in the real-run section of SEAL_20261008_CHECK_03_OUTPUT.txt from RAW.txt: acceptance identity and pass fields; acceptance partitions vs seal counts and EXPECT (cl308_common.py); N2 kinds add up to rows; acceptance log; the H5GUARD sequence (10 positive lines, then one seal line, then one acceptance line) and zero counts; monitor lines for both stages; guard unchecked count; guard ticks in the seal-to-acceptance interval and largest gap (only if readable; the guard record may be compressed); chain_W2B.out; CHAIN_W2B counts; CHAIN_ENDED rc, stops and its time after the acceptance end; /home available.',
    ].join('\n'),
  },
  {
    key: 'branches-08',
    files: [VAL, CHK, RAW, R + 'SEAL_REHEARSAL_20261007_VALUES_OUTPUT.txt', X + 'seal_branch_values.py', X + 'check_seal_03.py', X + 'check_seal.py',
      R + 'STATUS_W2_SEAL_CHECK_PREP.md', R + 'STATUS_W2_CL557_RECEIVED.md'],
    task: [
      'TASK (lens: the branches that only run on seed 08, marked TAG in SEAL_20261008_VALUES_OUTPUT.txt). STATUS_W2_SEAL_CHECK_PREP.md section 6 and STATUS_W2_CL557_RECEIVED.md section 2 list them: A2 receipt time bounds; A4 against the ten partition reviews; V2; S7 pin binds this seed; G2 guard interval from seal start to acceptance end; CHAIN_W2B "1 1 0"; CHAIN_ENDED parsing; and the S6/S7/S8 "this wave" items, expected False on seed 08.',
      '1. For each TAG line, quote the check name, the VALUE got and want lines, and recompute them from RAW.txt (and the DETAIL lines, which print the raw times and epochs). In particular: the A2 ordering seal start <= seal written <= file time <= acceptance start <= checked <= written, using the DETAIL epoch and mtime values; the four input files last written before the seal started (compare the mtimes with the seal start epoch); the G2 interval endpoints against the stage lines in RAW; CHAIN_ENDED time after the acceptance end epoch.',
      '2. Compare with SEAL_REHEARSAL_20261007_VALUES_OUTPUT.txt: confirm that these branches did not run (or ran differently) on the 07 rehearsal, and that no TAG appears there.',
      '3. Confirm that seal_branch_values.py only adds print lines and does not change any comparison (read it against check_seal_03.py).',
    ].join('\n'),
  },
  {
    key: 'manifest-vs-partitions',
    files: [RAW, CHK].concat(PARTS),
    task: [
      'TASK (lens: A4 and V2 recomputed independently). Each of the ten partition check outputs ends with four lines "metadata to hold against the seal manifest: NAME DIGEST SIZE" for HEADER.json, INDEX.jsonl, LAUNCHES.jsonl and RUNS.jsonl, and a line "checks 59, different 0". RAW.txt holds the seal manifest metadata lines for the same 40 files.',
      '1. Build the table of 40 (partition, file, digest, size) from the ten partition check outputs, and the table from RAW.txt. Compare entry by entry and list any difference (digest or size), missing or extra entry.',
      '2. For each partition check output, confirm: "checks 59, different 0", the "script check_partition_02.py sha256 before" and closing "script sha256 after" strings are equal and the same across all ten, and the file ends with "===== end rc 0".',
      '3. Confirm the A4 and V2 lines in the real-run section of SEAL_20261008_CHECK_03_OUTPUT.txt say what you found.',
    ].join('\n'),
  },
  {
    key: 'run-integrity',
    files: [FET, REQ, X + 's91_seal_accept_02.template.sh', X + 'fetch_seal_02.py', R + 'SEAL_CHECK_PRE_RUN.sha256', R + 'SEAL_VALUES_PRE_RUN.sha256',
      CHK, VAL, CMP, R + 'SEAL_REHEARSAL_20261007_CHECK_03_OUTPUT.txt', R + 'SEAL_REHEARSAL_20261007_VALUES_COMPARE_OUTPUT.txt',
      R + 'review_seal_20261007_20261123_082114\\REQUEST.sh'],
    task: [
      'TASK (lens: the runs themselves).',
      '1. REQUEST.sh for 08 against s91_seal_accept_02.template.sh and fetch_seal_02.py: list every substitution (expected @SEED@ = 20261008 and @G@ = gates) and every other difference, and compare with the 07 rehearsal REQUEST.sh. Then check the body contains none of: sudo; kill, pkill, renice or any signal; rm, mv, cp, tee, or any redirect or write anywhere; a here-doc; python; reading other users\' process command lines; anything that reads WOMD evaluation truth, a nuPlan H5, or DEV_TRUTH_ACCESS_LOG.md; opening an HDF5 file; installing anything. Quote any line that comes close.',
      '2. Fetch output: exactly one ssh_log call, rc 0, the directory name.',
      '3. Every script run (fetch, check, values, compare): "script ... sha256 before" equals the closing "script sha256 after", equals the entry in SEAL_CHECK_PRE_RUN.sha256 or SEAL_VALUES_PRE_RUN.sha256, and the runner digest equals its listed entry; each ends with "===== end rc 0".',
      '4. Self-test: list the self-test mutation names (lines "SELF-TEST CAUGHT: ...") in the 08 check output, confirm there are 24 and "self-test mutations 24, missed 0 []", and compare the set with the 07 rehearsal check output.',
      '5. The compare output: "compared lines 68 68", the summary lines, SAME. The 07 rehearsal compared 69 lines; explain the difference from the two check outputs (for example a NOT IN REHEARSAL line on 07 only).',
    ].join('\n'),
  },
  {
    key: 'stop-conditions',
    files: [CHK, VAL, RAW, WW + 'W2B_WATCH_20261123_222816.txt', WW + 'W2B_WATCH_20261123_225527.txt', WW + 'W2B_WATCH_20261123_230014.txt',
      R + 'STATUS_W2_SEAL_CHECK_PREP.md'],
    task: [
      'TASK (lens: anything that should have stopped the procedure). The stop rules are: any DIFFERENT in the real-run section; any STOP or YIELD file; any unchecked guard event or tick that is not clean; any nonzero H5 count (h5py_file_calls, h5_open_refused, h5_nonzero); any stage rc other than 0 or a chain halt; /home below 10**12 B; a CL417 or CL286 process involved; reading CHAIN_ENDED before it existed. Go through RAW.txt, the real-run section of the check output, the values output, and the three watcher readings that cover the seal, the acceptance and chain_ended, and report every place where any of these could be present, quoting the line. Also confirm the watcher reading W2B_WATCH_20261123_230014.txt shows chain_ended before the fetch time in RAW (NOW line).',
    ].join('\n'),
  },
]

const FINDINGS = {
  type: 'object',
  properties: {
    checked: { type: 'array', items: { type: 'object', properties: { item: { type: 'string' }, result: { type: 'string', enum: ['match', 'mismatch', 'not_verifiable'] }, detail: { type: 'string' } }, required: ['item', 'result', 'detail'] } },
    findings: { type: 'array', items: { type: 'object', properties: { severity: { type: 'string', enum: ['mismatch', 'concern', 'note'] }, claim: { type: 'string' }, evidence: { type: 'string' }, recomputed: { type: 'string' } }, required: ['severity', 'claim', 'evidence'] } },
    not_verifiable: { type: 'array', items: { type: 'string' } },
  },
  required: ['checked', 'findings', 'not_verifiable'],
}
const VERDICT = {
  type: 'object',
  properties: { real: { type: 'boolean' }, reason: { type: 'string' }, evidence: { type: 'string' } },
  required: ['real', 'reason', 'evidence'],
}

const results = await pipeline(
  LENSES,
  lens => agent(HEADER + lens.task + '\n\n' + fileBlock(lens.files), { label: 'recompute:' + lens.key, phase: 'Recompute', schema: FINDINGS }),
  (res, lens) => {
    if (!res) return { lens: lens.key, result: null, verdicts: [] }
    const serious = (res.findings || []).map((f, i) => ({ ...f, id: lens.key + '-' + (i + 1) })).filter(f => f.severity !== 'note')
    return parallel(serious.map(f => () => agent(
      HEADER + 'TASK (skeptic). Another checker reported the finding below about the seed-08 seal and acceptance check. Try to REFUTE it by reading the same files: is the record actually consistent with its sources, or is the finding a misreading of the code or the data? Set real=true only if you confirm the problem from the files yourself; if uncertain, say so in reason and set real=false.\n\nFINDING ' + f.id + ' (' + f.severity + '): ' + f.claim + '\nEVIDENCE GIVEN: ' + f.evidence + '\nRECOMPUTED BY THE CHECKER: ' + (f.recomputed || '(none)') + '\n\n' + fileBlock(lens.files),
      { label: 'verify:' + f.id, phase: 'Verify', schema: VERDICT }).then(v => ({ id: f.id, finding: f, verdict: v }))))
      .then(vs => ({ lens: lens.key, result: res, verdicts: vs }))
  },
)
const all = results.filter(Boolean)
log('lenses returned ' + all.filter(r => r.result).length + ' of ' + LENSES.length + '; findings verified ' + all.reduce((n, r) => n + r.verdicts.length, 0))
return all
