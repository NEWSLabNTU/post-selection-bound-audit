# Addendum 01 to RUNBOOK_A0014.md (2026-12-07 10:17 +0800)

RUNBOOK_A0014.md is not changed. Context: 241 unreachable by SSH from 04:26 (this PC, #6216-#6225) and, per the user
at 10:1x, also from the user's side ("只看到面板，SSH无法连上"); the user saw on the lab panel that 06 had stopped.

1. Step 1 uses `night_watch_20261207/probe_a0013_exit_readback_r2.sh` (sha 83ea3555ca83521b193593c15988fd03dfbe31c1dae3b6edec727530f47e1411)
   instead of probe_a0013_exit_readback.sh. It adds boot time, boot id, reboot/shutdown records, the NAS mount (10 s
   timeouts), all a0013 lineage rows and a listing of a0012's epoch-030/031 checkpoint files. End marker and the section
   titles that facts13_from_probe.py reads are unchanged (checked by reading; not exercised on real output).
2. Send it once, only after the user says SSH to 241 works again (no probing while it is down).
3. Then decide from its output:
   - CUDA launch timeout (run_failed AcceleratorError) and a0013 completed epoch >= 31: steps 2-11 of RUNBOOK_A0014.md.
   - a0013 stopped inside epoch 31 (no epoch-031 checkpoint): the latest published checkpoint is still a0012 epoch 30
     (step 57030, sha eded0fea...). The generators assume a new checkpoint, so recovery14 must be adapted (resume
     source stays a0012; failed attempt a0013). Build it, test it against recovery13, then resume per the user's
     standing rule "断了就从最新已发布检查点续为新尝试".
   - No run_failed record, or a boot after 03:51 (host or network outage): the prepare script's assertions (child exit
     code 1, AcceleratorError) do not hold. Basis "有证据的基础设施中断" exists in the attempt registration
     (recovery13/observed/6215/registration_s20261006_nas.json); evidence would be the boot/shutdown records. Write the
     adapted prepare from the real files, show the user what changed, then resume.
