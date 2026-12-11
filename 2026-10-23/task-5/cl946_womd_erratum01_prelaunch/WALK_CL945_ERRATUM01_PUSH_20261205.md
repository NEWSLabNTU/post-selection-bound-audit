# WALK CL945 · freeze and timestamp push of erratum 01 to WOMD addendum 05

Tier 3 - a push to the public registration repository is not returned; a wrong byte is corrected by a later file that names it.
Action: none
Written 2026-12-05 01:31 by the coordinating session 科研（2）. This walk lists what differs from the walk of the held-out v1.1 push [C01], whose script ran to the end on 2026-12-05 at 01:28 [C02]. [N01]

| Step | Inputs | State left | Can fail here | If it fails | Exercised by |
|---|---|---|---|---|---|
| Build script [C03]: writes the frozen erratum from draft r4, then the staging folder and its list | Draft r4 by digest; the ruling record; the README; one earlier check record by digest | One frozen file and a staging folder | A digest assertion; an existing output | Nothing pushed; rebuild under a new folder | Run once on the PC; assertions passed; the frozen file from its line 6 equals the draft from line 2, byte for byte |
| Push script [C04], pre-checks: tree, git settings, clean repository, destination absent | As in the earlier walk | None | As in the earlier walk | Stops before anything changes | The same statements ran in the v1.1 push; the tree check on this staging folder was run by the coordinator without git |
| Push script, start condition: the parent of the local head is the addendum 05 commit, and the folder added by the v1.1 push is present | Local repository | None | The repository is not at the v1.1 push commit | Stops before anything changes | New statements, not run before; the check-only run exercises them, and they precede every change |
| Push script, after fetch: the remote head equals the local head | Network | Remote refs updated | Another push landed first | Stops before copying | Same comparison as before, against the local head in place of a constant |
| Copy, stage (five files plus the list), commit, push, fetch and compare, fresh clone and tree check, report | As in the earlier walk | As in the earlier walk; the push is the spend | As in the earlier walk | As in the earlier walk | The same statements ran in the v1.1 push; the counts are constants here |

No wait loops. One attempt; after a stop the script is not rerun without the owner's word. The verification clone goes into a new folder beside this script. [N01]

```claims
C01 | sha | T5\cl942_heldout_v1_1_freeze_prelaunch\WALK_CL943_HELDOUT_V1_1_FREEZE_PUSH_20261205.md | b2472a90bdd4a4e04933823603a5d9413936f775a3b2488b72d30e883cb2d4da
C02 | line | T5\cl943_keyan2_heldout_v1_1_freeze\REPORT_CL943_PUSH.md | 5 | contains "commit 62b9fd8cc73f68fa5cbf9caf443a44bc2c66fee1 at 2026-12-05T01:28:17+08:00"
C03 | sha | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\build_cl945.py | 99f77b7ddeae04932c8a32962c47b2bb6cab0c4654ffb440d2eae58c01fb8b85
C04 | sha | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\push_cl945.py | 3629d7ae25393928931e77b4985dd2f75d47b8c415695df4e0f6fcd1fcc3f0e8
N01 | nocode | A walk of the differences of one push script from an earlier walked one; statements about the script are read from its text, bound by C04
```
