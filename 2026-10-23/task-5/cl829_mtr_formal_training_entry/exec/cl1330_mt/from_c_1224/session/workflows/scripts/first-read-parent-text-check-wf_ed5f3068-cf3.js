export const meta = {
  name: 'first-read-parent-text-check',
  description: 'One agent checks the corrected delivery text against the programs and the stored outputs',
  phases: [{ title: 'Check' }],
}
const S = 'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w'
const M = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt'
const Q = M + '/first_read_parent'
const RULES = `Hard rules. Work on this PC only: no ssh, no server contact, no network. Never start wsl.exe or a plain "bash" in a subprocess. Never use python -c, heredocs or stdin python: write every script to a file in your own folder first. Never edit, move or delete an original. Delete nothing. No git. Interpreter: C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe with -B -s -X utf8. The PC has little free memory and other tests are running on it: read rather than run; do not start the rehearsals. Report only; send nothing to anybody. Aim to be done in about eight minutes.
Rule 13 (verbatim, it binds you): "内容检索（grep -r、find 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。"
Named for you: the folder ${Q} (read only); the single files ${S}/deliver/body7.md and ${S}/deliver/claims.py; the single files ${M}/link08prod/ordercert07_collect07_c3.out, ordercert08_collect08_c3.out, receive_cert07_c3.txt, receive_cert08_c3.txt, tail08b_classify_c1.out, tail08b_collect_c1.out in the same folder; your own folder ${S}/review41f (make it).`
const SCHEMA = {
  type: 'object',
  properties: {
    findings: { type: 'array', items: { type: 'object', properties: {
      quote: { type: 'string' }, what_is_wrong: { type: 'string' }, evidence: { type: 'string' }, corrected_sentence: { type: 'string' },
      severity: { type: 'string', enum: ['wrong statement', 'misleading or missing', 'minor'] } },
      required: ['quote', 'what_is_wrong', 'evidence', 'corrected_sentence', 'severity'] } },
    checked_right: { type: 'array', items: { type: 'string' } },
    not_checked: { type: 'array', items: { type: 'string' } },
  },
  required: ['findings', 'checked_right', 'not_checked'],
}
phase('Check')
return await agent(`${RULES}
${S}/deliver/body7.md is the Chinese text of a delivery to the owner of a research project: programs in ${Q}/code (parent41, prelabel41, seed41, joint41, common41, ledger41, store41, release41, labels41), rehearsals in ${Q}/rehearsal, tests and stored outputs in ${Q}/records (records/final is being written again right now by a last test run: a file may be missing for some minutes; records/before23 holds the version before the last change). Marks in double braces are filled later; tags like [C31] point to rows of claims.py. An earlier reader found 20 inexact sentences; the text was corrected after that reader. The last change of the programs is ${Q}/records/edit23.py; ${Q}/records/same23.txt says what it left alone.
Check the corrected text once more, sentence by sentence, sections 1 to 10: each row of the two tables in section 3 (what is spent, which words are offered, what the same command line does, whether the scenario behind the tag really walked it), the paragraph on how to answer, the numbers of section 2 against records/trial_numbers41.txt and records/s15_look_both_3.txt, section 5 against make_draft41.py and release41.py, section 6 (also whether the five questions say what the reader must know to decide), section 7 (only what it says about the last change), section 8, section 9 against ACCEPTANCE_PLAN_r1.md, section 10 against the six named receipt files. Look for sentences that contradict each other. For each problem quote the sentence and give the corrected one in plain Chinese. Do not comment on style or length.`, { label: 'corrected text', phase: 'Check', schema: SCHEMA })