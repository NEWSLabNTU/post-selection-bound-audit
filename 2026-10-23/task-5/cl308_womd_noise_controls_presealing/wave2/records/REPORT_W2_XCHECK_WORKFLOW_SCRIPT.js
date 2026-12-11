export const meta = {
  name: 'cl308-w2-report-crosscheck',
  description: 'Read-only adversarial check of the CL308 wave-2 final report draft against its sources, with skeptic verification',
  phases: [
    { title: 'Recompute', detail: 'eight read-only lenses, one per report part' },
    { title: 'Verify', detail: 'one skeptic per mismatch or concern' },
  ],
}

const T5 = 'D:\\Codex\\2026-10-23\\task-5\\'
const B = T5 + 'cl308_womd_noise_controls_presealing\\'
const W = B + 'wave2\\'
const R = W + 'records\\'
const X = W + 'resume01\\'
const P = B + 'wave2_plan\\'
const DRAFT = R + 'REPORT_CL308_WAVE2_DRAFT.md'
const r = names => names.map(n => R + n)
const PARTS = ['N1_0', 'N1_1', 'N1_2', 'N1_3', 'N1b_0', 'N1b_1', 'N1b_2', 'N1b_3', 'N2_0', 'N2_1']
const RUL = {
  CL477: T5 + 'cl477_cl308_wave2\\PROMPT_CL477_cl308_wave2_run.md', R477: T5 + 'cl477_cl308_wave2\\RULINGS_2026-11-22_0100_cl308_wave2.md',
  G01: T5 + 'cl493_cl308_supp01_gate\\GATE_CL308_W2_SUPPLEMENT_01.md', P02: T5 + 'cl493_cl308_supp01_gate\\PROMPT_CL308_W2_SUPPLEMENT_02.md',
  CL539: T5 + 'cl539_rulings_0054\\RULING_CL308_W2_SIX_QUESTIONS.md', CL541: T5 + 'cl541_cl308_hold_script\\RULING_CL308_W2_HOLD_SCRIPT_APPROVED.md',
  CL552: T5 + 'cl552_cl308_outage_0209\\RULING_CL308_OUTAGE_0209_ACKNOWLEDGED.md', CL557: T5 + 'cl557_cl308_seal_check_prep\\RULING_CL308_SEAL_CHECK_PREP_ACKNOWLEDGED.md',
  CL566: T5 + 'cl566_cl308_n1b0_acknowledged\\RULING_CL308_N1B0_ACKNOWLEDGED.md', CL571: T5 + 'cl571_cl308_n1b1_and_draft_edits\\RULING_CL308_N1B1_AND_DRAFT_EDITS.md',
  CL600: T5 + 'cl600_cl308_n1b3_acknowledged\\RULING_CL308_N1B3_ACKNOWLEDGED.md',
}

const RULE13 = '**检索只在点名的范围内做。** 内容检索（`grep -r`、Grep、`find` 加内容匹配、任何递归读文件的工具）只对派发点名的文件和目录做；派发没有点名而你认为需要的，先停下问。不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做递归检索或遍历。交给子代理或工作流的提示里原样带上这一条。发现自己或代理越了范围：立即停下，列出每一次越界的命令、范围、输出里出现了什么，写进报告，由审查方裁定是否需要登记。'

const HEADER = [
  'You are an adversarial, read-only checker of a draft final report: REPORT_CL308_WAVE2_DRAFT.md (CL308 wave 2, seed 20261008, written in Chinese by a script from saved files). Your job is to find every statement in your assigned part of the draft that its sources do not support: wrong numbers, times, durations, digests copied wrongly, mislabelled files, claims stronger than the evidence, missing items the sources require. You change nothing.',
  '',
  'Tool rule: use only the Read tool, and only on the exact paths listed under FILES YOU MAY READ. Do not use Grep, Glob, Bash, PowerShell, Write, Edit, or any other tool, and do not read any other path. If a claim needs a file that is not listed, put it in not_verifiable and name the file. Large files: read them in parts with offset/limit.',
  '',
  'Rule 13 of the check discipline (verbatim; it applies to you; the file list below is the named scope):',
  RULE13,
  '',
  'Do not compute SHA-256 digests (you cannot); compare digest strings as text only. You may do arithmetic on times and numbers.',
  'Severity: "mismatch" = the draft says something its sources contradict; "concern" = a statement you could not confirm, or wording that overstates or could mislead; "note" = an observation only. Every finding quotes the draft line and the source line(s) with file and line number. In checked, list every statement you compared and its result. If everything matches, return an empty findings list. Do not report style or wording preferences that do not change meaning.',
  '',
].join('\n')

