export const meta = {
  name: 'review-staged-r7',
  description: 'Two independent reviews of the corrected first-read programs: does the repair work; are good files refused',
  phases: [{ title: 'Review' }],
}
const F = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
const T5 = 'D:/Codex/2026-10-23/task-5'
const S = 'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w'
const COMMON = `
You are an independent reviewer. You did not write this code. Report only; change nothing.
Rules, all binding:
- This PC only. No ssh, no scp, no server contact of any kind, no network. Never run wsl.exe, never start plain "bash" from a subprocess.
- No "python -c", no heredoc python: write every check as a script file in your own scratch folder and run it. Interpreter: C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe with -B -X utf8 (Python 3.12, numpy). Set PYTHONPATH=${T5}/cl1329_keyan11/da29/r2/collect_01 (it holds fit29). At most two numpy processes at a time, one thread each (little free memory). Keep each script near one minute; split and run in parallel rather than wait.
- Never edit, move or delete an existing file. To change a program for a test, copy it into your scratch folder first, or patch it in memory.
- No real labels exist here and none may be looked for. All data are made up by made35.py.
- Reading scope, verbatim: "内容检索（grep -r、find 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。" Named for you: folder ${F} (this task), and the single files and folders named below. Do not list any other folder, not even one level.
Governing texts: ${T5}/cl1334_first_read_fields/SUPP02_MTR_WOMD_PROJECTION_12B_20261222.md ; ${T5}/cl1334_first_read_fields/REPLY03_MTR_WOMD_FIRST_READ_20261222.md ; ${T5}/cl1334_first_read_fields/SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md .
Programs under test in ${F}: staged_r7.py, endpoint36.py, check_extra36.py, check_records36.py, NAMES36.txt (made by make_names36.py). Unchanged and already reviewed: mtr_sink34.py, projection33.py, profile33.py, check_statistics31.py, fields31.py. Differences to the version reviewed before: DIFF_staged_r7_from_r6.diff, DIFF_endpoint36_from_34.diff, DIFF_check_extra36_from_34.diff, DIFF_check_records36_from_34.diff. Plan and results: ACCEPTANCE_PLAN_r7.md, records/PLAN_DIGEST_r7.txt, records/r7/. Tests: run_*36.py, run_seed37.py (run_seed36.py with one test-helper name corrected), made35.py, drive37.py. Scripts of the last reviewers: records/evidence_r6/. The registered package fit29 is ${T5}/cl1329_keyan11/da29/r2/collect_01/fit29/ (read-only). Sealed made-up seeds of the last run, read-only: ${S}/ff7/ (s06, s07, s08 gate passed; s0x_refused gate failed; s06_<fault>, some with later/; jointA, jointB; refuse/).
What the last review found, now said to be corrected: (1) F_statistics could not be written again after two failed writes; (2) an analysis that failed in the stream or in the computation could not be finished later in the same process; a finished one was ignored by restore(); (3) the acceptance programs accepted lists with one value per window under neutral names, records of another seed, blank tables, wrong pooled bands; (4) the pooled endpoint values were withheld when only a seed that failed its gate was missing. Known and not to be reported again: the ADE per action and the replicate means let a reader of the private files work out single errors; that is a decision for the coordinator.
Context: a seed's process reads the labels once and cannot read them again. Whatever it does not write is lost; whatever raises before F and C are sealed ends the seed.
Classify each finding: MUST (a wrong number, a lost or wrongly accepted record, a good record that would be refused in the real read with no way on, a violated ruling), SHOULD (real weakness), NOTE. For each MUST and SHOULD give a reproduction you actually ran, with its output. Do not pad: no style remarks, no extra tests for their own sake. Say plainly what you checked and found right, and what you did not check.`
const SCHEMA = { type: 'object', required: ['findings', 'checked', 'not_checked'], properties: {
  findings: { type: 'array', items: { type: 'object', required: ['level', 'where', 'what', 'evidence', 'fix'], properties: {
    level: { type: 'string', enum: ['MUST', 'SHOULD', 'NOTE'] }, where: { type: 'string' }, what: { type: 'string' }, evidence: { type: 'string' }, fix: { type: 'string' } } } },
  checked: { type: 'array', items: { type: 'string' } }, not_checked: { type: 'array', items: { type: 'string' } } } }
phase('Review')
const [repair, strict] = await parallel([
  () => agent(`${COMMON}
Your half: THE REPAIR IN THE SEED PROCESS. Your scratch folder: ${S}/ff7_rev1 (create it).
1. staged_r7.py against staged_r6.py, line by line: can any added or moved statement end the seed before F or C is sealed, change the bytes of F, C, F_product, F_statistics, C_product, or ask for a second opening of the truth? Is the truth kept in memory exactly the one used, and dropped when nothing is open?
2. keep(), names(), kept(), unfinished(), finish(), analyses(), store(), repeat(), Rows, restore(): every combination of failed writes and failed analyses you can think of, for a seed that passed and for one whose gate failed, with C present, broken or absent, finish() called twice, finish() whose own writes fail, finish() with a stream that raises, finish() without streams after a stream fault. After each: is everything still named that is open, is nothing named that is closed, are the last written records the right ones, and does the joint route (restore, combined, beside, paired, mtr_sink34.finish) give the bytes of the good run? Inject faults the tests do not cover and run them.
3. endpoint36.together(): pooled values with every pattern of missing and failed records.
4. Peak memory: rows, truth and the fitted seed now stay longer; read records/r7/scale.txt and judge from the code whether the C stage at 5,858 windows holds more than before.`, { label: 'repair', schema: SCHEMA }),
  () => agent(`${COMMON}
Your half: THE ACCEPTANCE PROGRAMS, BOTH WAYS. Your scratch folder: ${S}/ff7_rev2 (create it).
1. FALSE REFUSAL first, it is the new risk. Which legitimate records and members of a real read would check_records36.py or check_extra36.py refuse? Read the code that writes each record (staged_r7.py, fields31.py, projection33.py, profile33.py, endpoint36.py, projection_sign/womdr/projection_sign.py, projection_sign_joint.py, writers.py, and in fit29 cl298_core.py, executed29.py, joint.py, statistics code) for names, lists, texts and blanks that appear only in some data: small cells and their markers (the made-up seeds never had a suppressed cell in the projection, so build such documents through the registered functions and run both programs on them), non-finite values, a chosen row without a threshold, a seed whose executed share is absent, no window without an outside candidate, a native ratio without a point, one passer, none, C absent for a passer. Compare with NAMES36.txt and with the length limits of closed().
2. FALSE ACCEPTANCE: files that are incomplete, swapped, altered or that hold one value per window or per action, and are still accepted by both programs together. The new claim is that a joint member equals what the sealed records give and that a record belongs to its F and C bytes; try to break it.
3. The rows 6a, 10d, 10e, 10f and 13 of ACCEPTANCE_PLAN_r7.md: could the test pass with the property false? Name only cases you ran.
4. Time and memory of both programs at 5,858 windows with about 440 inputs each, from the code and records/r7/scale.txt.`, { label: 'acceptance', schema: SCHEMA }),
])
return { repair, strict }