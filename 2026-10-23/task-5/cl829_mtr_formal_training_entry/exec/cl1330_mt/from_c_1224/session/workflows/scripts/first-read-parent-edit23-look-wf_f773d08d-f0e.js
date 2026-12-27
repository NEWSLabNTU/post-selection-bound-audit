export const meta = {
  name: 'first-read-parent-edit23-look',
  description: 'One agent that wrote none of it looks at the repair of the hand-over after a death',
  phases: [{ title: 'Look' }],
}
const S = 'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w'
const Q = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent'
const RULES = `Hard rules. Work on this PC only: no ssh, no server contact, no network. Never start wsl.exe or a plain "bash" in a subprocess. Never use python -c, heredocs or stdin python: write every script to a file in your own folder first. Never edit, move or delete an original; copy into your own folder and work there. Delete nothing. No git. Interpreter: C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe with -B -s -X utf8. The PC has little free memory and other tests are running on it: one test process group at a time, each command about a minute. Report only; send nothing to anybody. Aim to be done in about ten minutes.
Rule 13 (verbatim, it binds you): "内容检索（grep -r、find 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。"
Named for you: the folder ${Q} (read only), the made-up data ${S}/run41/v2/varied_ppp (read only), D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields (only on PYTHONPATH) and your own folder ${S}/review41e (make it).`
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
The repair is ${Q}/records/edit23.py, already applied in ${Q}/code/seed41.py (functions number_of, told, last_state, close), ${Q}/code/parent41.py (step) and one expected word in ${Q}/rehearsal/run41.py. The versions before it are in ${Q}/records/before23/code. The process that holds the labels (class Seed, class Truth) is meant to be unchanged: confirm that by a diff. Read also ${Q}/code/staged_r10.py (keep, kept, unfinished, settled, finish, handed, restore, seed_stage), ${Q}/code/store41.py (Handle, Sink), ${Q}/code/check_records40.py (how it looks records up and its verdict), ${Q}/code/joint41.py. Tests: ${Q}/records/state23.py with hooks23.py (usage in its head; data ${S}/run41/v2/varied_ppp/parts.json, but give your own folder as rehearsal root, and set PYTHONPATH and the three *_NUM_THREADS=1 as ${Q}/records/final41.sh does).
What last_state() does: if the last STATE file does not name every sealed record on disk (or there is none), it makes the next STATE from the files: the newest stage folder that holds F and F_product, plus the finish folders of both disks if that is the last stage; every digest must be the one of its line in STORE_<seed>.jsonl; a file without a line is named 'unlogged' and needs a person; what is missing is 'open' and needs a person; C that died with the process is 'open' too, C that had failed by itself is not.
Question: can this hand over something it must not (a damaged record, a record of another attempt, a wrong gate, a missing record without a person, a failure of C that is not told, a wrong item12, a wrong unrecorded list that check_records40 or check_extra40 or restore() reads differently from the live case), or refuse a seed that could be saved, or behave differently from the hand-over the live process would have written for the same records? Compare the two hand-overs field by field for a run that dies just before HANDED: what the live process would have written against what close() makes when the STATE files are taken away. Think of: several stage folders; the seed whose gate did not pass (no C is due); a finish folder that holds only .unsealed files; a STORE line cut in the middle with another line glued behind it; the same line of the entry given twice; the ALIVE lock tested by the parent and then taken by the child; Windows and Linux differences you can read in the code. Try what you suspect with small scripts of your own. Findings only if you can name the exact sequence and what is lost.`, { label: 'hand-over after a death', phase: 'Look', schema: SCHEMA })