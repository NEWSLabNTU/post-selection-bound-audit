export const meta = {
  name: 'first-read-parent-edit24-look',
  description: 'One agent that wrote none of it looks at the second repair of the hand-over after a death',
  phases: [{ title: 'Look' }],
}
const S = 'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w'
const Q = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent'
const RULES = `Hard rules. Work on this PC only: no ssh, no server contact, no network. Never start wsl.exe or a plain "bash" in a subprocess. Never use python -c, heredocs or stdin python: write every script to a file in your own folder first. Never edit, move or delete an original; copy into your own folder and work there. Delete nothing. No git. Interpreter: C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe with -B -s -X utf8. The PC has little free memory and other tests are running on it: one test process group at a time, each command about a minute. Report only; send nothing to anybody. Aim to be done in about ten minutes.
Rule 13 (verbatim, it binds you): "内容检索（grep -r、find 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。"
Named for you: the folder ${Q} (read only), the made-up data ${S}/run41/v2/varied_ppp (read only), D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields (only on PYTHONPATH), the scripts and runs of the reader before you in ${S}/review41e (read only) and your own folder ${S}/review41g (make it).`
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
return await agent(`${RULES}
You look at one repair of a program that reads a label source exactly once per seed. If a seed's process dies after the labels are open, the seed may be lost; and a seed must never be handed over with a record that is damaged, foreign, or silently missing. Nothing real is attached: all data are made up.
The repair is ${Q}/records/edit24.py, already applied in ${Q}/code/seed41.py (functions first_line, last_state, opens, close) and ${Q}/code/parent41.py (step). The version before it is in ${Q}/records/before24/code. The process that holds the labels (class Seed, class Truth) is meant to be unchanged: confirm by a diff.
The reader before you found, on the version before: (1) one damaged or lost side record closed the way for good; (2) an absent spare disk was not said; (3) C that died with the process was no longer named after a second made state; (4) a hand-over with C_product but without C was let through and stopped the joint step for ever; (5) failed tries without a log line were not told.
Questions: does edit24 close these five, and does it open anything new? Think of: the pin taken from the last state or the log when both exist or disagree; an arm sealed in two stage folders with two digests in the log; an unreadable file without any pin; a state made while something was away and the thing coming back changed; opens() refusing a hand-over a person could still use, or leaving no way out where the live process would have handed over; an order given for one state and used for another; F_product sealed twice, one copy damaged; the order of refusals in parent41.step. Read ${Q}/code/staged_r10.py (kept, restore, unfinished), ${Q}/code/joint41.py, ${Q}/code/check_records40.py and ${Q}/code/check_extra40.py where you need them. Tests: ${Q}/records/state24.py with hooks24.py (usage in its head; outputs appear in ${Q}/records/final during your work). The scripts of the reader before you in ${S}/review41e may save you time: copy what you use. Findings only if you can name the exact sequence and what is lost; leave out what needs three independent faults at once.`, { label: 'second hand-over repair', phase: 'Look', schema: SCHEMA })