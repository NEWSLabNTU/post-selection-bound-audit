export const meta = {
  name: 'review-supp04-reply03',
  description: 'Two independent reviews of the MTR first-read supplement: numbers and definitions; failure paths and acceptance',
  phases: [{ title: 'Review' }],
}
const F = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
const T5 = 'D:/Codex/2026-10-23/task-5'
const S = 'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w'
const COMMON = `
You are an independent reviewer. You did not write this code. Report only; change nothing.
Rules, all binding:
- This PC only. No ssh, no scp, no server contact of any kind, no network. Never run wsl.exe, never start plain "bash" from a subprocess.
- No "python -c", no heredoc python: write every check as a script file in your own scratch folder and run it. Interpreter: C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe with -B -X utf8 (Python 3.12, numpy). At most one numpy process at a time (little free memory). Keep each script near one minute.
- Never edit, move or delete an existing file. To change a program for a test, copy it into your scratch folder first, or patch it in memory.
- No real labels exist here and none may be looked for. All data are made up by made35.py.
- Reading scope, verbatim: "内容检索（grep -r、find 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。" Named for you: folder ${F} (this task), and the single files named below.
Governing texts (read them first): ${T5}/cl1334_first_read_fields/SUPP02_MTR_WOMD_PROJECTION_12B_20261222.md ; ${T5}/cl1334_first_read_fields/REPLY03_MTR_WOMD_FIRST_READ_20261222.md ; ${T5}/cl1334_first_read_fields/SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md (it withdraws the per-window number S0 minus S of reply 03) ; for definitions ${T5}/cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md section 1.
Programs under test in ${F}: staged_r6.py (seed process, joint step), mtr_sink34.py (writer), projection33.py, profile33.py, endpoint34.py, check_extra34.py, check_records34.py, KEYS33.txt. Differences to the version already accepted: DIFF_staged_r6_from_r3.diff, DIFF_mtr_sink34_from_31.diff. Original programs: orig/staged.py, orig/mtr_sink29_r2.py. Plan and results: ACCEPTANCE_PLAN_r6.md, records/PLAN_DIGEST_r6.txt, records/r6/. Tests: run_*35.py, made35.py, drive35.py. The registered reader package fit29 is ${T5}/cl1329_keyan11/da29/r2/collect_01/fit29/ (native.py, main.py, three_r3.py, cl298_core.py, items18_k31.py, joint.py). Sealed made-up seeds from the last run, read-only: ${S}/ff6/ (s06, s07, s08 gate passed; s0x_refused gate failed; s06_<fault>).
Context: a seed's process reads the labels once and cannot read them again. Whatever it does not write is lost; whatever raises before F and C are sealed ends the seed. Numbers must follow the registered definitions exactly.
Classify each finding: MUST (a wrong number, a lost or wrongly accepted record, a violated ruling), SHOULD (real weakness), NOTE. For each MUST and SHOULD give a reproduction you actually ran, with its output. Do not pad: no style remarks, no extra tests for their own sake. Say plainly what you checked and found right, and what you did not check.`
const SCHEMA = { type: 'object', required: ['findings', 'checked', 'not_checked'], properties: {
  findings: { type: 'array', items: { type: 'object', required: ['level', 'where', 'what', 'evidence', 'fix'], properties: {
    level: { type: 'string', enum: ['MUST', 'SHOULD', 'NOTE'] }, where: { type: 'string' }, what: { type: 'string' }, evidence: { type: 'string' }, fix: { type: 'string' } } } },
  checked: { type: 'array', items: { type: 'string' } }, not_checked: { type: 'array', items: { type: 'string' } } } }
phase('Review')
const [numbers, paths] = await parallel([
  () => agent(`${COMMON}
Your half: NUMBERS AND DEFINITIONS. Your scratch folder: ${S}/ff6_rev1 (create it).
1. endpoint34.py: write your own calculation of E_FDE, H_FDE, Hdel_FDE, W4_FDE, W2_FDE, their standard errors, the 2,000 replicate means, the pooled points and the pooled band, from supplement 04 section 1 and amendment 02, without reading run_endpoint35.py first; compare with a seed made by staged_r6.py. Check signs, frame index, Top-1 rule and ties, L=0, the legal sets, which correction is used when N6 or S does not act, which draws rows are used, and that the two-passer and one-passer cases follow the text.
2. profile33.py on arm C: C's own trajectories and probabilities, F's windows, tiers and constant velocity, and C minus F. Registered constant velocity (cl247_core.cv_pred).
3. Journals: every remaining column of F and C is what it was in the original program; no per-action or per-window FDE anywhere in any record or member (search the bytes and the array layouts, also under other names).
4. Is there any place where a number is described in a file's own text differently from what is computed?`, { label: 'numbers', schema: SCHEMA }),
  () => agent(`${COMMON}
Your half: FAILURE PATHS AND ACCEPTANCE. Your scratch folder: ${S}/ff6_rev2 (create it).
1. staged_r6.py: for every statement that the new version adds or moves in seed_stage, restore, beside and combined, ask what happens if it raises, returns something wrong or runs out of memory: can it end the seed before F or C is sealed, change F, C, the main table, the supplement, the statistics, the projection or item 12b, or ask for a second read? Inject faults at places the tests do not cover (see faults in run_seed35.py) and run them.
2. unfinished(), held, keep(): is everything that exists only in memory named, in every combination of failures, and is there enough to finish the endpoint aggregates later?
3. mtr_sink34.py: a fault or interrupt at each new member; order; exit record.
4. check_extra34.py and check_records34.py: find files that are incomplete, swapped or altered and still accepted (fields removed, values replaced by null, another seed's values, pooled value over the wrong seeds, a per-window list hidden in a document, replicates of another seed), and good files that are refused (small windows count of 4 or fewer, one passer, none).
5. The tests: which rows of ACCEPTANCE_PLAN_r6.md could still pass with the property false? Name only those with a concrete example that you ran.`, { label: 'failure paths', schema: SCHEMA }),
])
return { numbers, paths }