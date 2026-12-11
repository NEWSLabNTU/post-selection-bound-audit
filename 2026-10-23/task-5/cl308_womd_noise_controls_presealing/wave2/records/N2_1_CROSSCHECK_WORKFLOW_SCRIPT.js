export const meta = {
  name: 'cl308-n2-1-crosscheck',
  description: 'Read-only independent recomputation of the N2_1 partition review records and the 20:23 watcher event, with skeptic verification',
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
const wf = t => WW + 'W2B_WATCH_20261123_' + t + '.txt'
const READ = ['193728', '194242', '195221', '200200', '201145', '202129', '202410', '203353', '204335', '205315',
  '210254', '211234', '212213', '213153', '214132', '215117', '220101'].map(wf)
const LOGP = R + 'REVIEW_PARTITION_N2_1_RUN_LOG_20261123_220900.txt'
const LOG93 = R + 'REVIEW_PARTITION_N2_1_RUN_LOG_20261123_122419.txt'
const LOGQ = R + 'REVIEW_PARTITION_N2_0_RUN_LOG_20261123_194246.txt'
const CL600 = T5 + 'cl600_cl308_n1b3_acknowledged\\RULING_CL308_N1B3_ACKNOWLEDGED.md'

const RULE13 = '**检索只在点名的范围内做。** 内容检索（`grep -r`、Grep、`find` 加内容匹配、任何递归读文件的工具）只对派发点名的文件和目录做；派发没有点名而你认为需要的，先停下问。不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做递归检索或遍历。交给子代理或工作流的提示里原样带上这一条。发现自己或代理越了范围：立即停下，列出每一次越界的命令、范围、输出里出现了什么，写进报告，由审查方裁定是否需要登记。'

const HEADER = [
  'You are an independent read-only checker for one partition review of CL308 wave 2: partition pos_20261008_N2_1 (the last of ten), seed 20261008. Other code produced the records; your job is to recompute what you can from the source files and report every mismatch. You change nothing.',
  '',
  'Tool rule: use only the Read tool, and only on the exact paths listed under FILES YOU MAY READ. Do not use Grep, Glob, Bash, PowerShell, Write, Edit, or any other tool, and do not read any other path. If a claim needs a file that is not listed, do not look for it: put it in not_verifiable and name the file. Large files: read them in parts with offset/limit.',
  '',
  'Rule 13 of the check discipline (verbatim; it applies to you; the file list below is the named scope):',
  RULE13,
  '',
  'Do not try to compute SHA-256 digests (you cannot); comparing two digest strings as text is fine. The main thread recomputes all digests itself.',
  'Standing rulings (CL600): the end-of-round "gpu0 [...]" snapshot lines in watcher files are NOT readings, so do not report differences between them and the records; the fixed inference sentence in headroom records beginning "推断：若别的账号的占用维持在最低那一次的水平或更高" is known fixed text already ruled on, so do not report it. Watcher files are named by the time their request STARTED; a round can run up to about 10 minutes and ends early on an event.',
  'Severity: "mismatch" = a value in a record differs from what the sources give; "concern" = a possible problem you could not settle; "note" = an observation only. Every finding cites the file name and quotes the exact line(s). In checked, list every item you compared and its result, so the scope of your check is on record. If everything matches, return an empty findings list. Do not report style or wording preferences.',
  '',
].join('\n')

const fileBlock = files => 'FILES YOU MAY READ:\n' + files.join('\n') + '\n\n'

const LENSES = [
  {
    key: 'status',
    files: [R + 'STATUS_W2_PARTITION_N2_1.md', R + 'PARTITION_STATUS_N2_1_MAKE_OUTPUT.txt',
      R + 'PARTITION_REVIEW_N2_1_CHECK_OUTPUT.txt', R + 'review_pos_20261008_N2_1\\RAW.txt',
      X + 'make_partition_status.py', X + 'make_partition_status_02.py',
      B + 'wave1\\fetched\\final\\status\\stages.log', R + 'STATUS_W2_PARTITION_N2_0.md', CL600].concat(READ),
    task: [
      'TASK (lens: status record). The record under test is STATUS_W2_PARTITION_N2_1.md.',
      '1. Read make_partition_status.py and make_partition_status_02.py (which amends it in memory) to learn exactly how each row is derived: which watcher readings count, how per-process MiB ranges are formed, how the wave-1 pre-estimates and the inferred forecasts are computed.',
      '2. Recompute every row from the sources: start/end and minutes against the check output values line and the RAW stage lines; the wave-1 pre-estimates for N2_1 (seeds 20261006 and 20261007) from stages.log; the admission reading against the check output admission extract and RAW; the co-occupancy row: which of the listed watcher readings count (state the count and which files; say whether W2B_WATCH_20261123_193728.txt counts), and per (user, pid) min-max MiB as the _02 amendment defines; the checks count; the two forecast lines by the script formula (state the inputs; only seal and accept remain after N2_1, so the seal-start line has nothing left to add).',
      '3. Confirm the record says 16 readings and lists every (user, pid) that appears in those readings, no more and no fewer.',
      '4. Note anything in the record that no source supports.',
    ].join('\n'),
  },
  {
    key: 'headroom',
    files: [R + 'STATUS_W2_GPU0_HEADROOM_N2_1.md', R + 'GPU0_HEADROOM_N2_1_OUTPUT.txt',
      X + 'gpu0_headroom_n1_2.py', X + 'gpu0_headroom_02.py', R + 'manifest_w2.sha256', B + 'wave1\\code\\admission.py',
      R + 'PARTITION_REVIEW_N2_1_CHECK_OUTPUT.txt', LOGP, CL600].concat(READ),
    task: [
      'TASK (lens: GPU 0 headroom). The record under test is STATUS_W2_GPU0_HEADROOM_N2_1.md.',
      '1. Read gpu0_headroom_n1_2.py and gpu0_headroom_02.py (which amends it in memory) to learn the reading-selection rule (window FROM/TO, which line gives free memory, which processes count as own, which time is used).',
      '2. The window used is in the run log ("window FROM TO"); check it against the stage start/end in the check output values line.',
      '3. For each of the listed watcher files, decide whether it should be used or skipped under the rule, and why (in particular W2B_WATCH_20261123_193728.txt, which began before the stage started, and W2B_WATCH_20261123_202129.txt, a round that ended early on an event, followed by W2B_WATCH_20261123_202410.txt less than three minutes later).',
      '4. Recompute every table row: time, free MiB, own-process MiB, sum, margin to the threshold. Then the minimum row (the record says 20:53:15, +6736), the count of readings below the threshold, and the used/skipped counts.',
      '5. Check the threshold value against admission.py, and that the admission.py digest string in the record equals the admission.py line in manifest_w2.sha256 (text comparison).',
    ].join('\n'),
  },
  {
    key: 'run-and-scans',
    files: [LOGP, LOG93, X + 'review_partition_02.sh', X + 'run_check2.sh',
      X + 'fetch_partition.py', X + 's89_partition.template.sh', R + 'review_pos_20261008_N2_1\\REQUEST.sh',
      R + 'review_pos_20261008_N2_0\\REQUEST.sh',
      R + 'PARTITION_REVIEW_N2_1_FETCH_OUTPUT.txt', R + 'PARTITION_REVIEW_N2_1_CHECK_OUTPUT.txt',
      R + 'PARTITION_STATUS_N2_1_MAKE_OUTPUT.txt', R + 'GPU0_HEADROOM_N2_1_OUTPUT.txt',
      R + 'REVIEW_PARTITION_02_PRE_RUN.sha256', R + 'PARTITION_REVIEW_PRE_RUN.sha256',
      R + 'HOLD_APPROVED_CL541_PRE_RUN.sha256', R + 'WATCH_W2B_PRE_RUN.sha256', R + 'WATCHER_STATE_N2_1_OUTPUT.txt',
      R + 'COMMAND_SCAN_PARTITION_N2_1_OUTPUT.txt', R + 'COMMAND_SCAN_PARTITION_N2_1_BODIES_OUTPUT.txt',
      R + 'COMMAND_SCAN_PARTITION_N2_0_OUTPUT.txt', R + 'COMMAND_SCAN_PARTITION_N2_0_BODIES_OUTPUT.txt',
      LOGQ],
    task: [
      'TASK (lens: the saved script run, the one sent request body, and the scans).',
      '1. Run log REVIEW_PARTITION_N2_1_RUN_LOG_20261123_220900.txt against review_partition_02.sh: every step present and in order (step 0, previous-partition check, stage-end check, steps 1-4), each rc 0, final line "all steps rc 0". The script digest printed in the log equals the review_partition_02.sh entry in REVIEW_PARTITION_02_PRE_RUN.sha256. For each step output file, the "script ... sha256 before" and the closing "script sha256 after" strings are equal, and equal the script entry in a frozen list where that script is listed; the runner digest equals its listed entry. Also read the earlier attempt REVIEW_PARTITION_N2_1_RUN_LOG_20261123_122419.txt and say what it shows (where it stopped, whether anything was sent).',
      '2. The sent body REQUEST.sh for N2_1: compare it with the N2_0 REQUEST.sh and with what fetch_partition.py and s89_partition.template.sh would produce; list every line that differs and say whether each is a partition-specific substitution. Then check it contains none of: sudo; kill, pkill, renice or any signal; rm, mv, cp, tee, or any redirect or write outside /home/thsxw/cl131/cl308_womd_noise_w1; a here-doc; python; reading other users\' process command lines; anything that reads WOMD evaluation truth, a nuPlan H5, or DEV_TRUTH_ACCESS_LOG.md; opening an HDF5 file; installing anything. Quote any line that comes close.',
      '3. Fetch output: exactly one ssh_log call, rc 0; the "instance sha256" string equals the REQUEST.sh digest line in the N2_1 body scan.',
      '4. Command scan N2_1: its window start against the N2_0 scan window end (the start argument has whole-second precision, so a sub-second overlap is expected; a gap would be a problem); "6:different" is 0; each section-1 flagged line is explained (own set -C file creation or a memory-file append); section 3 Write calls are named. Body scan N2_1: pattern self-test missed none, files and flagged counts.',
      '5. Watcher state: exactly one repeater whose command line has ten rc keys (through pos_20261008_N2_1) plus gpu0_unreadable:4024843; newest age at most 840 s; four OK lines; rc 0.',
    ].join('\n'),
  },
  {
    key: 'check-vs-raw',
    files: [R + 'PARTITION_REVIEW_N2_1_CHECK_OUTPUT.txt', R + 'review_pos_20261008_N2_1\\RAW.txt',
      X + 'check_partition.py', X + 'check_partition_02.py', R + 'PARTITION_REVIEW_N2_0_CHECK_OUTPUT.txt'],
    task: [
      'TASK (lens: the check output against the raw fetched text). The record under test is PARTITION_REVIEW_N2_1_CHECK_OUTPUT.txt.',
      '1. Read check_partition.py and check_partition_02.py (which amends it in memory) to learn how each check reads RAW.txt.',
      '2. From RAW.txt alone, recompute every check that depends only on RAW: the stage start and end lines and rc; the H5GUARD line(s) inside the stage interval and their zero counts; the guard tick count (292) and largest gap (31.0 s) only if you can read them; the admission verdict, free_mib and the co-resident processes (none of training, CL286, CL308); STOP and YIELD files; /home available >= 10**12 B; chain_W2B.out empty; monitor lines present and without reasons; the four metadata digests and sizes printed at the end of the check output appear in RAW. Note that the chain moved on to seal_20261008 right after this stage; say whether anything in RAW reflects the seal and whether any check could be affected by it.',
      '3. Compare the check names and their order with the N2_0 check output: the same 59 checks are expected, with differences only in values. List any check that is missing, added, or reordered.',
      '4. Report any PASS line you cannot reproduce from RAW and the code, and say which input it needs (a file not listed counts as not_verifiable).',
    ].join('\n'),
  },
  {
    key: 'delivery-list',
    files: [R + 'SHA256SUMS_CL308_W2_PARTITION_N2_0.txt', R + 'SHA256SUMS_CL308_W2_PARTITION_N1b_1.txt', LOGP, LOG93,
      X + 'review_partition_02.sh', CL600],
    task: [
      'TASK (lens: completeness of the planned delivery list). The N2_0 and N1b_1 delivery lists are SHA256SUMS_CL308_W2_PARTITION_N2_0.txt and SHA256SUMS_CL308_W2_PARTITION_N1b_1.txt. The planned N2_1 list (paths relative to wave2; "planned" = file not made yet) is:',
      'records/STATUS_W2_PARTITION_N2_1.md',
      'records/STATUS_W2_GPU0_HEADROOM_N2_1.md',
      'records/STATUS_W2_PARTITION_N2_1_ADDENDUM.md (planned)',
      'records/PARTITION_REVIEW_N2_1_FETCH_OUTPUT.txt',
      'records/PARTITION_REVIEW_N2_1_CHECK_OUTPUT.txt',
      'records/review_pos_20261008_N2_1/REQUEST.sh',
      'records/review_pos_20261008_N2_1/RAW.txt',
      'records/PARTITION_STATUS_N2_1_MAKE_OUTPUT.txt',
      'records/GPU0_HEADROOM_N2_1_OUTPUT.txt',
      'records/REVIEW_PARTITION_N2_1_RUN_LOG_20261123_220900.txt',
      'records/WATCHER_STATE_N2_1_OUTPUT.txt',
      'records/WATCHER_STATE_EVENT_20261123_2023_OUTPUT.txt',
      'records/COMMAND_SCAN_PARTITION_N2_1_OUTPUT.txt',
      'records/COMMAND_SCAN_PARTITION_N2_1_BODIES_OUTPUT.txt',
      'records/N2_1_CROSSCHECK_WORKFLOW_RESULT.json (planned)',
      'records/N2_1_CROSSCHECK_WORKFLOW_JOURNAL.jsonl (planned)',
      'records/N2_1_CROSSCHECK_WORKFLOW_SCRIPT.js (planned)',
      'records/AGENT_SCAN_N2_1_CROSSCHECK_OUTPUT.txt (planned)',
      'records/ADDENDUM_N2_1_MAKE_OUTPUT.txt (planned)',
      'resume01/make_addendum_n2_1.py (planned)',
      'Standing rules: watcher raw outputs (records/watch_w2b/*) are never in a delivery list; RAW.txt and the check output are delivered only if the run log shows the guard line PASS exactly once and DIFFERENT zero; files delivered once with the same content need not be repeated. The addendum generator recomputes, against all delivered lists, whether every frozen-list file and entry and every script named in this run\'s outputs was delivered before, and adds any that was not (CL600 section 3 lets the addendum list only newly added items).',
      '1. Using the N2_0 list as the pattern and the run log for what this run made or used, list anything the N2_1 list is missing (a file this run made or used that a reviewer needs to recompute the claims and that no listed earlier list carries), and anything that must not be in it. The earlier attempt log REVIEW_PARTITION_N2_1_RUN_LOG_20261123_122419.txt: say whether the N1b_1 list carries it.',
      '2. Confirm from the run log whether the guard condition for delivering RAW.txt and the check output holds; quote the line.',
    ].join('\n'),
  },
  {
    key: 'event',
    files: [wf('202129'), wf('202410'), wf('203353'), wf('204335'), X + 's84_w2b_watch.template.sh', X + 'watch_w2b.py',
      R + 'WATCHER_STATE_EVENT_20261123_2023_OUTPUT.txt', R + 'STATUS_W2_CL566_REVIEW_SCRIPT.md',
      R + 'PARTITION_REVIEW_N2_1_CHECK_OUTPUT.txt'],
    task: [
      'TASK (lens: the 20:23 watcher event during N2_1). The watcher round in W2B_WATCH_20261123_202129.txt ended with "EVENT gpu0_unreadable:4024843". The main thread took no action on the server and re-armed the watcher with that key marked seen, as it did for the 12:02 event recorded in STATUS_W2_CL566_REVIEW_SCRIPT.md section 4.',
      '1. From s84_w2b_watch.template.sh, state exactly what raises gpu0_unreadable (quote the lines) and what the categories cl417, cl308, other and unreadable mean.',
      '2. From W2B_WATCH_20261123_202129.txt: every appearance of 4024843 (first sample and last), its user, MiB and category; whether any process of user thsxw or any cl417 or cl308 category was involved; the guard check line in that round; the round\'s "now" time.',
      '3. The re-armed watcher: from WATCHER_STATE_EVENT_20261123_2023_OUTPUT.txt, the repeater start time and its keys (nine rc keys plus gpu0_unreadable:4024843); from W2B_WATCH_20261123_202410.txt, the first sample time. Compute the interval between the event round\'s "now" line and that first sample, which no watcher round covered.',
      '4. Whether 4024843 appears in W2B_WATCH_20261123_202410.txt, 203353 and 204335 (count each).',
      '5. Whether 241\'s own guard covers the uncovered interval: the check output\'s guard lines for N2_1 (interval 19:42:30 to 22:08:38, ticks, largest gap, no unchecked tick).',
      '6. Compare the handling with the 12:02 precedent in STATUS_W2_CL566_REVIEW_SCRIPT.md section 4 and say whether anything differs.',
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
      HEADER + 'TASK (skeptic). Another checker reported the finding below about the records of partition pos_20261008_N2_1. Try to REFUTE it by reading the same files: is the record actually consistent with its sources, or is the finding a misreading of the code or the data? Set real=true only if you confirm the problem from the files yourself; if uncertain, say so in reason and set real=false.\n\nFINDING ' + f.id + ' (' + f.severity + '): ' + f.claim + '\nEVIDENCE GIVEN: ' + f.evidence + '\nRECOMPUTED BY THE CHECKER: ' + (f.recomputed || '(none)') + '\n\n' + fileBlock(lens.files),
      { label: 'verify:' + f.id, phase: 'Verify', schema: VERDICT }).then(v => ({ id: f.id, finding: f, verdict: v }))))
      .then(vs => ({ lens: lens.key, result: res, verdicts: vs }))
  },
)
const all = results.filter(Boolean)
log('lenses returned ' + all.filter(r => r.result).length + ' of ' + LENSES.length + '; findings verified ' + all.reduce((n, r) => n + r.verdicts.length, 0))
return all
