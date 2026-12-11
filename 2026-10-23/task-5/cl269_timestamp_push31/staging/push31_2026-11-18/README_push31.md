# Push 31 (2026-11-18, UTC+08:00): skeleton v0.3 of addendum 04 to the WOMD registration

All times are local (UTC+08:00) on 2026-11-18.

- Push 30 (commit a72557625a185ba361b272407233558f8ff93c53, 11:44:49) recorded skeleton v0.2.
- At 11:46 the user ruled on four open items; the text is in `cl265_womd_addendum04/RULINGS_2026-11-18_1146_addendum04_four_items.md`.
- Between 11:48 and 11:55 one outside model (Codex, fresh session) was asked about four design choices with a packet that did not state the authors' choices. The packet, the dispatch and the answer are not included; their hashes are in `HASHES_OF_FILES_NOT_INCLUDED.txt` (the packet quotes development-set results).
- Skeleton v0.3 was written at 11:57. Its opening section lists every change from v0.2. Two of them alter definitions:
  - the baseline of the selection endpoint W1 is now the correction fitted on the other evaluation folds, not the correction fitted on training records. This reverses an item the user had agreed to at 11:46 and awaits a new ruling; the skeleton says so.
  - the rule that will pick the comparator of endpoint W2 from the result of CL259 is now a single rule (the one-forward comparator with the largest three-system mean gain), replacing the three-case rule of v0.2.
- At the time of this push the reviewer has still not received or seen any result of CL259, and no report of it exists in the task folder. WOMD evaluation truth has been read 0 times and nothing has been scored.
- The skeleton is not a frozen registration and nothing may be run from it.
