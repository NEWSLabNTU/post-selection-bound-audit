Step 0 report for RELEASE_CL886_A_ON_241_b.md. I read the files only. Nothing was executed, and I contacted no server.

**What matches.** All six SHA claims C01–C06 match the local bytes. C07 is at observe_241.py:90 and C08 at dev34 environment.py:65; dev35's environment.py has the same digest. The dev35 member manifest is 09dfa22b…, which matches launch_a.py:21. The frozen-kernel digests in a_exec_common.py:21-22 match the dev35 members. The 12 GiB core limit is real (cl298_core.py:36,64; GiB conversion at :56).

**BLOCKING**

1. "Occupancy … recorded as unknown and do not hold the run" (§2 step 2) cannot work with the pinned launcher (C01). launch_a.py calls observe(site) itself and requires 'pass' before acceptance, before the comparator and before every phase (launch_a.py:148-152, 177, 183, 193). It also requires the earlier site receipt to have status 'pass' (launch_a.py:128-130). The observer adds any 'unknown' state or null reservation to `unresolved` and then returns 'hold' (observe_241.py:58-65, 89). So with unknown occupancy the run holds at 'accept'. The only alternatives are to falsify `inactive_confirmed`/0 or to change the tools, which leads to item 2. The coordinating session says it read the launcher in full (dispatch line 15), yet the dispatch's rule contradicts it.

2. "Issue the changed tool under a new file name" (step 4) cannot be followed together with "Action: launch launch_a.py [C01]" and its exec digest:
   - Tools are imported by fixed module name (launch_a.py:13-15, prepare_a.py:5) and run from fixed relative paths (a_exec_common.py:145-153).
   - The release binding must contain `launch_checker == ref(TOOLS/'exec/launch_a.py')` (launch_a.py:121).
   - A renamed tool is therefore never called, unless launch_a.py is also changed, and then C01 no longer holds.

3. "Use a fresh attempt directory for each attempt" (step 3) conflicts with the hard-coded task root:
   - TASK is the constant /mnt/evo/thsxw/cl436_a_dev35 (a_exec_common.py:11, observe_241.py:14).
   - path() confines every path to TASK (a_exec_common.py:35-40).
   - The config must say `task_root == TASK` and `run_root == TASK/run` (prepare_a.py:63-64). The adapter path is pinned to TASK (launch_a.py:117).
   - ADMISSION.jsonl is opened 'x' and run/audit/accept must not exist (launch_a.py:144, 256).
   - Result: a second attempt needs a re-staged release and edited tools, and that again leads to item 2. The `cl436_a_dev35*` write grant does not solve this.

4. Access grant on the PC: "READ | pc | …\cl885_candidate_and_A" covers only 8 of the 20 transfer sources. TRANSFER_MAP_r3.json takes 12 tools from cl875_a_prep, cl875_a_prep_r2, cl875_a_prep_r3 and s12/preaccess. dev34.tar and its manifest are in cl875_a_prep/candidate (material r2:16-17, 194-195). None of these is granted.

5. Source-plan inputs are neither provided nor authorized. The material needs the cache WINDOWS.jsonl, the stage0 and exclusions leaves, formal_root, and identity paths "from the matching producer receipts or a separately released, named-leaf inventory" (r2:95). It also needs protected_roots and label_free_roots. The 241 READ grant lists only the three ledger roots and unitraj_av2_v1, and §3 line 34 forbids reading "anything else under the WOMD evaluation tree". No bound file gives those paths: a search of the packet and r2 found only the three ledgers. The B release that might hold them (r2 C09, cl871 RELEASE_B_241_AND_R3_RULINGS.md) is not bound.

**MINOR**

6. Step 2's rule (24 GiB available, 70 GB free after staging) is not what the tools enforce. They check MemAvailable minus reservations minus the A RAM budget, and free disk minus reservations, budget, pending bytes and 70e9 (observe_241.py:86-89). The dispatch gives no A budget. The tools also require budget ≥4e9 RAM / ≥2e9 disk (launch_a.py:178), with site budget equal to config budget (:128). The dispatch also leaves rss_sample_interval_seconds (:134-135) and search_path unset.

7. C03 (the r2 material) still lists the old comparator 99998f… and tools manifest 59e5… (r2:18, 23). TRANSFER_MAP.json (r2) still points to those old bytes. The r3b correction replaces them with dev34_comparator_r3.py and TOOLS_SHA256SUMS_r3 (r3b:40-45). The dispatch binds r3b but never says that r3b replaces those rows. If the r2 map were used, verify_tools would stop the run.

8. "prior_claim false backed by the owner's scope registry" (r2:131): the dispatch provides no such registry.

9. "lowest I/O class": the material uses `ionice -c2 -n7` (r2:138). The idle class (-c3) is the literal lowest. This needs one decision.

10. r5:103 asks for a checker path and SHA per property, plus a recorded plan digest, before the first execution. The dispatch drops the pre-run reviewer and does not assign this to the operator.

11. The stop rule "existing output differs from dev34" should be read with r5:121's exceptions (authorized G additions, the ARM_GAINS key, derived administrative identities). Otherwise manifest digests that legitimately change would trigger it.

12. On a re-invocation in the same TASK, the 'x' open of ADMISSION.jsonl happens outside the try block (launch_a.py:255-256). It ends in a raw FileExistsError with no 'held' record.

**Could not check**

- Files on the server: interpreter path and symlinks, the ledger contents, cache/stage0 locations, host free RAM and disk, swap, and CL417/MTR PIDs.
- Tools that are not present locally: a_control.py, extract_a_s0.py, build_a_release.py, check_a_*.py, import_walk.py, a_output_review.py, s1_prepare_check_r2.py, generate_a_inputs.py. Only their digests appear in the manifest. Not having them, I cannot confirm consume_refusal, inspect_root, memory_summary, or the census 5867/5858/9.
- dev34.tar and its manifest, so the dev34 pins in launch_a.py:18-20 are unverified.
- The cl871 B release and the CL877/CL879/CL884 rulings.
- That the owner actually gave the 12-04 18:09 ruling the dispatch relays (N01).
- r5 itself: the signature candidate cannot tell me whether it was actually signed.
