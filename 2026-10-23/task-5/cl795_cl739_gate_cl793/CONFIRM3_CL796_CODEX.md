REVISE

**CL793 dispositions**

1. **RESOLVED.** Watchdog absence after 60 s triggers a report and continued polling. The owner acts only after the separate 3600 s threshold. Annex r5b:33,40 and rebuttal r4:8,10 also distinguish a failed Popen from a child that exits after launch.
2. **PARTLY.** Annex r5b:38 eliminates the mixed process-age and marker origins. Its guarantees of no early termination and at most one poll interval of delay still fail in the cases below.
3. **RESOLVED.** WALK r7:13,16 classifies an interrupted MANIFEST publication from DONE.rc, including fit_incomplete for nonzero rc, consistent with driver_planted.py:383–386.

**Early termination.** Annex r5b:38,40 uses two server wall-clock readings (`date +%s`). Suppose S coincides with the start, the watchdog is absent, and the server clock steps forward 120 s after S. A poll at true elapsed 3540 s sees 3660 s. The owner can end a group that would finish at 3580 s.

**Late detection without a clock change.** Suppose the group and watchdog both hang with the watchdog process still present and no terminal mark. With 60 s polling, let S fall 59 s after the actual start. At true elapsed 3719 s, now − S is 3660 s. The next poll first satisfies (a) at 3779 s, 74 s beyond 3705. First observation and threshold polling each contribute delay (annex r5b:37–40; rebuttal r4:10).
