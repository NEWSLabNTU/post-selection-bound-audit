export const meta = {
  name: 'first-read-parent-edit25-look',
  description: 'A short last look at the closing repair of the hand-over after a death',
  phases: [{ title: 'Look' }],
}
const S = 'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w'
const Q = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent'
const RULES = `Hard rules. Work on this PC only: no ssh, no server contact, no network. Never start wsl.exe or a plain "bash" in a subprocess. Never use python -c, heredocs or stdin python: write every script to a file in your own folder first. Never edit, move or delete an original; copy into your own folder and work there. Delete nothing. No git. Interpreter: C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe with -B -s -X utf8. The PC has little free memory and other tests are running on it: one test process group at a time, each command about a minute. Report only; send nothing to anybody. Be done in about eight minutes.
Rule 13 (verbatim, it binds you): "内容检索（grep -r、find 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。"
Named for you: the folder ${Q} (read only), the made-up data ${S}/run41/v2/varied_ppp (read only), D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields (only on PYTHONPATH), the scripts and runs of the two readers before you in ${S}/review41e and ${S}/review41g (read only) and your own folder ${S}/review41h (make it).`
const SCHEMA = {
  type: 'object',
  properties: {
    findings: { type: 'array', items: { type: 'object', properties: {
      title: { type: 'string' }, where: { type: 'string' }, what_is_wrong: { type: 'string' }, evidence: { type: 'string' }, repair: { type: 'string' },
      single_fault: { type: 'boolean', description: 'true if the death of the process alone, without any damaged or lost file, leads to it' },
      severity: { type: 'string', enum: ['hands over something wrong', 'loses a seed that could be saved', 'misleading or missing', 'minor'] } },
      required: ['title', 'where', 'what_is_wrong', 'evidence', 'repair', 'single_fault', 'severity'] } },
    checked_right: { type: 'array', items: { type: 'string' } },
    not_checked: { type: 'array', items: { type: 'string' } },
  },
  required: ['findings', 'checked_right', 'not_checked'],
}
phase('Look')
return await agent(`${RULES}
You look at the last repair of a program that reads a label source exactly once per seed. If a seed's process dies after the labels are open, close() makes the hand-over from the sealed files. It must never hand over a record that is damaged, foreign or silently missing, and never refuse for good a seed whose F_product is whole. Nothing real is attached: all data are made up.
The repair is ${Q}/records/edit25.py, already applied in ${Q}/code/seed41.py (functions told, first_line, last_state with fit and head, opens, close) and ${Q}/code/parent41.py (the last lines). The version before it is in ${Q}/records/before25/code. The process that holds the labels (class Seed, class Truth, acceptance) is meant to be unchanged since ${Q}/records/before23/code: confirm by a diff (${Q}/records/same23.txt says so).
Two questions, in this order of weight.
1. After the death of the process ALONE, at any point after F_product was sealed (every file whole, every disk there), is the hand-over the same, field by field, as the one the live process would have written for the same records, except the fields that say it was made from the files? Take the runs of the readers before you or make one: died before HANDED; before the first STATE; between a finish() and the next STATE; while C was read; with a spare disk; a seed whose gate did not pass. Does an untouched seed ever ask a person, or go to 'passed_over' or 'changed' without a cause?
2. Does edit25 open anything new: fit() passing over a good live STATE (think of a STATE after finish() on the spare disk, of folders as strings, of a record whose name came twice in the log), the digest taken from the header of F_product or C_product, the choice between two stage folders?
Do not look for further combinations of a death with two or more damaged files. Tests: ${Q}/records/state25.py with hooks24.py (usage in its head; outputs appear in ${Q}/records/final during your work). Findings only if you can name the exact sequence and what is lost.`, { label: 'closing repair', phase: 'Look', schema: SCHEMA })