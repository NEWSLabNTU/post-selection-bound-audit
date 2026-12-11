# Release · CL436 item B on 241 and owner rulings on r3
Tier 2 - A detached process reads three prediction ledgers on a shared host. Preserve the original attempt and its evidence if it stops.
Action: launch count_tie_exposure.py [C01]
For CL298. Owner authorization in this chat covers the reviewed executable, three original label-free ledgers and the narrow continuation below. Review under CL635, research-core and commit gate v5. This release succeeds the local-only preparation stage for item B. [C01][C02][C03][N01]

## Scope and evidence

Verify this file against the adjacent CLAIMS_RELEASE_B_241_AND_R3_RULINGS_2.txt (final PASS and same filled digest). Check the local source against C01 and review the completed local acceptance plan and fixture evidence in the delivery. Retain those tests. At step 0 report a file-backed contradiction. On 241 use the existing logged SSH route, first command nvidia-smi. Verify interpreter availability, intended mount and fresh task-owned output. Transfer the exact script into the named install location without overwriting a different copy. Reuse an identical copy. Keep CL417 and MTR jobs untouched. [C02] Run CPU-only with ordinary-class lowest I/O priority. [C01][C02][C04][C05]

Under formal_v1 the common directory is traversed by descriptor to reach just the three named seed directories. Do not list it. For each seed read the pinned INDEX, HEADER, ACTION_IDENTITIES and index-named NPZ leaves. All restrictions on labels, scenario/cache sources, annotations, CL308 partitions, access logs, sealed files and CL871 §1 continue. No access-log entry for this label-free task. [C01][C04][C05]

## First attempt

On 241 set the shell variable PIN to the approved SHA-256 printed in claim C01 below. The following is the invocation after installing the file and performing step 1. Start once. On reconnect inspect the original PID, administrative files and exit state before any decision. A parent shell exit or dropped connection does not establish worker exit. [C01][C02][C05]

```bash
(
  set -eu
  : "${PIN:?set to approved C01 digest}"
  job=/home/thsxw/cl436_womd_reader/cl871_b
  script="$job/count_tie_exposure.py"
  py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
  run="$job/attempt_01"
  test -x "$py"
  printf '%s  %s\n' "$PIN" "$script" | sha256sum -c -
  umask 077
  mkdir "$run"
  setsid nohup bash -c '
    run=$1; py=$2; script=$3
    export CUDA_VISIBLE_DEVICES=""
    for seed in 20261006 20261007 20261008; do
      nice -n 19 ionice -c2 -n7 "$py" -B "$script" --seed "$seed" >"$run/$seed.stdout" 2>"$run/$seed.stderr"
      rc=$?
      printf "%s\n" "$rc" >"$run/$seed.exit" || exit 1
      if [ "$rc" -ne 0 ]; then
        printf "%s\n" "$rc" >"$run/controller.exit"
        exit "$rc"
      fi
    done
    printf "0\n" >"$run/controller.exit"
  ' b-count "$run" "$py" "$script" </dev/null >"$run/controller.stdout" 2>"$run/controller.stderr" &
  printf '%s\n' "$!" >"$run/launch.pid"
)
```

Retain launch identity and verify first progress on the same job. On exit reconcile all three per-seed exit codes, aggregate JSON outputs and completion receipts, including authenticated metadata, validated windows/actions and shard coverage, against the manifest. Preserve the initial error and partial products on interruption. Keep per_window.csv and all ledger data on 241 [C05]. Return the four totals per seed and administrative evidence. A zero count is a measured result [C01] only with complete coverage. Complete all three B counts on normal exits, including after a positive count. Report any exposed window to the owner before a decision on A. [C01][C03][C04][C05]

## Narrow continuation

