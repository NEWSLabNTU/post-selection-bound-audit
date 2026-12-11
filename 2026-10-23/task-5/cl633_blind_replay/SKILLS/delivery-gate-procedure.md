---
name: "delivery-gate-procedure"
description: "Use when Yiming pastes an executor's delivery, stop report or question for review, and right after any context compaction or at the start of a working day in his research sessions, before doing anything else."
---

# Gating an executor's delivery, and recovering state

Invoke `research-gatekeeping-discipline` first. This file is the operating procedure for its sections 7 and 8, plus the recovery steps after a context compaction. Reply to the user in Chinese.

It is built from the reviewer's recorded errors between 2026-10-23 and 2026-11-22. The user's standing rule is a close reading in the same turn; an impression from reading through is not a gate.

## 0 After a context compaction, or at the start of a day

1. Read the hypothesis-and-reasoning ledger first. It is a Google Doc, not a file under T5: `https://docs.google.com/document/d/10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU/edit`. Fetch it with the Drive read tool. The result is saved to a file; read the usage rules, the open hypotheses and the dated log at the end with a script.
2. Then the last sections of the research journal (Google Doc ID `13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk`).
3. The paper-writing memo: Claude Doc `https://claude.ai/artifact/Af3Saeu6RKAd7zqG6XbQJV`, and memory file `/areas/paper-writing-notes.md`.
4. T5 is `D:\Codex\2026-10-23\task-5` on the user's PC, reached at `$HOME/mnt/D:--Codex/2026-10-23/task-5` through the device bridge. List the newest `clNNN_*` directories to see the latest gates and dispatches.
5. I do not connect to servers. State on 241, 243, 142 and 139 comes only from executor reports and is labelled "executor's report, not verified".
6. Before the next compaction, update memory and the journal.

On 11-22 I skipped this after a compaction, told the user three times that I could not find the ledger, and left four hours of gates out of it.

## 1 Steps for one delivery

The user's working order (set on 11-19): list the items; check each against the source and record it in a table; conclude only from the table; re-read my text sentence by sentence; then wrap up.

1. Check the clock.
2. Recompute the SHA of every delivered file on the device; run `sha256sum -c` on any list.
3. Read the whole report and the delivered parameter or META files, not the pasted summary. If I read only part of a file, say which part.
4. List every item of the delivery and check each against its evidence (research-core §4). Label what rests only on the executor's word as unverified, with the reason.
5. Recompute independently where research-core §4.4 requires it (the number enters a judgement and was not already recomputed at the same digest).
6. Read any script meant for a one-shot step line by line (see `executor-dispatch-writing`, section 6).
7. For each question the executor raises: my decision, the reason, one rejected alternative.
8. Write the gate record (three columns: item, source `file:line`, result) and the dispatch; commit; compare SHAs on the device. The gate record comes first: no ledger entry, addendum or reply says "accepted" before the gate record exists on the PC. On 2026-11-23 (CL286 r2c) I wrote the walk addendum and a ledger entry saying "accepted" before writing the check table, and had to add the gate record and a second ledger entry afterwards.
9. Append an entry to the ledger with `insertText` and `endOfSegmentLocation`. First line: date, time, subject, file name and SHA prefix. Following lines start with "- ". End with one empty line. Update the matching hypothesis when the result bears on it.
10. Reply.

Check what the gate rests on and stop there. Do not keep the work in audit when the experiment could proceed.

## 2 What to check every time

**The executor's checks**
- The check script's SHA is the same before and after the run. No method was changed and rerun until it passed (the "26 leaves" case was a comparison altered until it returned true).
- Scope: how many items were compared and which were not.
- Whether the evidence was filtered before it reached me. I once accepted "nothing was opened" from evidence filtered by path.
- Whether a test reached the branch in question: strict or non-strict mode, real-mode-only lines, the failing branch.
- Whether a "passed" rehearsal went past the critical line, what it replaced and what it did not cover. On 11-22 a rehearsal stopped one line before a fatal defect.
- A back-test and a stand-in run can agree and both be wrong. Ask what differs between stand-in and real data.
- A rehearsal that "passed" is compared with the real run's order: which roles ran, in which process, in what sequence, and whether any real step runs after a step that was last in the rehearsal. On 11-22 a rehearsal passed 1/1 while the real order would have failed at the sixth role.
- "Behaviour unchanged" in my gate record names its scope: the diff, or the whole real path. I do not write the second from having read the first.
- When a delivery reports that a required check could not be done because the evidence was never produced, I trace when it stopped being obtainable and which document of mine asked for it without saying how; that goes into the record as my error, with the date.

