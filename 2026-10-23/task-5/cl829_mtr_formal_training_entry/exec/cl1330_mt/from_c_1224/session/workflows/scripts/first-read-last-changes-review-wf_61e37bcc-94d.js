export const meta = {
  name: 'first-read-last-changes-review',
  description: 'Independent look at the last edits (e19 to e22) of the MTR WOMD first-read program, findings checked by a second agent',
  phases: [{ title: 'Review' }, { title: 'Verify' }],
}
const R = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final'
const W = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1223/review27'
const S = 'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w'
const COMMON = `
You look at a program written by somebody else. It reads the labels of an evaluation set ONCE per model seed; a mistake after the labels are open cannot be repaired. Nothing real is on this PC: only made-up data.

Program: ${R}/code (final version). The version before the last edits: ${R}/records/edits/before_e19_code. Edit scripts with reasons: ${R}/records/edits/e19_review.py, e21_places.py, e22_spare.py; difference: e19_review.diff. Interface text: ${R}/INTERFACE_r2.md. The two governing texts: D:/Codex/2026-10-23/task-5/cl1341_mtr_first_read_prep/DISPATCH_MTR_FIRST_READ_PREP_20261223.md and SUPP01_MTR_FIRST_READ_PREP_20261223.md in the same folder. Findings that led to the edits: ${S}/review26/review_labels.md, review_stops.md, review_free.md, review_walk.md.
Test programs: ${R}/rehearsal (run41.py, hooks41.py, dress42.py, labels_try42.py), ${R}/records (unit25.py, state25.py, state26.py, hooks26.py, small27.py); how they are started: ${R}/records/final26.sh; stored outputs: ${R}/records/final.
Python: C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe -B -s -X utf8, with OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 and PYTHONPATH=D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields.

Rules, all binding:
- This PC only. No ssh, no server, no network, no Lab Drive. Never run wsl.exe; never start a program called plain "bash" from Python (it is WSL here).
- No python -c, no python from stdin: write every script to a file first.
- Change, move or delete nothing outside your own folder. Copy what you want to try into it. Do not write below ${R}, not even __pycache__ (always -B).
- Disk C: is almost full: keep everything you make in your own folder on D:. The PC has 16 GB and other tests are running: at most one program of yours at a time, each under 2 minutes, in the foreground.
- 内容检索（grep -r、find 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。 Named here: ${R}, ${S}/review26 (the four .md files), ${S}/run41 (made-up inputs), your own folder, the two governing texts.
- Report only. Findings must be real defects with a concrete way to happen; say how you tried it. No style remarks, no wishes for more tests. An empty list is a good answer.
Severity: blocks = could lose or falsify a read, or report a failed state as good; fix = wrong but nothing is lost; note = worth one sentence.`
const FIND = { type: 'object', required: ['checked', 'findings'], properties: {
  checked: { type: 'array', items: { type: 'string' } },
  findings: { type: 'array', items: { type: 'object', required: ['title', 'severity', 'where', 'scenario', 'evidence', 'remedy'], properties: {
    title: { type: 'string' }, severity: { enum: ['blocks', 'fix', 'note'] }, where: { type: 'string' }, scenario: { type: 'string' }, evidence: { type: 'string' }, remedy: { type: 'string' } } } } } }
const VERDICT = { type: 'object', required: ['verdicts'], properties: { verdicts: { type: 'array', items: { type: 'object', required: ['title', 'real', 'severity', 'why', 'remedy'], properties: {
  title: { type: 'string' }, real: { type: 'boolean' }, severity: { enum: ['blocks', 'fix', 'note'] }, why: { type: 'string' }, remedy: { type: 'string' } } } } } }
const AREAS = [
  { key: 'seed', prompt: `Your folder: ${W}/seed. Your part: the edits in seed41.py and staged_r11.py, and their neighbours in the same functions: run(), no_C(), told_apart(), finish(), last_state(), close(), wait(), state(). Ask of every path a person or the session can take (stage, finish, check, accept, end, a death at any moment): which F is handed over, is it the one that was sealed first, are C, open, differs, judged, acceptance right, is anybody asked twice or not at all, can a name be used before it is set, can an exception inside the new lines (places(), failure_at, windows, sealed(), unlike(), gives_back()) turn a repairable stop into a lost seed.` },
  { key: 'rest', prompt: `Your folder: ${W}/rest. Your part: the edits in labels41.py (Plain, spot, Converted: read() with its retries, known(), ready(), scan() that looks through all windows after a refusal, window(), the count of future times off the grid), ledger41.py (rest(), the brake), parent41.py (memory question, the name FIRST_READ_PACE), prelabel41.py (unrecorded), release41.py (access_log), and ${R}/watch/look41.py and answer41.py. Ask: can a wrong truth now pass that was refused before; is the label file opened under one access record only and never after the scan is over; can a refused window ever give out numbers; can the retries hide a changed file; can the brake or the memory question stop or change a real read; can look41 say "the next seed may start" when one of the four points of supplement section 1 does not hold, or stay silent at a HOLD, a dead process or a non-zero exit.` },
]
const out = await pipeline(AREAS,
  a => agent(COMMON + '\n\n' + a.prompt, { label: 'review:' + a.key, phase: 'Review', schema: FIND }),
  (r, a) => !r ? { area: a.key, error: 'no answer' } : !r.findings.length ? { area: a.key, checked: r.checked, findings: [] } :
    agent(COMMON + `\n\nYour folder: ${W}/verify_${a.key}. Another reader reports the findings below about the last edits. Try to refute each one: read the lines, run the scenario on your own copy. One verdict per finding; real = false when it cannot happen in the real read or the program already handles it.\n` + JSON.stringify(r.findings, null, 1), { label: 'verify:' + a.key, phase: 'Verify', schema: VERDICT })
      .then(v => ({ area: a.key, checked: r.checked, findings: r.findings, verdicts: v && v.verdicts }), e => ({ area: a.key, checked: r.checked, findings: r.findings, error: e.message })))
return out