On any seed failure stop and report first, preserving the original attempt, failure receipt if written, stderr and exit evidence. When a path or environment cause is positively identified and can be resolved within the approved data and code scope, CL298 may prepare a separately named script copy changing just the output-directory constant to the next attempt number. Preserve every other byte and the old copy. Send this reviewer the original failure evidence, exact one-line diff and new digest before relaunch. After this reviewer verifies the byte difference, rebinds the copy and confirms the fresh output and continuation command, continue from the failed seed through the remaining seeds; credit completed seeds with matching receipts. This case requires no further owner ruling. Unknown cause, changed input path/pin, changed counting semantics, wider access or any other executable difference goes back to review. No SSH disconnection alone triggers this permission. [C01][C02][N01]

## Owner rulings for subsequent work

- D. Adopt r3's clean pre-access refusal boundary and conservative mid-run stop rule. Before the first real lookup and first state write, a documented clean refusal preserves the access. Preserve the external refusal receipt. After the first seed has read, a later seed refusal stops the formal run. If D is implemented, rebuild before rehearsal A. [C03][N01]
- F. Adopt r3: retain evidence after an external joint termination; no restart in place or on a byte copy under current rules. The narrow B continuation above applies to the label-free counter alone. [C02][C03][N01]
- CL176. Inspect exposed pairs and distinct exposed windows. With all three complete and zero exposed windows retain the current positive-tie stop and accept the unmeasured residual risk of equal ADE for different trajectories. Any exposure goes to the owner before A or consideration of a prospective amendment. [C03][N01]
- Path existence. Adopt option B (乙). Before formal access, amend the spec to permit logged existence checks solely on paths named in the signed release. Have the executor trace the actual dataset constructor before deciding its placement. The constructor has no blanket exemption. This B job does not implement that amendment or inspect those paths. [C03][N01]
- A. Adopt the r3 per-scene amplitude drawn uniformly over 0.5–1.5 m/s, giving 1.5–4.5 m after three seconds. Fix the r3 generation rule before producing synthetic inputs. This is a rehearsal setting. Rehearsal A and formal access retain their separate release decisions. [C03][N01]

```access
CHECK | pc | T5\cl871_handoff_autobot_womd_access_review\RELEASE_B_241_AND_R3_RULINGS.md
CHECK | pc | T5\cl871_handoff_autobot_womd_access_review\CLAIMS_RELEASE_B_241_AND_R3_RULINGS_2.txt
READ | pc | T5\cl436_womd_reader_implementation\s12\records\cl871_b
RUN | 241 | T5\cl436_womd_reader_implementation\s12\records\cl871_b\count_tie_exposure.py
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1 # common directory descriptor for literal child traversal alone; no listing or discretionary reads
NOWRITE | 241 | /mnt/evo/thsxw/womd_eval/formal_v1 # counter lines 189–216 write to the separate attempt root
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008
WRITE | 241 | /home/thsxw/cl436_womd_reader/cl871_b
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache
```

```claims
C01 | exec | cl436_womd_reader_implementation/s12/records/cl871_b/count_tie_exposure.py | 8b3354a40875589c37403d31f643de54a295f5ad3feb5b53d26cd48ab4d0c936
C02 | sha | cl874_keyan2_gate_autobot_womd_r3_b_script/GATE_CL874_AUTOBOT_WOMD_R3_AND_B_SCRIPT.md | 1c643576f75e5b5ead1a445816d0899e50a1dac30325bca983a5c4340e045159
C03 | sha | cl871_handoff_autobot_womd_access_review/DISCUSSION_AND_DESIGN_r3.md | a424340b9cd199a001e7057d57003b5c2bd65bf1ffade1620d565846fc5bbfbb
C04 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/DELIVERY_CL436_ITEM_B.md | 389d108e9e6aaa6a6af0c02292f47e278d3f55442387751c6832c61b3bc545a9
C05 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/PATH_MANIFEST.md | 11ead443d3547276ec67eadb23759decc7a5aa241c60102959d775a6e64a2e66
N01 | nocode | Explicit owner rulings and approval in the current chat. No authorization for formal scoring or access.
```
