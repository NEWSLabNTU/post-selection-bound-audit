export const meta = {
  name: 'cl308-w2-report-facts',
  description: 'Read-only map of every source line the CL308 wave-2 final report needs, section by section, plus a list of all report obligations',
  phases: [
    { title: 'Map', detail: 'seven read-only agents over named files' },
  ],
}

const T5 = 'D:\\Codex\\2026-10-23\\task-5\\'
const B = T5 + 'cl308_womd_noise_controls_presealing\\'
const W = B + 'wave2\\'
const R = W + 'records\\'
const P = B + 'wave2_plan\\'
const r = names => names.map(n => R + n)
const PARTS = ['N1_0', 'N1_1', 'N1_2', 'N1_3', 'N1b_0', 'N1b_1', 'N1b_2', 'N1b_3', 'N2_0', 'N2_1']

const RULE13 = '**检索只在点名的范围内做。** 内容检索（`grep -r`、Grep、`find` 加内容匹配、任何递归读文件的工具）只对派发点名的文件和目录做；派发没有点名而你认为需要的，先停下问。不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做递归检索或遍历。交给子代理或工作流的提示里原样带上这一条。发现自己或代理越了范围：立即停下，列出每一次越界的命令、范围、输出里出现了什么，写进报告，由审查方裁定是否需要登记。'

const HEADER = [
  'You map source lines for the final report of CL308 wave 2 (seed 20261008, WOMD noise controls). The run is over: W2A (archive, deploy, roster_w2, k_w2, pseudo_w2, r_20261008, v_20261008, pin_w2, pincheck_w2), then W2B (ten positive partitions pos_20261008_<N1|N1b|N2>_<i>, seal_20261008, accept_20261008), all rc 0. The report will be written by a script that extracts every value from saved files, so what you return must say exactly WHERE each value is: the file path, the 1-based line number, and the exact line quoted. You change nothing and you do not write the report.',
  '',
  'Tool rule: use only the Read tool, and only on the exact paths listed under FILES YOU MAY READ. Do not use Grep, Glob, Bash, PowerShell, Write, Edit, or any other tool, and do not read any other path. If something needs a file that is not listed, put it in gaps and name the file. Large files: read them in parts with offset/limit.',
  '',
  'Rule 13 of the check discipline (verbatim; it applies to you; the file list below is the named scope):',
  RULE13,
  '',
  'Do not compute digests; copy digest strings exactly as written. Do not summarise a value you have not seen in a file. If two files disagree about the same fact, report it under inconsistencies with both quotes.',
  '',
].join('\n')

const fileBlock = files => 'FILES YOU MAY READ:\n' + files.join('\n') + '\n\n'

