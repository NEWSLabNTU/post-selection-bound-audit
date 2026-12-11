# User reports seed 06 stopped (2026-12-07 10:09 +0800)

Follows EVENT_20261207_1007_THIS_PC_STILL_TIMEOUT.md (not changed). User 10:0x, verbatim: "我在实验室面板看到已经停了".

- Source: the user's view of the lab panel; not observed by me. Stop time, cause and last completed epoch not known.
- This PC still cannot reach 241 (last #6225 at 10:06:40, port 22 timeout), so no probe, no resume yet.
- What decides the resume path once a probe is possible (facts13_from_probe.py checks):
  - stop cause: the tool requires one run_failed of type AcceleratorError with the launch-timeout message; a power
    loss, reboot or network-side kill would fail that check and needs a look before resuming;
  - completed epoch: the tool requires completed epoch > 30 (a0013 started epoch 31 at 03:51). If a0013 stopped
    inside epoch 31, the latest published checkpoint is still a0012's epoch 30 (step 57030, sha eded0fea...), and
    RUNBOOK_A0014.md step 2 says stop and ask; the generic generators assume a new checkpoint.
- Note: the timeouts began 04:26, about 35 min into epoch 31 at ~60 min per epoch; if the stop happened then, no
  epoch-31 checkpoint exists. Not established.