**Status and attribution**
- File time and size do not prove which stage a run reached. I wrote "verified that 0.h5 was complete" and was corrected twice.
- Equal hashes before and after do not prove a file was unchanged during the read.
- A non-zero exit can be a registered accept path; read the rule before describing it.
- Who found a problem: I credited a deployed monitor with a detection the executor had made by hand.
- "No report file" is not "no evidence". Look for the raw output the executor left. On 11-20 I kept labelling readings unverified while the raw output was on the PC.
- Look at every running line, not only the one the user pasted. On 11-21 a stalled rehearsal went unnoticed until the user pointed at it.
- **Read event logs in time order, not line order.** An entry marked "(earlier)" or carrying an earlier time than the line above it was back-filled. Accept it only when it says so, and check its time against an independent record (the task id, the pid file's STARTED line, the ssh_log). An unmarked back-filled entry in a record the gate relies on is a status reported without a basis. On 2026-11-23 line 2 of `s22_alarm_handling.txt` (seq 1, 15:03:51) was written after line 1 (seq 2, 15:14:02); it was labelled "(earlier)" and recorded as a known defect.
- Server clocks differ from the PC. One server was measured about 2 min 39 s behind (11-06); 241 was within one second. When the order of two events matters, record both clocks.

**Reading delivered code**
- Read all file types the run uses, not only .py.
- Read call paths, not only constants. On 11-20 I read a band routine twice and checked only the constants.
- Look for limits that are not enforced (a read loop with no byte cap), retry loops without an upper limit, summaries that ignore incomplete items, checks that follow symlinks, probes that run before a guard, reads of files whose reported size is 0 (/proc/meminfo), copy scripts that exit silently on an unexpected exception.
- Checks that classify processes or GPUs: ask what happens with other processes of the same account.
- Contradictions between two lines of the same document. On 11-20 I read line 180 of a spec without holding it against line 240.
- Programs reused from another model: look for constants of the first model (a slot count fixed at 14 stopped valid 31-slot windows in eight groups of frozen programs).

**Numbers**
- Recount from the raw file and know the base of every count. On 11-22: 2,289 tie groups in total, 1,486 effective.
- Simple mean against pooled mean (−29.9 against +6.7 for the same quantity). A check that adds strata back by window count fails when strata have different windows per day.
- Whether my own "verification" is an algebraic identity of the same numbers.
- A setting that looks suspicious is compared with the reference config before I call it wrong (`train_shuffle=False` matched the AutoBot formal config).
- A mismatch is traced to its source before it is called a typo.
- Counts in my own record (MUST items, categories, totals) are counted by script.

**Truth and disclosure**
- Access log: entry before the open, one read per seed, purpose and reader.
- Whether written statistics can be inverted to per-window values (small-cell rule); what may be written to disk and where.
- Training-split futures are training labels. Development, confirmation, sealed and WOMD evaluation labels are protected. Building an H5 writes truth mechanically and is logged as "build, not a read"; equality checks output counts only.

**Refusals and violations**
- Every refusal, error or STOP in the report: find out why it refused.
- A violation: what happened, why the executor went round it, why the rule did not act, then a mechanism. "No loss" alone is not a gate.
- Destructive-command scan: read the raw output; confirm delivered files are unchanged.

**My own gate**
- Do not write "may proceed to approval" while any required item is unchecked. I once approved a recheck and missed three gaps and a regression.
- Judge a reviewer's comments independently: necessary or minor, science or engineering.
- When the user says I missed something, check it and say exactly what I missed.
- **Reading inventory (superseded by research-core §4 and his ruling of 2026-11-23 21:35; kept as the record of why).** At the start of a gate I list every file the delivery names plus every file those scripts import, read or send (one `ls`/grep pass), into `READING_<delivery>.txt` with three columns: file, lines, read state. I tick each as I read it. Before the reply the file must show no row "on the PC, not read". The sentence "not read; the ruling does not depend on it" is forbidden: I cannot know that without reading. Twice in one evening (CL604 at 19:44, CL620 at 20:21) I released or ruled while listing files on the PC as unread (three review records and nine tool files; then six builder versions, two scripts and a library). The user had stated the rule four times the night before.
- **Reading is not checking.** Having a line on screen does not mean my sentence was held against it. For CL620 the real deploy output was printed in the delivery I read in full, and I still wrote a different expectation. Every sentence of mine that states what a script prints, counts or refuses is checked by the claims check in `executor-dispatch-writing` section 10a, not by memory of the read.
- **A stand-in builder is compared with the real producer.** When a check was rehearsed on a hand-built tree or record, I open the real script that will produce the real input (for a log: the master that writes it; for an output: the tool that prints it) and compare step names, line formats and file names with the builder. On 2026-11-23 I accepted a 25/0 rehearsal of a fetch check without opening the builder or the real master; when I did, they matched, but I had released first.
- **After any error of mine reaches the user, the same reply does the owed work**, not only the apology: finish the unread files, rerun the checks, and say what changed or that nothing changed.

## 3 Device bridge

- Recursive `find` or `grep -r` at the T5 root times out at 120 s. Name the subdirectory and add `timeout`.
- A SHA list whose entries are absolute Windows paths, or relative to a subfolder, must be checked from the right base (strip the `D:/...task-5/` prefix, or `cd` into the folder the list was written from). A first pass that reports every line as failed is a base-path problem until shown otherwise.
- **One FAILED line on a log file is checked as append-only growth before it is called an edit.** Compare the list's mtime with the file's mtime, then hash growing prefixes (`for n in ...; do head -n $n F | sha256sum; done`). If one prefix equals the listed digest, the file only grew after the list was made: record it as a known defect, not as an edited delivery. If no prefix matches, the file was changed in place and that is a violation under check discipline rule 6. On 2026-11-23 (CL471 report 01) `records/s22_alarm_handling.txt` failed `sha256sum -c`; its first 5 of 8 lines matched the listed digest, and lines 6-8 had been appended 15:47-16:04, after the list was written at 15:46.
- **Digest lists for files that keep growing name the line count.** A full-file digest of an append-only log (alarm handling, watcher log, ledger copies) fails as soon as the file grows. When I write a dispatch that asks for a digest list, I require such files to be listed as `sha256 of the first N lines` plus N, or left out with a note. A delivery that lists them by full-file digest gets a known-defect line, not a revision.
- To see whether a dispatch reached a session, look for its SHA prefix or a new check folder named after it in that session's task folder. Absence is "no trace yet", not "not sent".
- After every commit, recompute the SHA on the device. Re-commit to the same path with `force`.
- The device shell cannot delete by default.
- Read CRLF scripts through `tr -d '\r'`.
- Large JSON: stage it with `device_stage_files` and compute in the container.
- A large Google Doc comes back as a saved file; parse its `fileContent` field with a script.

## 4 Bookkeeping

- A ledger entry after every gate. A journal section before a compaction or at the end of a working block.
- Journal sections from 120 onward are list items: one line with the section number, date and time range (UTC+08:00); then bullets; one bullet for my errors in the period and one for next steps, with the same labels as sections 120–126; then an empty item. New sections follow that format.
- Open items are carried forward in every status list until they are closed. Four items once dropped out of the daily list and were found days later.
- Times come from the clock, never from estimation. This includes the time on a ledger entry. Read the clock immediately before the write, not at the start of the turn: on 11-23 a ledger line carried a time one minute ahead of the clock and had to be corrected.
- When I describe my own method (what I read, how far back, how many), the description is checked like any other fact.
- **Before saying a file is not available locally, look for it by its bound SHA in the named task folders.** On 11-22 I told the user the externally bound modules were "not on this machine" and that I "could not read" one script; all eighteen files were on the PC with matching digests, and reading them closed two open evidence rows.
- **A bundle digest can settle a per-file question.** Where a tool hashes its whole package into every header (`tools_sha256`), recompute it over the bound files and compare with the value recorded at the time. On 11-23 this showed that the scoring code used historically for all three seeds was byte-identical to the bound files, after the config and I had both recorded the attestation as unobtainable.
- **"Not found" names where I looked.** I wrote that a table for one seed was missing after checking one report; it was in another report of the same line.
- **When the user limits the gate to a list of things to read, the reply lists what was read in full, what was read in part with line ranges, and what was not read.** He does not rule on a partial reading. A long report that is mostly transcribed tables may be read in its prose and the tables that bear on the decision, with the unread line ranges stated.
- **A ruling of mine that an executor is already acting on is re-read against its delivery before I draft the next one.** On 11-23 I wrote a withdrawal from a screenshot, the executor delivered a stop report minutes later, and the withdrawal had to be replaced before it was sent. The unsent file is named as void in its replacement. The same day (CL286, 14:3x) I drafted cl579b to correct CL579a while Codex was already implementing CL579a; its delivery made the draft void. When a delivery arrives on a line, the first step is to check whether any draft of mine on that line was written before it, and to mark such drafts void.
- Delivered or sent files are never edited. A correction is a new file that names what it replaces.
- My own errors go into the gate record and the journal in plain words.
- **The "not checked" list may hold only what cannot be reached from this PC, except files closed by role under research-core §4, which every reply lists.** Before the reply is written, go through every line I am about to put under "not checked" and ask: is the file on the PC? If yes, open it now. A line such as "raw outputs not opened", "the other 24 files' contents", "the agents' raw answers", "the rest of that script" is a list of work not done, and the user does not rule on it. On 2026-11-23 he had to order the reading four times in one night (01:33, 01:49, 01:57, 02:03); each time the reading changed the ruling: a dependency sentence in a sent ruling was false (the generated release script was the old one with new names, so the approved second attempt had no script); an order to end a process rested on an alarm feature the running alarm did not have; "unknown whether the constructor opens data" was answered by 47 lines of a module that was on the PC; a leaning I had given him rested on one addendum line when the operative sentence was in the reader spec.
- **An executor's or agent's raw record is read before I summarise it.** Two review records I had not opened listed more than twenty failure paths; I had told the user there were three.
- **A ruling of mine that overrules the executor's proposal gets its reason checked against the code first.** When my reason is a property of a running program ("the alarm judges by freshness"), I read that program before the ruling goes out. On 2026-11-23 the executor's proposal (leave the old watcher) was right and my order was withdrawn an hour later.
- **Findings from a long read are written to a file as I go**, so that a context compaction does not lose them, and the reply lists what was read in full, what in part with line ranges, and what was not read and why it could not be.
- **Reading order for a delivery that contains a stop, a design and draft scripts** (fixed on 2026-11-23 after a ruling written from the report body alone was refused by the user and then found wrong in two of three sections):
  1. the report in full, including the index and the raw tool-call section (parse the tool calls by script and scan for destructive commands rather than skipping them);
  2. the design in full;
  3. every draft script, the failing one first and whole, then each script that consumes its output;
  4. the raw outputs of every earlier result the ruling will lean on, recounted with my own script;
  5. the production code the drafts wrap, along the call path they patch;
  6. only then the ruling.
  "Adopted, pending acceptance" may stand for one ruling at most. If the next ruling on the same line arrives and the raw outputs are still unopened, they are opened before anything else.
- **For each accepted test result, record which code it ran.** Result files usually carry the digest of the source they imported; read it. A pass obtained on revision N is evidence for revision N+1 only for the statements shown identical, and the gate table says so in the row.
- **Before the reply is written, run the "already answered" check on every item I am about to raise with the user** (see `executor-dispatch-writing`, section 4, the dossier steps). Two items raised on 2026-11-23 after a complete code read were both already settled in my own files; the code read had been complete and the record read had not been done at all. Reading the code of a line and reading the history of a line are two separate obligations.
- **After a compaction the summary carries rulings only in outline.** The exact words of a user ruling, the risk sentence he ruled on, and alternatives I already rejected are in the ledger, the `RULINGS_*` files and my reading records, not in my memory of the session. Consult them before describing anything as open.
- **When the user refuses a ruling and sends me back to read, the next reply opens with what the reading changed**, lists the errors in plain words, and replaces any unsent or just-sent dispatch that carried the wrong statement with a new file that names what it replaces and says which sections are unchanged, so an executor already acting on the old one knows what still holds.

## 5 Reply

- Conclusion first; then what I verified, what I could not and why; then decisions.
- One list of what to send. Each path and SHA in one code block. Each session named by the file it last delivered.
- Nothing he is waiting on is left as "I will do it next".

## 6 Session names

The user names a session by the file it last delivered; see the line's latest gate record.
The user identifies a session by the file it last delivered. Common mapping: the CL298 session does CL436 (WOMD reader); the CL462 session does CL471 (Wayformer training); the CL474/CL488 session does CL490; CL308 and CL447 keep their names. The mapping changes; go by what the user pastes.