const LENSES = [
  {
    key: 'timeline',
    files: r(['review_w2a_close\\RAW.txt', 'review_stage_entry\\RAW.txt', 'review_k_w2\\S80_RAW.txt', 'review_pseudo_w2\\RAW.txt',
      'review_r_20261008\\RAW.txt', 'review_seal_20261008_20261123_230034\\RAW.txt', 'W2A_CLOSE_REVIEW_CHECK_OUTPUT.txt',
      'K_REVIEW_CHECK_OUTPUT.txt', 'PSEUDO_REVIEW_CHECK_OUTPUT.txt', 'R_REVIEW_CHECK_OUTPUT.txt', 'W2_STATE_20261122_161409.txt',
      'W2_STATE_20261122_164224.txt', 'STATUS_W2_STEP5_PUSH58.md', 'LAUNCHER_ARM_OUTPUT.txt', 'review_w2a_close\\DECISION.json',
      'review_w2a_close\\plan_W2B.txt']).concat(PARTS.map(p => R + 'STATUS_W2_PARTITION_' + p + '.md')).concat([B + 'wave1\\records\\ACTIVE_TIME_LEDGER.md']),
    task: 'TASK (section: stage times). Find, for every wave-2 stage (archive/deploy steps if timed, roster_w2, k_w2, pseudo_w2, r_20261008, v_20261008, pin_w2, pincheck_w2, the wait for PUSH58_DONE, the launcher decision, the ten pos_20261008_* partitions, seal_20261008, accept_20261008, chain end), the start and end time lines (with rc) and the file that holds them most completely. Prefer stages.log-style lines ("<time> <stage> start|end rc=N"). Return one fact per stage with start and end quoted. Also say which single file holds the most complete stage list, and how wave 1 presented times (ACTIVE_TIME_LEDGER.md headings only).',
  },
  {
    key: 'archive-deploy',
    files: r(['STATUS_W2_STEP1_ARCHIVE.md', 'STATUS_W2_STEP2_DEPLOY.md', 'STATUS_W2_STEP5_PUSH58.md', 'ARCHIVE_WAVE1.json', 'manifest_w2.sha256',
      'DEVIATION_WAVE2.md', 'EXPECTED_GATES_WAVE1_AT_0045.sha256', 'ERRATA_CL308_RECORDS_2026-11-22.md', 'ERRATA_CL308_ADDENDUM_01.md',
      'STATUS_W2_SUPPLEMENT_01.md', 'STATUS_W2_SUPPLEMENT_04.md', 'REPORT_NOTE_PLAN_LINE7.md', 'REPORT_NOTE_SEALED_SSH_LOG.md',
      'SHA256SUMS_CL308_W2_SUPPLEMENT_01.txt', 'SHA256SUMS_CL308_W2_SUPPLEMENT_03.txt', 'SHA256SUMS_CL308_W2_SUPPLEMENT_04.txt'])
      .concat([P + 'WAVE2_RUN_PLAN.md', P + 'SHA256SUMS_CL475.txt', T5 + 'cl493_cl308_supp01_gate\\GATE_CL308_W2_SUPPLEMENT_01.md',
        T5 + 'cl493_cl308_supp01_gate\\PROMPT_CL308_W2_SUPPLEMENT_02.md', T5 + 'cl492_cl308_errata\\PROMPT_CL308_W2_SUPPLEMENT_01.md',
        T5 + 'cl492_cl308_errata\\GATE_CL308_ERRATA_1540.md']),
    task: 'TASK (section: archive and deployment lists, deviation record, errata and supplement notes). Map: (1) the archive of wave 1 (what was copied/moved where on 241, per-file digest check result, the record ARCHIVE_WAVE1.json and its structure); (2) the deployment of the three wave-2 files and stage.sh (paths, digests, the deployment manifest manifest_w2.sha256 and its entries); (3) DEVIATION_WAVE2.md: its location on 241 if stated, its contents headings, and the digests it names; (4) the errata about a wrong deviation digest (what was wrong, what is right, which records); (5) the prepared report notes REPORT_NOTE_PLAN_LINE7.md and REPORT_NOTE_SEALED_SSH_LOG.md (quote them whole); (6) item 8 of GATE_CL308_W2_SUPPLEMENT_01.md and the line that says the report must carry one line based on it; (7) anything in the supplements that says what the final report must say (for example the CL417 gap that stays unchecked).',
  },
  {
    key: 'gates-w2a',
    files: r(['K_REVIEW_CHECK_OUTPUT.txt', 'PSEUDO_REVIEW_CHECK_OUTPUT.txt', 'R_REVIEW_CHECK_OUTPUT.txt', 'W2A_CLOSE_REVIEW_CHECK_OUTPUT.txt',
      'BINDING_NOW_CHECK_OUTPUT.txt', 'review_k_w2\\GATE_K.json', 'review_pseudo_w2\\GATE_PSEUDOTRUTH.json', 'review_r_20261008\\GATE_R_20261008.json',
      'review_w2a_close\\GATE_V_20261008.json', 'review_w2a_close\\CODE_PIN.json', 'review_w2a_close\\DECISION.json', 'W2_STATE_20261122_161409.txt',
      'W2_STATE_20261122_164224.txt', 'PROGRESS_20261122_194028_STATE_OUTPUT.txt', 'PROGRESS_20261122_194103_EXTRA_OUTPUT.txt',
      'RESUME_20261122_174129_STATE_OUTPUT.txt', 'STATUS_W2_SEAL_20261008.md']),
    task: 'TASK (section: 20261008 results for ROSTER, K, pseudo-truth, R, V, and the code pin). For each gate: whether it passed, its receipt file name and digest on 241, the key result fields (counts, seeds, thresholds, pass flags, any per-seed or per-partition results, notably ROSTER for 20261008 and V for 20261008), and the check output that reviewed it (checks N, different 0 lines). Quote every line you rely on. Note where ROSTER\'s result for 20261008 is recorded (CL477 said any ROSTER failure on 08 must stop); if no record in your list shows ROSTER\'s per-seed result, say so in gaps.',
  },
  {
    key: 'reader-config',
    files: [P + 'WAVE2_RUN_PLAN.md', P + 'REMOTE_CONFIG_BIND_20261008_ssh.txt', P + 'REMOTE_PIN_FIELDS_ssh1291.txt', B + 'wave2_plan\\proposed\\cl308_common.py']
      .concat(r(['manifest_w2.sha256', 'ARCHIVE_WAVE1.json', 'DEVIATION_WAVE2.md', 'STATUS_W2_STEP1_ARCHIVE.md', 'STATUS_W2_STEP2_DEPLOY.md',
        'review_binding_now\\RAW.txt', 'BINDING_NOW_CHECK_OUTPUT.txt', 'review_seal_20261008_20261123_230034\\RAW.txt', 'STATUS_W2_SEAL_20261008.md',
        'STATUS_W2_RULING541.md', 'RULING541_DEV33_CHECK_OUTPUT.txt', 'RULING539_CHECK_OUTPUT.txt']))
      .concat([T5 + 'cl539_rulings_0054\\RULING_CL308_W2_SIX_QUESTIONS.md', T5 + 'cl541_cl308_hold_script\\RULING_CL308_W2_HOLD_SCRIPT_APPROVED.md',
        T5 + 'cl477_cl308_wave2\\RULINGS_2026-11-22_0100_cl308_wave2.md']),
    task: 'TASK (section: the reader configuration for both waves, per plan section 3.5, option two (ROSTER bound to wave 2)). For every configuration entry section 3.5 names (wave 1: gates_dir, code_pin, identity_map, guard_change, the three seed files common_py/config_json/sandbox_sh, data_dir; wave 2: gates_dir, data_dir, code_pin, identity_map, the three seed files, deviation; the noise_gates entry of 20261008: ROSTER (option two: wave 2), P, T, U (wave 1), K, pseudo-truth, R, V, seal, pin (wave 2), guard_change (wave 1); ledgers[20261008] header/index/identities digests and directory), give the full path on 241 and the full digest, each with the file and line it comes from. Digests must be full 64-hex strings copied from a file; if only an abbreviation exists, say so in gaps. Also map: which CL436 release.py candidate directory and digest was read (CL539 item 6) and the dev33 comparison (CL541), with quotes.',
  },
  {
    key: 'events-rulings',
    files: r(['STATUS_W2_OUTAGE_20261123_0209.md', 'STATUS_W2_CONNECTION_20261123_0947_r2.md', 'STATUS_W2_NOTE02_ADOPTION_AND_AUDIT.md',
      'STATUS_W2_NOTE02_ADOPTION_AND_AUDIT_ADDENDUM_01.md', 'STATUS_W2_RULING541.md', 'SUBMISSION_W2_HOLD_SCRIPT.md', 'STATUS_W2_CL557_RECEIVED.md',
      'STATUS_W2_CL566_REVIEW_SCRIPT.md', 'STATUS_W2_PARTITION_N1b_1_ADDENDUM.md', 'STATUS_W2_PARTITION_N1b_2_ADDENDUM.md',
      'STATUS_W2_PARTITION_N1b_3_ADDENDUM.md', 'STATUS_W2_PARTITION_N2_0_ADDENDUM.md', 'STATUS_W2_PARTITION_N2_1_ADDENDUM.md',
      'STATUS_W2_SEAL_20261008.md', 'STATUS_W2_SEAL_CHECK_PREP.md', 'STATUS_W2_SUPPLEMENT_04.md'])
      .concat([T5 + 'cl539_rulings_0054\\RULING_CL308_W2_SIX_QUESTIONS.md', T5 + 'cl541_cl308_hold_script\\RULING_CL308_W2_HOLD_SCRIPT_APPROVED.md',
        T5 + 'cl552_cl308_outage_0209\\RULING_CL308_OUTAGE_0209_ACKNOWLEDGED.md', T5 + 'cl557_cl308_seal_check_prep\\RULING_CL308_SEAL_CHECK_PREP_ACKNOWLEDGED.md',
        T5 + 'cl566_cl308_n1b0_acknowledged\\RULING_CL308_N1B0_ACKNOWLEDGED.md', T5 + 'cl571_cl308_n1b1_and_draft_edits\\RULING_CL308_N1B1_AND_DRAFT_EDITS.md',
        T5 + 'cl600_cl308_n1b3_acknowledged\\RULING_CL308_N1B3_ACKNOWLEDGED.md']),
    task: 'TASK (section: incidents, rulings and corrections). Map: (1) every connection outage or failure (times, ssh_log numbers, what was done, the record); (2) every case handled under note 02 B (own-tool failures self-resolved), as each record lists them, and the two CL541 asks to list separately (generator encoding; check script reading the wrong field); (3) the N1b_0 fetch-runner slip and the CL566 saved-script response; (4) the watcher events (12:02 and 20:23 gpu0_unreadable) and their handling; (5) each ruling CL539, CL541, CL552, CL557, CL566, CL571, CL600: its digest-bearing reference in a record if any, and what it decided that the report must reflect; (6) every correction owed to a delivered record that the later records state (the headroom fixed sentence, the CL557_RECEIVED DETAIL sentence, the 5 newly listed pinned files, scan_commands_since.py and GATE_R added to lists, the N2_1 addendum wording), with quotes.',
  },
  {
    key: 'partitions',
    files: PARTS.map(p => R + 'STATUS_W2_PARTITION_' + p + '.md').concat(r(['STATUS_W2_PARTITION_N1_1_r2.md']))
      .concat(['N1_2', 'N1_3', 'N1b_0', 'N1b_1', 'N1b_2', 'N1b_3', 'N2_0', 'N2_1'].map(p => R + 'STATUS_W2_GPU0_HEADROOM_' + p + '.md'))
      .concat(PARTS.map(p => R + 'SHA256SUMS_CL308_W2_PARTITION_' + p + '.txt')).concat(r(['SHA256SUMS_CL308_W2_SEAL_20261008.txt', 'STATUS_W2_SEAL_20261008.md'])),
    task: 'TASK (section: the ten partitions and the seal). For each partition: start, end, minutes, wave-1 pre-estimates, admission free MiB, checks and different, the check output digest, the lowest headroom reading and margin (if a headroom record exists), and the delivery list name; quote the lines. Note that N1_1 has a superseding _r2 status record and N1_0/N1_1 have no headroom record. For the seal record: the procedure results, the 08-only branches table, the receipts table, and the not-checked items; give the line numbers.',
  },
  {
    key: 'obligations',
    files: [T5 + 'cl477_cl308_wave2\\PROMPT_CL477_cl308_wave2_run.md', T5 + 'cl477_cl308_wave2\\RULINGS_2026-11-22_0100_cl308_wave2.md',
      T5 + 'cl477_cl308_wave2\\PUSH58_DONE.md', T5 + 'cl478_cl308_wave1_gate\\GATE_CL308_WAVE1_FINAL_AND_WAVE2_START.md',
      T5 + 'cl492_cl308_errata\\GATE_CL308_ERRATA_1540.md', T5 + 'cl492_cl308_errata\\PROMPT_CL308_W2_SUPPLEMENT_01.md',
      T5 + 'cl493_cl308_supp01_gate\\GATE_CL308_W2_SUPPLEMENT_01.md', T5 + 'cl493_cl308_supp01_gate\\PROMPT_CL308_W2_SUPPLEMENT_02.md',
      T5 + 'cl539_rulings_0054\\RULING_CL308_W2_SIX_QUESTIONS.md', T5 + 'cl541_cl308_hold_script\\RULING_CL308_W2_HOLD_SCRIPT_APPROVED.md',
      T5 + 'cl552_cl308_outage_0209\\RULING_CL308_OUTAGE_0209_ACKNOWLEDGED.md', T5 + 'cl557_cl308_seal_check_prep\\RULING_CL308_SEAL_CHECK_PREP_ACKNOWLEDGED.md',
      T5 + 'cl566_cl308_n1b0_acknowledged\\RULING_CL308_N1B0_ACKNOWLEDGED.md', T5 + 'cl571_cl308_n1b1_and_draft_edits\\RULING_CL308_N1B1_AND_DRAFT_EDITS.md',
      T5 + 'cl600_cl308_n1b3_acknowledged\\RULING_CL308_N1B3_ACKNOWLEDGED.md', B + 'REPORT_CL308_WAVE1_RESUME4.md'],
    task: 'TASK (completeness: every obligation of the final report). List every sentence in these dispatches, gates and rulings that says what the final wave-2 report (REPORT_CL308_WAVE2.md, "最终报告", "总报告", "回报", "报告里") must contain or state, or what must be listed separately, each with file, line and exact quote, and a short English paraphrase of what the report must show. Include the CL477 delivery list, CL539 item 6 (which release.py was read) and its line about the three things the binding check did not compare, CL541 (dev33 comparison both tables; list of not-checked items; the two tool cases), CL557 section 2, the supplement 01 gate item 8 line, and anything else. Also list how REPORT_CL308_WAVE1_RESUME4.md was organised (its headings) and any section it had that the wave-2 report should mirror (for example ssh_log numbers, disclosed deviations).',
  },
]

const FACTS = {
  type: 'object',
  properties: {
    facts: { type: 'array', items: { type: 'object', properties: { key: { type: 'string' }, value: { type: 'string' }, file: { type: 'string' }, line: { type: 'integer' }, quote: { type: 'string' } }, required: ['key', 'value', 'file', 'line', 'quote'] } },
    inconsistencies: { type: 'array', items: { type: 'string' } },
    gaps: { type: 'array', items: { type: 'string' } },
  },
  required: ['facts', 'inconsistencies', 'gaps'],
}

const results = await parallel(LENSES.map(lens => () =>
  agent(HEADER + lens.task + '\n\n' + fileBlock(lens.files), { label: 'map:' + lens.key, phase: 'Map', schema: FACTS })
    .then(res => ({ lens: lens.key, result: res }))))
const all = results.filter(Boolean)
log('lenses returned ' + all.filter(x => x.result).length + ' of ' + LENSES.length)
return all
