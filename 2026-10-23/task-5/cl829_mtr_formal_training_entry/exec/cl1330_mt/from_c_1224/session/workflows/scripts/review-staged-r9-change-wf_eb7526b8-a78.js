export const meta = {
  name: 'review-staged-r9-change',
  description: 'Two independent reviews of the change from version 8 to 9: programs against the registration page, and the acceptance programs both ways',
  phases: [{ title: 'Review' }],
}
const F = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
const W = 'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w'
const REG = 'D:/Codex/2026-10-23/task-5/cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md'
const SUPP = 'D:/Codex/2026-10-23/task-5/cl1334_first_read_fields/SUPP05_MTR_WOMD_REGISTRATION_ALIGN_20261223.md'
const RULES = `Working rules, all binding:
- This PC only. No ssh, no server contact, no network. Never start wsl.exe and never call plain "bash" from a subprocess (it is WSL here).
- No inline python (no "python -c", no heredoc or stdin python): write every script as a file in your own scratch folder, then run it.
- Delete nothing. Change no existing file. Write only in your own scratch folder (named below).
- No subagents.
- Free memory is small: at most two python processes at a time, one thread each (OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1), nothing above 1 GB. Keep each script under about a minute. The author's own test driver may be running at the same time.
- Everything is made-up data. No real result, no label is needed or allowed.
- Rule 13, verbatim, binding for you: "内容检索（grep -r、find 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。"
  Named for you: ${F} (this task's folder), ${W} (scratch), the registered package D:/Codex/2026-10-23/task-5/cl1329_keyan11/da29/r2/collect_01/fit29, the single files ${REG} and ${SUPP}. The other PYTHONPATH folders below: open single files the programs import, no listing, no search.
Python: C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe with -B -X utf8.
PYTHONPATH (joined by ";", all under D:/Codex/2026-10-23/task-5/): cl1329_keyan11/da29/r2/collect_01; cl1329_keyan11/da29/r2; cl1321_keyan10/candidate/t1; cl1320_keyan10/supplement; cl1323_keyan10; cl1324_keyan10; cl1324_keyan10/dense
In Git Bash set it as one string with ";" and Windows paths (D:/...).
Outputs of check_records39.py contain many HELD lines: filter them (grep -v HELD).

Background. MTR on the WOMD evaluation set will be read once per seed. A seed's process holds the truth in memory only; staged_r9.py writes records, a later joint process writes members without labels. Version 8 (staged_r8.py, projection33.py, endpoint36.py, profile33.py, mtr_sink34.py, check_records38.py, check_extra38.py, SHAPES38.txt) was reviewed by two others; what they found, and what supplement 05 asks, went into version 9. The differences stand in ${F}/DIFF_*39_from_*.diff and DIFF_staged_r9_from_r8.diff. Sealed made-up seeds made by version 9 stand (being written until about 01:41) in ${W}/ff9_t4 (folders s06, s07, s08, s06_*, many06 with 170 windows; each with receipts.json, some with later/ and finished.json); older ones in ${W}/ff8. Generators: made35.py, made38.py; how a seed is run: run_seed39.py; how members are built: run_joint39.py, run_refuse39.py; plan: ACCEPTANCE_PLAN_r9.md.

Report only what you have shown, with the script and its output. Levels: MUST = a wrong number, a lost or leaked value, a good read refused with no way out, or an incomplete one accepted; SHOULD = wrong or misleading text, or a check that passes when its property is false; NOTE = the rest. Prefer few solid findings. No praise, no style remarks. Say also what you checked and what you did not.`
const SCHEMA = {
  type: 'object',
  properties: {
    findings: { type: 'array', items: { type: 'object', properties: {
      level: { type: 'string', enum: ['MUST', 'SHOULD', 'NOTE'] }, where: { type: 'string' }, what: { type: 'string' }, evidence: { type: 'string' }, fix: { type: 'string' } },
      required: ['level', 'where', 'what', 'evidence', 'fix'] } },
    checked: { type: 'array', items: { type: 'string' } },
    not_checked: { type: 'array', items: { type: 'string' } },
  },
  required: ['findings', 'checked', 'not_checked'],
}
phase('Review')
const [page, accept] = await parallel([
  () => agent(`${RULES}

Your scratch folder: ${W}/ff9_rev1 (create it).

Your part: the programs against the registration page, and the change in the entry.
1. Read ${REG} Parts A (A2 to A4) and B (B1 to B5) in full and ${SUPP}. Then read projection39.py, endpoint39.py and the parts of staged_r9.py they use, in full. Check every row of the comparison table in ${W}/table39.md, section 四 (Chinese; registration item | program file and line | matches or not): does the cited line carry the item, and is the verdict "相符" true? Name rows that are wrong, items of A3, A4, B1 to B5 that have no row, and any property of the page that the program does not hold. Also check section 一 to 三 and 五 of that text for statements that are not true of the programs.
2. The three properties of ${SUPP} section 2 with their must-refuse cases. Try them yourself with your own small scripts: (a) two passing seeds with the same number of windows but two windows exchanged: no pooled band and a reason; also with two passers of three, with a third record absent, and when the lists agree with each other but not with the joint list; (b) 2,000 replicate means anywhere in the joint file; (c) each of fixed6, replace, magnitude_motion, sign_motion written as 0 in the seed record and in the joint document.
3. The change in staged_r9.py from staged_r8.py: a digest per window over the three losses of every input decides whether a second pass (finish()) is the ledger that was read. Look for a case where a right second pass is refused or a wrong one is taken, for any effect on the first pass (records must keep their bytes: compare ${W}/ff9_t4/s06 with ${W}/ff8/s06, where only the changed texts and the new digest may differ), and for memory that is never released.`, { label: 'page+entry', phase: 'Review', schema: SCHEMA }),
  () => agent(`${RULES}

Your scratch folder: ${W}/ff9_rev2 (create it).

Your part: the two acceptance programs, in both directions.
1. check_records39.py (with SHAPES39.txt, KEYS33.txt): what changed from check_records38.py is in DIFF_check_records39_from_38.diff: kinds and sizes of the row descriptors and header of the F and C journals; seven rows of the table and five counts of the projection worked out from the F journal; a pooled correlation that is blank; the gate taken from F_statistics when F_product is absent; a C journal that is complete with nothing beside it. Try to make it refuse a good seed: gate passed and failed, small cells, no neighbours, windows without a constant velocity prediction (cv_mm null), no harmful deletion at all, no outside candidate in any window, few windows (5 to 30) and many (170), suppressed counts in the projection. Build such seeds through staged_r9.seed_stage with the made-up generators, or change good records consistently. Then try to make it accept a wrong one in what is new.
2. check_extra39.py: what changed is in DIFF_check_extra39_from_38.diff: what is due is now asked for apart from the repeated joint step (exit status, main table and supplement, the four members, C status and C against F for every passing seed whose C journal is sealed), and exit code 3 says "complete for F, C not there for a passing seed". Try it with three, two, one and no passing seed; with C present, not offered or broken for one or all seeds; with offered = all seeds, passers only, only those with C; with a fault that comes back in the repeated step (main table, supplement, statistics, C status, C against F, projection, item 12b, endpoint aggregates). Is a good folder ever refused, a bad one ever accepted, and is the code (0, 1, 2, 3) always the documented one?
3. Do the tests run_records39.py and run_refuse39.py test what the plan rows 9, 10d, 10f, 13, 15, 16, 17 say, i.e. can each check fail when its property is false?`, { label: 'acceptance', phase: 'Review', schema: SCHEMA }),
])
return { page, accept }