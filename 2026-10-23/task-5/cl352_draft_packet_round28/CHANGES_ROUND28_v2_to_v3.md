# Changes: Round 28 v2 to v3

Exactly the three edits specified in the dispatch were applied. Line numbers are unchanged between v2 and v3. All other bytes are unchanged.

| Edit | Line (v2 and v3) | Old text | New text |
|---|---:|---|---|
| 1 | 35 | It omits the three five-number distributions and the `absdJ0` median. | It omits the three five-number distributions and the `absdJ0` median. For nonempty `rho_D` support, the report also gives the valid window and day counts, a nominal 98.75% band of the same type as in Table 3 when usable, and the reasons when it is unavailable; it separately reports the number of excluded replaceable windows. Empty support gives a null point and band with a no-eligible-windows reason. The all-window `absdJ0` mean likewise has a band or the reasons for its absence, with window and day counts. The report also includes the replaceable-window Spearman correlation of headroom and the same-action count, its support and its proportion. These summaries give no mapping from a window identifier to its value, and the two directional non-abstention counts are not separate fields in the success report. |
| 2 | 41 | provided the outgoing object’s anchor distance is also valid. | provided the outgoing object’s anchor distance is also valid. Distances and validity flags come from the unchanged original cache; exact distance ties use candidate ledger order. |
| 3 | 71 | Identify which statistics, counts and identifiers each reader actually sees. | Identify which of the described statistics, their counts and associated identifiers each reader actually sees. |
