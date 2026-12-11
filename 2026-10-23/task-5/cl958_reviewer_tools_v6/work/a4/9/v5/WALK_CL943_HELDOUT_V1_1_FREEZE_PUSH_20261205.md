# WALK CL943 · freeze and timestamp push of nuPlan held-out round-2 registration v1.1

Tier 3 - a freeze of a registration and a push to the public registration repository are not returned; a wrong byte is corrected by a later file that names it, never by rewriting.
Action: none
Written 2026-12-05 01:24 by the coordinating session 科研（2）. This walk covers the freeze step (already done on the owner's ruling) and the push script that an executor will run. It does not cover step 7b or the held-out read, which run under this registration later and need their own walk. [N01]

## 1 Freeze step (done)

| Step | Inputs | State left | Can fail here | If it fails | Exercised by |
|---|---|---|---|---|---|
| The build script [C01] reads the two candidates, asserts their digests and the v1.0 digest, writes two frozen files, refuses to overwrite | Candidates r11 and version page r8 as checked by the cross-family final review; v1.0 frozen file | Two new files in the freeze folder; nothing else | A digest assertion; an existing output | Nothing written or one file written; rerun under a new folder | Run once on the PC; the script's own assertions passed and a byte comparison of each frozen file from its line 6 against the candidate from line 2 was equal |
| The staging script [C02] copies thirteen files into a staging folder and writes the digest list | Twelve files by fixed digest plus the ruling record and the README | The staging folder | A digest assertion; an existing staging folder | Nothing pushed; rebuild under a new name | Run once on the PC; thirteen rows, digest of the list recorded in the push script |

## 2 Push script [C03], in its real order

The script body is the one that ran for the WOMD addendum 05 push on 2026-12-04, with these differences: the folder name, the start commit, the digest of the list, the row count, two frozen digests in place of one, the commit message, the report name [C04]. [N01]

| Step | Inputs | State left | Can fail here | If it fails | Exercised by |
|---|---|---|---|---|---|
| Check the staging tree against its list, row count and the two frozen digests | Staging folder | None | Any digest or count mismatch | Stops before anything changes | This exact function on this staging folder, run by the coordinator without git; the same code in the 12-04 push |
| Check git settings, clean repository, destination absent, head equals the start commit | Local repository | None | Any of the four | Stops before anything changes | The check-only run the executor makes first; the same code in the 12-04 push |
| Fetch; remote head equals the start commit | Network, credentials | Remote refs updated | Another push landed first; no network | Stops before copying | The 12-04 push; not exercised for this start commit until the real run |
| Copy the staging folder into the repository; check the copy | Staging folder | New folder in the working tree | Disk error | Stops with an untracked folder left; needs the owner's word before any cleanup | The 12-04 push |
| Stage; the staged set is thirteen files plus the list, all added, all under the new folder | Working tree | Index changed | Line-ending conversion or an unexpected file | Stops with a staged index; no commit yet | The 12-04 push with eight files; the count is a constant here |
| Commit with the fixed message | Index | One local commit | Missing identity (checked earlier) | Stops; no push | The 12-04 push |
| Push | Network, credentials | Remote head moves; this is the spend | Refused, or asks for a login | A local commit exists that is not on the remote; the script does not retry; the owner decides | The 12-04 push |
| Fetch again; remote head equals the new commit | Network | None | Mismatch | Pushed already; report | The 12-04 push |
| Fresh clone into a new folder; check the tree in the clone | Network | A verification clone | The folder exists; clone fails; digest differs | Pushed already; the byte check is not done; report | The 12-04 push |
| Write the report | Log lines | Report file | Disk error | Printed output remains | The 12-04 push |

## 3 Waits, shared resources, attempts

No wait loops. The shared resource is the remote repository: another push between the fetch and the push is refused by git and stops the script. The script is one attempt; after a stop it is not rerun without the owner's word, because a second run may meet a destination folder that already exists. [N01]

## 4 Not exercised

The steps from the fetch on have not run for this start commit and this folder. They are the same statements that ran on 2026-12-04; the constants that differ are checked by the check-only run and by the staged-set count. Nothing after the push can lose the timestamp. [N01]

```claims
C01 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\build_cl943.py | 2b55b38fbfcecf68bb6ae16c4e10d0743175234340638502fd8c520c30aad596
C02 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\stage_cl943.py | b49fab1ed35bf7d8a5dab37c46a7dce5f7b4bf3cd1cef7aa9b540f225078233f
C03 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\push_cl943.py | 10b75b1ba46eb8b6a0a185f60f03eac473d3f2d417a6f9517e140e7a4545aee7
C04 | sha | T5\cl909_keyan2_womd_addendum05_freeze\push_cl909.py | 329ed2a7a190c3770a980647e327ebcc4bedd75f9ccea871dd3e679d10b86ff7
N01 | nocode | A walk of two build steps already run and of a push script; statements about the script are read from its text, bound by C03
```
