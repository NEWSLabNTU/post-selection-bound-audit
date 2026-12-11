# Push 35 (2026-11-18, UTC+08:00): specification v1.0 of CL279

All times are local (UTC+08:00) on 2026-11-18.

- `cl279_womd_analysis_port/`: specification and task brief, written at about 13:55, for porting the correction and selection analyses of CL253 to the WOMD evaluation windows without reading WOMD evaluation truth. The port is validated by reproducing the delivered per-window results of CL253 on the nuPlan development set, and exercised on WOMD with a stand-in truth built from history only. Comparator arms, placebo analyses and the real truth reader are out of scope.
- The back-test reads nuPlan development truth once per seed for code validation only; this needs the user's consent, which had not been given at the time of this push.
- At the time of this push the specification has not been reviewed or sent to an executor and no code for it exists. WOMD evaluation truth has been read 0 times. The reviewer has not received or seen any result of CL259.