const fileBlock = files => 'FILES YOU MAY READ:\n' + files.join('\n') + '\n\n'

const LENSES = [
  { key: 'times', files: [DRAFT].concat(r(['review_w2a_close\\RAW.txt', 'review_w2a_close\\DECISION.json', 'review_k_w2\\S80_RAW.txt', 'review_pseudo_w2\\RAW.txt',
      'review_r_20261008\\RAW.txt', 'review_seal_20261008_20261123_230034\\RAW.txt', 'LAUNCHER_ARM_OUTPUT.txt', 'STATUS_W2_STEP1_ARCHIVE.md', 'STATUS_W2_STEP2_DEPLOY.md']))
      .concat(PARTS.map(p => R + 'review_pos_20261008_' + p + '\\RAW.txt')),
    task: 'TASK: sections 1 and 2 of the draft (conclusion bullets about the chains, and the stage-time table with its two closing bullets). For every row recompute start, end, duration (the draft shows minutes with one decimal, and "h min" for an hour or more) and rc from the source lines; check the sums in the closing bullet (ten partitions total, seal plus acceptance, W2A start to CHAIN_ENDED); check the count "18 个阶段" and the roster_w2 row; check the archive/deploy ssh_log numbers.' },
  { key: 'archive-deploy', files: [DRAFT].concat(r(['ARCHIVE_WAVE1.json', 'manifest_w2.sha256', 'STATUS_W2_STEP1_ARCHIVE.md', 'STATUS_W2_STEP2_DEPLOY.md', 'STATUS_W2_STEP5_PUSH58.md',
      'DEVIATION_WAVE2.md', 'ERRATA_CL308_RECORDS_2026-11-22.md', 'ERRATA_CL308_ADDENDUM_01.md'])).concat([P + 'SHA256SUMS_CL475.txt', RUL.CL477]),
    task: 'TASK: section 3 of the draft. Compare every row of the 23-file archive table (file, digest, bytes, equal, source) with ARCHIVE_WAVE1.json; the moved five, code_wave1 three and the 18 remaining names; the deployment manifest table with manifest_w2.sha256; the deviation record headings; the plan-digest errata statement; the diff-digest statement against STATUS_W2_STEP2_DEPLOY.md and SHA256SUMS_CL475.txt; the ssh_log numbers. Also check that section 3 covers what CL477 step 1-3 asked the archive, deployment and deviation record to contain.' },
  { key: 'gates', files: [DRAFT, T5 + 'cl131_post_seed2_tools\\phase_b\\ssh_log\\1415_10.4.42.241\\stdout.txt'].concat(r(['K_REVIEW_CHECK_OUTPUT.txt', 'PSEUDO_REVIEW_CHECK_OUTPUT.txt',
      'R_REVIEW_CHECK_OUTPUT.txt', 'W2A_CLOSE_REVIEW_CHECK_OUTPUT.txt', 'BINDING_NOW_CHECK_OUTPUT.txt', 'review_pseudo_w2\\GATE_PSEUDOTRUTH.json', 'review_w2a_close\\CODE_PIN.json',
      'review_seal_20261008_20261123_230034\\RAW.txt', 'STATUS_W2_SEAL_20261008.md'])).concat([X + 'check_binding_now.py']),
    task: 'TASK: section 4 of the draft (ROSTER, K, pseudo-truth, R, V, pin). Check the quoted ROSTER reading against the 1415 stdout (verbatim, complete, and is it truly the output that check_binding_now.py reads?); the claim that the ROSTER receipt is unchanged at seal time; each check row (summary line, values lines, not-compared line) against its check output; the receipt digests against the seal RAW REC lines; the pseudo-truth status field and the claim "与第一波同一字段相同" against PSEUDO_REVIEW_CHECK_OUTPUT.txt; the pin gate_receipts list. Say whether section 4 gives, for 20261008, the ROSTER, K, pseudo-truth, R and V results CL477 asked for.' },
  { key: 'partitions-seal', files: [DRAFT].concat(PARTS.map(p => R + 'PARTITION_REVIEW_' + p + '_CHECK_OUTPUT.txt'))
      .concat(['N1_2', 'N1_3', 'N1b_0', 'N1b_1', 'N1b_2', 'N1b_3', 'N2_0', 'N2_1'].map(p => R + 'STATUS_W2_GPU0_HEADROOM_' + p + '.md'))
      .concat(r(['STATUS_W2_SEAL_20261008.md', 'SEAL_20261008_CHECK_03_OUTPUT.txt', 'SEAL_20261008_VALUES_OUTPUT.txt', 'SEAL_20261008_VALUES_COMPARE_OUTPUT.txt',
        'review_seal_20261008_20261123_230034\\RAW.txt'])),
    task: 'TASK: section 5 of the draft. For each of the ten partition rows check start/end, minutes, the check summary, guard ticks, admission free MiB and the lowest headroom (time, free, margin) against the check output and headroom record; then the seal and acceptance bullets and code block against the seal outputs (summary, self-test, compare, values line, seal and acceptance results, the counts of first-run and this-wave TAG branches). Also check the bullet about how partitions were reviewed (review_partition_02.sh from N1b_1 on) for overstatement.' },
  { key: 'reader-config', files: [DRAFT, P + 'WAVE2_RUN_PLAN.md', P + 'proposed\\cl308_common.py'].concat(r(['ARCHIVE_WAVE1.json', 'manifest_w2.sha256',
      'review_seal_20261008_20261123_230034\\RAW.txt', 'review_binding_now\\RAW.txt', 'review_binding_now\\REQUEST.sh', 'STATUS_W2_STEP2_DEPLOY.md', 'DEVIATION_WAVE2.md'])).concat([RUL.R477, RUL.CL477]),
    task: 'TASK: section 6 of the draft (reader configuration for both waves, plan section 3.5, option two). For every table row check the path (composed from T in cl308_common.py and the plan) and the digest against its source; check that the rows cover everything plan section 3.5 names for both waves, the 20261008 noise_gates entry and the ledger; check the option-two choice for ROSTER against the CL477 rulings; check the three bullets after the table. Flag any entry whose path is an inference not stated in a source.' },
  { key: 'events-tools-corrections', files: [DRAFT].concat(r(['STATUS_W2_OUTAGE_20261123_0209.md', 'STATUS_W2_CONNECTION_20261123_0947_r2.md', 'STATUS_W2_CL566_REVIEW_SCRIPT.md',
      'STATUS_W2_PARTITION_N2_1_ADDENDUM.md', 'STATUS_W2_PARTITION_N1b_1_ADDENDUM.md', 'STATUS_W2_PARTITION_N1b_2_ADDENDUM.md', 'STATUS_W2_RULING541.md', 'STATUS_W2_NOTE02_ADOPTION_AND_AUDIT.md',
      'STATUS_W2_NOTE02_ADOPTION_AND_AUDIT_ADDENDUM_01.md', 'SUBMISSION_W2_HOLD_SCRIPT.md', 'STATUS_W2_SEAL_CHECK_PREP.md', 'STATUS_W2_CL557_RECEIVED.md', 'STATUS_W2_SEAL_20261008.md',
      'SEAL_REHEARSAL_20261007_VALUES_OUTPUT.txt', 'ADDENDUM_N1b_3_MAKE_OUTPUT.txt', 'PARTITION_REHEARSAL_20261006_N1_0_CHECK_OUTPUT.txt', 'PARTITION_REHEARSAL_20261006_N1_0_CHECK_RERUN_OUTPUT.txt',
      'ssh_calls.jsonl'])).concat([X + 'check_partition_02.py', X + 'make_addendum_n1b_3_02.py', RUL.CL541, RUL.CL600, RUL.CL566, RUL.CL571]),
    task: 'TASK: sections 8, 9 and 10 of the draft. Check each event and outage statement, the hold-script statements (including the count of calls whose script name contains s87, against ssh_calls.jsonl), the ruling table rows (descriptions against each ruling file you can read), every note-02-B case quoted in section 9 against its source and whether the list matches what CL541 asked to list separately, and every correction in section 10 (including the count and grouping of DETAIL lines in the 07 rehearsal values output).' },
  { key: 'not-checked-notes-ssh', files: [DRAFT].concat(r(['BINDING_NOW_CHECK_OUTPUT.txt', 'PARTITION_REVIEW_N2_1_CHECK_OUTPUT.txt', 'SEAL_20261008_CHECK_03_OUTPUT.txt', 'STATUS_W2_SUPPLEMENT_01.md',
      'STATUS_W2_SEAL_20261008.md', 'STATUS_W2_RULING541.md', 'REPORT_NOTE_PLAN_LINE7.md', 'REPORT_NOTE_SEALED_SSH_LOG.md', 'ssh_calls.jsonl', 'ssh_calls_wave1_as_sealed.jsonl',
      'COMMAND_SCAN_REPORT_W2_OUTPUT.txt', 'COMMAND_SCAN_REPORT_W2_BODIES_OUTPUT.txt', 'AGENT_SCAN_REPORT_MAP_OUTPUT.txt']))
      .concat([B + 'wave1\\records\\ssh_calls.jsonl', RUL.CL539, RUL.CL541, RUL.G01, RUL.P02]),
    task: 'TASK: sections 11, 12, 13 and 14 of the draft. Check each not-checked item against the source lines it quotes and against CL539 line about the three things the binding check did not compare and CL541 lines about the list of unchecked items and the two release.py copies; check that the two notes are included verbatim (body after the 写于 line) and that the supplement 01 gate item 8 and its "写一行说明" line are quoted correctly; recompute the ssh_log numbers (counts, first and last numbers, calls with rc not 0) from the two logs and the sealed copy; check section 14 against the scan outputs.' },
  { key: 'obligations', files: [DRAFT, RUL.CL477, RUL.R477, RUL.G01, RUL.P02, RUL.CL539, RUL.CL541, RUL.CL552, RUL.CL557, RUL.CL566, RUL.CL571, RUL.CL600, B + 'REPORT_CL308_WAVE1_RESUME4.md'],
    task: 'TASK (completeness critic). List every obligation these dispatches and rulings place on the final wave-2 report (CL477 delivery list; supplement 01 gate "写一行说明"; supplement 02 line on the plan line 7 digest; CL539 item 6 and the three things not compared; CL541 dev33 both copies, the unchecked list, the two tool cases listed separately; CL557 section 2; anything in CL552, CL566, CL571, CL600) and say for each whether the draft meets it, partly meets it, or misses it, quoting the draft line. Also say whether anything the wave-1 final report (REPORT_CL308_WAVE1_RESUME4.md) had as a section (for example disclosed deviations, time ledger, ssh_log numbers, next step) is missing from the draft where it would apply to wave 2.' },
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
  lens => agent(HEADER + lens.task + '\n\n' + fileBlock(lens.files), { label: 'check:' + lens.key, phase: 'Recompute', schema: FINDINGS }),
  (res, lens) => {
    if (!res) return { lens: lens.key, result: null, verdicts: [] }
    const serious = (res.findings || []).map((f, i) => ({ ...f, id: lens.key + '-' + (i + 1) })).filter(f => f.severity !== 'note')
    return parallel(serious.map(f => () => agent(
      HEADER + 'TASK (skeptic). Another checker reported the finding below about the draft report. Try to REFUTE it by reading the same files: is the draft actually supported by its sources, or is the finding a misreading? Set real=true only if you confirm the problem from the files yourself; if uncertain, say so in reason and set real=false.\n\nFINDING ' + f.id + ' (' + f.severity + '): ' + f.claim + '\nEVIDENCE GIVEN: ' + f.evidence + '\nRECOMPUTED BY THE CHECKER: ' + (f.recomputed || '(none)') + '\n\n' + fileBlock(lens.files),
      { label: 'verify:' + f.id, phase: 'Verify', schema: VERDICT }).then(v => ({ id: f.id, finding: f, verdict: v }))))
      .then(vs => ({ lens: lens.key, result: res, verdicts: vs }))
  },
)
const all = results.filter(Boolean)
log('lenses returned ' + all.filter(x => x.result).length + ' of ' + LENSES.length + '; findings verified ' + all.reduce((n, x) => n + x.verdicts.length, 0))
return all
