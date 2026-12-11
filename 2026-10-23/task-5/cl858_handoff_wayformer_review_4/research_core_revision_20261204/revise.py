from pathlib import Path
import hashlib, difflib

root = Path(__file__).resolve().parent
src = Path(r'C:\Users\12254\.codex\skills\research-core\SKILL.md')
raw = (root / 'SKILL.before.md').read_bytes()
assert src.read_bytes() == raw, 'Live skill changed; reconcile before editing'
old = raw.decode('utf-8').replace('\r\n', '\n')
s = old

def replace(before, after):
    global s
    assert s.count(before) == 1, before
    s = s.replace(before, after)

replace('When weighing an analysis or an idea from an independent reviewer, identify the live explanations,',
        'First establish the research question, hypotheses, current design, effective owner rulings and existing results from the ledger and relevant records. A work conversation is context, not a substitute for the governing research record or a reason to read its entire history. Never claim to have read an unretrieved source.\n\nWhen weighing an analysis or an idea from an independent reviewer, identify the live explanations,')
replace('Mathematical validity alone does not establish the value of collecting that evidence.',
        'For each suggestion, assess the actual problem, incremental evidence, existing coverage and cost. Independently assess cross-family advice too. Mathematical validity alone does not establish research value: correct but unhelpful advice does not become an execution requirement. Supporting validation should be sufficient for its agreed evidential purpose, not silently promoted into a separate conclusion or ever-stronger numerical guarantees. Reopen it only for a concrete prospect of worthwhile scientific gain.')
replace('- **I do not prescribe engineering fixes.** I state the constraint that must still hold. I rule only where a fix touches a scientific constraint, a registered number, truth, unrestorable remote state or a one-shot step.',
        '- **Executors own ordinary engineering repairs within existing authority.** I state the constraint and review actual implementation changes where needed, without turning routine defects into repeated owner rulings. Escalate actual changes to scientific constraints, registered quantities, designated runs, truth, unrestorable state or authorization. Passing checkers and completed dispatches establish readiness, not scientific progress. Do not add speculative safeguards, tests or code to generalize an adequate repair.')
replace('including the exact input and adjacent receipt paths, acceptance point and next owner.',
        'including the exact input and adjacent receipt paths, execution/output locations, acceptance point, authorized continuation and next owner. Resolve settled GPU, storage and receipt arrangements from existing rulings; separate remaining site facts from decisions the owner genuinely must make. Walk the actual path once so ordinary success does not cause another permission round.')
replace('## 4 Reading rule (tiers 0-1; tiers 2-3 read everything)',
        '## 4 Reading rule (full relevant dependency closure at tiers 2-3)')
replace('For a production launch that reuses a rehearsal, inspect differences along the actual execution path.',
        'For a production launch or repair, inspect actual differences and their producer/consumer dependencies. Credit unchanged, digest-bound evidence within its established scope; a new delivery does not itself reopen scientific acceptance. Trace resource ownership, materialization and lifetime through the actual caller. A failure possible only in an unused mode is not automatically a blocker for the bound configuration; state the applicability limit instead of generalizing the repair.')
replace('Keep an ETA attached to its measured workload and its extrapolation assumption.',
        'Keep an ETA attached to its measured workload and assumptions. Distinguish batch processing, supply waits, initialization, publication, transfer/verification/acknowledgement and already-lost time. Use existing production timing when it answers the question. A fast prefix does not establish full-run sustainability; unknown overhead stays unknown. An available average time allowance is not a new per-epoch timeout, and a launch does not establish deadline feasibility.')
replace('When a resource threshold fires, reconstruct the event order, baseline and comparison interval before attributing a cause.',
        'When a failure or resource threshold occurs, reconstruct the event order, baseline and comparison interval before attributing a cause. Separate the symptom, plausible explanation and established cause. A killed worker and an unbaselined host OOM counter do not establish why that worker died; a reasonable resource-lifetime repair does not prove the diagnosis or guarantee full-run fit.')
replace('## 6 Commit\n',
        'Keep recommendation, owner decision, prepared artefact, validated bytes, permission to send/execute, successful delivery and observed execution distinct. Never ask the owner to forward an unsettled proposal as a ruling. Reuse explicit authorization within scope; permission to coordinate chats does not itself authorize a materially different restart. If automatic approval rejects an action, finish unaffected preparation, identify the blocked action and stated reason, and ask only for missing authorization. Do not bypass the rejection or describe local validation as execution permission.\n\n## 6 Commit\n')
replace('Only checks run by a script count as prevention.',
        'A promise to be more careful is not a remedy; choose the smallest correction that addresses the demonstrated failure. Clearer ownership, narrower claims or a complete handoff may suffice. Automation is warranted only when its result affects an actual decision and existing evidence cannot answer it.')
replace('## 7 Routing\n',
        'Keep reviewer tooling failures local: use a known encoding-safe write method, shell-appropriate paths and bounded output that retains the necessary evidence. After a failed check, inspect its actual diagnostic and parsing rule before retrying. Run dependent commit, digest and send steps only after their prerequisites succeed. Repair reviewer-authored materials without adding executor work or reopening unchanged science.\n\n## 7 Routing\n')
replace('Cases live in `CASES.md`.',
        'Integrate lessons where the decision is made, rather than appending a universal checklist. Distinguish observed mistakes, owner corrections and speculative risks; do not turn speculative risks into new requirements. Cases live in `CASES.md`.')

stage = root / 'research-core' / 'SKILL.md'
stage.write_bytes(s.encode('utf-8'))
(root / 'research-core.diff').write_bytes(''.join(difflib.unified_diff(old.splitlines(True), s.splitlines(True), fromfile='before/SKILL.md', tofile='revised/SKILL.md')).encode('utf-8'))
assert s.split('---', 2)[:2] == old.split('---', 2)[:2]
print('original_sha256', hashlib.sha256(raw).hexdigest())
print('revised_sha256', hashlib.sha256(stage.read_bytes()).hexdigest())
print('words', len(old.split()), len(s.split()))
