export const meta = {
  name: 'proofread-merged-delivery',
  description: 'One independent reader checks every number, path and reference of the finished delivery text against its sources',
  phases: [{ title: 'Proofread' }],
}
const W = 'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w'
const T5 = 'D:/Codex/2026-10-23/task-5'
const F = T5 + '/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
const S = {
  type: 'object', additionalProperties: false, required: ['findings', 'confirmed', 'outside'],
  properties: {
    findings: { type: 'array', items: { type: 'object', additionalProperties: false, required: ['severity', 'where', 'claim', 'evidence', 'fix'],
      properties: { severity: { enum: ['MUST', 'SHOULD', 'NOTE'] }, where: { type: 'string' }, claim: { type: 'string' }, evidence: { type: 'string' }, fix: { type: 'string' } } } },
    confirmed: { type: 'array', items: { type: 'string' } },
    outside: { type: 'array', items: { type: 'string' } },
  },
}
phase('Proofread')
const r = await agent(`You did not write this text. Proofread the finished delivery ${W}/draft_a.md (Chinese; {{NOW}} is filled later) before it is handed over. The programs are final and must not change; only the text can. About 15 minutes.

Check against the sources, by opening the named files:
1. Every number, count, time and digest in the text against the file its tag [Cnn] names (the claims block at the end maps tags to files), in particular ${F}/records/r10/*.txt (formal run of today 03:01 to 03:35), records/r8/*.txt (reused results of 22 December 23:43), records/evidence_r10/. Compute SHA-256 of ${F}/projection39.py and ${F}/endpoint40.py yourself with a saved script or sha256sum.
2. Section one and four: paths, file names and line numbers against the files as they are now.
3. Does the delivery answer everything asked? Requests: ${T5}/cl1334_first_read_fields/ SUPP02_MTR_WOMD_PROJECTION_12B_20261222.md, REPLY03_MTR_WOMD_FIRST_READ_20261222.md, SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md, SUPP05_MTR_WOMD_REGISTRATION_ALIGN_20261223.md, SUPP06_MTR_WOMD_ACTED_FLAGS_20261223.md; the registration page ${T5}/cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md; ${T5}/cl1336_answer_keyan11_acted_flags/ANSWER_KEYAN11_ACTED_FLAGS_20261222.md. List any asked item that the text does not answer, with the words of the request.
4. Sentences that say more than the evidence shows, contradict another part of the text, or that a reader who did not follow this work cannot understand (an undefined term, an old name). Which of the results marked "沿用" are really from records/r8 and which results without the mark are really in records/r10?
5. The files named in the text exist (five DIFF_*.diff, the plan, evidence folders, SHAPES40.txt where named).

Rules: this PC only; no ssh, no server, no network; never wsl.exe and no plain "bash" as a subprocess; no "python -c" and no python from stdin, save scripts as files first; delete nothing, change nothing; write only into the new folder ${W}/ff10_rev4. One process at a time. Python: "C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -B -X utf8 <script>. Report only.
Rule 13, verbatim: "内容检索（grep -r、find 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。"

Return findings (MUST = false or missing; SHOULD = misleading or hard to understand; NOTE) with evidence and the exact replacement sentence in Chinese where you propose one, what you confirmed, and anything done outside the named places.`, { label: 'proofread', phase: 'Proofread', schema: S })
return r