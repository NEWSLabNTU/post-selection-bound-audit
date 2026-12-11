# Rehearsal r1 (zero case) failed on 241 on my render tool's defect (record, 2026-12-07 21:2x)

- Call #6333, 21:25:31 local, stage_s07_rh_zero_r1.sh (request_sha256 95584754…91f8 = the rendered file), rc 1.
- Health part ran: GPU1 25749 MiB used / 6401 free / 100 %; df /home 2215800844288 B free; HEALTH line printed.
- The stage created control dir /home/thsxw/mtr_formal_241/nas_s07_rh_zero_r1 and wrote the two embedded files into it,
  then the prepare stopped at its line 25: `NameError: name 'null' is not defined`. make_s0708_recovery.py r1 wrote the
  facts into Python source as JSON text (null / true). Nothing else was created: the package dir
  evo_nas_s07_rh_zero_r1 is made later in the prepare (after the FACTS line), and no runs/ directory is touched.
- Leftover on 241: nas_s07_rh_zero_r1/ with prepare_s07_rh_zero_r1.py and run_seeds_s07_rh_zero_r1.py (rehearsal,
  never launched). Left in place; nothing deleted.
- The same defect is in every r1 render (s07_rh_zero_r1, s07_rh_adv_r1): neither is used again.
- Local checks could not see it: CHECK 1 compiles the prepare (a NameError is raised only when the line runs).
- Fix (own tool defect, fixed and rerun per the standing practice): make_s0708_recovery_r2.py writes
  `FACTS = json.loads(<repr of the JSON text>)` and, at render time, executes that line and asserts it equals the facts.
  New rehearsal facts facts_s07_rh_zero_r2.json / facts_s07_rh_adv_r2.json (tags *_r2, work f7z2 / f7a2); rendered
  folders s07_rh_zero_r2 and s07_rh_adv_r2, CHECK_RENDER_3 PASS 3/3 each.
- Also seen at 21:25:34: GPU1 compute apps 3177161 (07 child, 20786 MiB) and 3178547 (4928 MiB, owner not read).
  GPU0: 483287 (8576 MiB), 2383974 (3914 MiB). vmstat: us 19–30, wa 6–8, bi up to 79656 blocks/s; load 7.6.
