export const meta = {
  name: 'first-read-parent-last-look',
  description: 'Last look by two agents that wrote none of it: the three small repairs, and the facts in the draft delivery',
  phases: [{ title: 'Look' }],
}
const S = 'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w'
const Q = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent'
const RULES = `Hard rules. Work on this PC only: no ssh, no server contact, no network. Never start wsl.exe or a plain "bash" in a subprocess. Never use python -c, heredocs or stdin python: write every script to a file in your own folder first. Never edit, move or delete an original; copy into your own folder and work there. Delete nothing. No git. Interpreter: C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe with -B -s -X utf8. The PC has little free memory: at most one group of test processes at a time, each command about a minute. Report only; send nothing to anybody.
Rule 13 (verbatim, it binds you): "内容检索（grep -r、find 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。"
Named for you: the folder ${Q} (read only) and your own folder.`
const SCHEMA = {
  type: 'object',
  properties: {
    findings: { type: 'array', items: { type: 'object', properties: {
      title: { type: 'string' }, where: { type: 'string' }, what_is_wrong: { type: 'string' }, evidence: { type: 'string' }, repair: { type: 'string' },
      severity: { type: 'string', enum: ['loses or falsifies a read', 'wrong statement', 'misleading or missing', 'minor'] } },
      required: ['title', 'where', 'what_is_wrong', 'evidence', 'repair', 'severity'] } },
    checked_right: { type: 'array', items: { type: 'string' } },
    not_checked: { type: 'array', items: { type: 'string' } },
  },
  required: ['findings', 'checked_right', 'not_checked'],
}
phase('Look')
const r = await parallel([
  () => agent(`${RULES}
Your own folder: ${S}/review41d/repairs (make it).
You look at the last three small repairs of a program that reads a label source exactly once per seed. If a seed's process dies after the labels are open, the seed may be lost, so every path matters. Nothing real is attached: all data are made up.
Read ${Q}/INTERFACE.md (last section first), then ${Q}/code/seed41.py whole, ${Q}/code/common41.py, ${Q}/code/parent41.py. The three repairs are in ${Q}/records/edit20.py (the state file STATE_<seed>_<k>.json is written when the stage is over and after every finish(); a state that could not be written is tried again while the process waits; a HANDED file that is in place ends the loop although the folder could not be synced). The previous version of the programs is ${S}/next10/code. Tests: ${Q}/records/unit20.py, ${Q}/records/state18.py (case gap) with ${Q}/records/hooks18.py; stored outputs in ${Q}/records/final.
Question: do these repairs close what they claim, and do they open anything new? Think of: note() raising something else than OSError; note() called when out is half finished or out.receipts is empty; a state written after a failed finish() that names a folder with partial records; close() reading such a state and accepting something it must not; the retry inside wait() writing a state older than one that is there; the number of the state after a failed write; the disk filling with states; the time between 'stage over' and the first note(); the 'accept' path. Try what you suspect with small scripts of your own. Findings only if you can name the exact sequence and what is lost.`, { label: 'last repairs', phase: 'Look', schema: SCHEMA }),
  () => agent(`${RULES}
Also named for you: ${S}/deliver/body3.md (the draft you check), ${S}/deliver/claims.py, and any single file that claims.py names.
Your own folder: ${S}/review41d/facts (make it).
${S}/deliver/body3.md is the draft (Chinese) of a delivery to the owner of a research project about programs in ${Q}/code (parent41, prelabel41, seed41, joint41, common41, ledger41, store41, release41, labels41) and rehearsals in ${Q}/rehearsal, with stored outputs in ${Q}/records/final. Marks in double braces that hold only capital letters (CONCLUSION, TRIAL, OCERT, TOL, TOL_WHY, DRAFT, OPENLIST, NOW) are still to be filled: ignore them. Tags like [C31] point to rows of claims.py.
Check every sentence of sections 3 to 9 that states what the programs do, what was tried, or a number, against the programs and the stored outputs. Look above all for: a row of the table in section 3 that is not true as written (what is spent, which words are offered, whether the same command line really goes on, whether it was really walked through in the scenario named by its tag); a statement in sections 4 to 6 that the code contradicts; numbers that do not add up (for instance the counts in section 7 are the author's summary of three review rounds and cannot be checked by you: leave them); a limit of the programs that the reader needs before using them and that sections 5 and 8 do not say. For each problem quote the sentence, name the line of the program or output that contradicts it, and give the corrected sentence in plain Chinese. Do not comment on style.`, { label: 'facts of the delivery', phase: 'Look', schema: SCHEMA }),
])
return r