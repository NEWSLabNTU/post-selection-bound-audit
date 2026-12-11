
## 6 One more fault of my own tool, in delivering this note

The first finishing run (`G\finish_cl587q.sh`) stopped on its own guard, as it should: the rule-12 scan v10 listed 24 writes to "delivered" names (first output `G\records\finish_cl587q\scan.txt`). Scan v10 counts every file under `checks\20261123_cl574` as delivered, since the CL574 manifest lists them. Its window began at the Write of `finish_cl574.sh` (13:44:50). The 24 writes are my edits of the CL574 report parts and finishing script between 13:56:35 and 14:08:36, before that delivery's manifest was written (14:09:45). Diagnostic, raw values: `G\records\finish_cl587q\diag_delivered_name.txt`. No flagged write lies after 14:09:45. The note and manifest of the first run were never written.

Fix, in a new file: `G\finish_cl587q_r2.sh` starts the window at the Write of my first file after the CL574 delivery (the memory note `cl417-cl574-presend-query-done.md`, about 14:10). The CL574 scan's own window ended at that delivery's finishing command (14:09:07), so nothing falls between the two. Same guard, same scan v10; run once. The first run's records stay.
