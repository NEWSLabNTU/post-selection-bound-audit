# Will the serial driver accept seed 06 as complete and start 07? Read-only check, 2026-12-07 19:47 +0800

Recorded 2026-12-07 19:47 +0800 (clock read 19:47:20 in the preceding call). Asked by the user at 19:4x
(USER_INSTRUCTION_20261207_1944_S07_S08_MANUAL.md, item 2). Read only; nothing on 241 changed.

Verdict: on the files present at 19:46:59, `complete_chain` (run_three_seeds_nas.py :57-84, recovery16 copy sha 1945c760,
the driver now running as pid 322219) passes for epochs 1 to 38. Nothing seen predicts a failure at epoch 40, so no
manual 07 launch command was prepared (the user asked for one only if the check would fail).

## 1 How the entry writes the end of a resumed seed

Local copies equal the digests bound in the a0016 config (observed/6252/MTR_WOMD_S20261006_NAS.json):
train_entry.py 2330bcf6 (formal_training_241_20261202/evo_preparation/gpu1_queue_20261204/candidates/entry_evo),
lineage_check.py 0143da89 (same folder), entry_checkpoint.py c5ce221f (.../nas_switch_20261205/observed).

- The completed-epoch count starts at the resume origin's epoch, not at 0: entry_checkpoint.py:215
  `self.completed = origin['epoch'] if origin else 0`; each publish sets it to the new epoch (:288, :321) and appends to
  saved_epochs (:319). For a0016: starts at 35, then 36, 37, ...
- terminal_state (train_entry.py:768-780): expected saved epochs = start_epoch+1 .. completed = [36..40];
  last_complete epoch must be 40; completed == target gives `finished`.
- _formal_end (train_entry.py:783-802) writes run_end_record.json with terminal_state, target_epochs (= max_epochs, :703;
  40 in the a0016 config), start_epoch 35, completed_epochs 40, last_complete_checkpoint, run_identity = root_id =
  values['run_identity'] (:557). Anything other than finished or controlled_stopped raises EarlyReturn instead, so
  no record is written and the child exits non-zero.
- The driver's end test (:65-67) asks for terminal_state finished, target_epochs 40, completed_epochs 40 and
  run_identity equal to the config's: all four are what the entry writes for a0016 if epochs 39 and 40 publish.
- At every publish the entry itself already runs check_structure, main_chain and check_running_prefix over the parent
  rows plus its own lineage (entry_checkpoint.py:326-334), the same functions complete_chain uses (:75).

## 2 Replay of complete_chain on a0016's real files (#6314, script replay_complete_chain_a0016.sh ca6cba01)

Same interpreter and import as the driver (/usr/bin/python3 -I -S -B; lineage_check from evo_nas_cuda_recovery16/entry_evo,
sha 0143da89 on 241). Leaf = a0016's last checkpoint row, because run_end_record.json does not exist yet.
Output stdout sha fbf52e76.

- Config on 241 sha efdd98f8 (= the bound one); max_epochs 40; one native run (c48603ed…), as :60-62 require; no
  run_end_record yet.
- load_bound_roots over the 13 bound parents a0003…a0015 plus a0016: no exception (every bound lineage digest
  matched, including the zero-step roots a0006, a0007, a0014, a0015); problems [].
- check_structure and check_running_prefix: [].
- main_chain from the epoch-38 leaf (sha 41c0c474, step 72238): epochs 1..38 with no gap. By root: a0003 [1], a0004 [2],
  a0005 [3], a0008 [4-16], a0009 [17-21], a0010 [22-25], a0011 [26-27], a0012 [28-30], a0013 [31-35], a0016 [36-38].
- NAS replicas (:78-82): all 38 chain epochs have both `<name>.replica` and `<name>.replica.tensor_digests.json` in
  /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/20261006; the mount is up.

## 3 What can still stop 07 from starting (not established)

- Epochs 39 and 40 must publish normally. The entry writes the replica (entry_checkpoint.py:308) before the lineage row
  (:314); I did not read mtr_runtime.publish_replica to confirm it also writes the .tensor_digests.json file. If that
  file is late, the driver waits in 300 s steps (:145-155) without limit rather than failing.
- A NAS mount error (OSError) also makes the driver wait in 300 s steps.
- After complete_chain, the driver waits for GPU1 to have 22528 MiB free (:114), checking every 60 s without limit.
- Any other mismatch raises, writes serial_exit exit 1 and leaves 07 unstarted.
