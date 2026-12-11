# Answers to section 8 of CL610 r2 (CL417 initial weights)

**Bottom line.** CL602 cannot support the unqualified sentence, because M_X v2's starting memory is gone and no after-the-fact procedure measures it. It can support a slightly different sentence: the initial parameters were measured in relaunches that reproduce each formal run bit for bit over the first epoch. I would run CL602 with the additions in Q2. The user should then rule on whether that meets his standard, and he must do so before M_Y's installer is released (see Q3).

I answer from the packet only; where I say "check", it depends on code I cannot see.

## 1. Can CL602 support the sentence, and where is it weakest?

CL602 would establish four things, three of them by measurement:

- **Replay weights (measured).** The initial parameters of each replay process are read directly.
- **Cross-arm equality between replays (measured).** M_X's replay digest is compared with M_Y's.
- **Replay equals real run downstream (measured).** Every loss, every batch index, and the epoch-1 weights, optimiser state and random states are compared.
- **Real run's initial weights equal the replay's (inferred).** This is the step from "same records" to "same starting weights".

The fourth is the weakest step. It is an inference of the same kind the user refused on 11-23, though far stronger than the one he refused. That earlier inference ran from a CPU reconstruction under different conditions (no CUDA, unknown dispatch). This one runs from the same job, host and card to the real run's own records.

Its content is an injectivity claim: different initial weights could not yield the same 4,137 loss values and the same 18 MB epoch-1 state. I consider that overwhelmingly safe, but it is argued, not measured.

The second weakness is recording fidelity. E1-E4 and E5′ test that the hook does not perturb training. They do not test that the hook recorded the right object at the right time. The weights at `run_fit` entry are not necessarily the weights at the first forward pass. Only the comparison with the rebuild digest covers this, and it is ambiguous if it fails.

Premises I disagree with:

- **CL602's title and line 9.** They treat bit-identical replay as established. It is shown for v1-v2 over about four epochs, between launches a day apart. A replay three or four days later is an expectation, not a fact.
- **CL587's pre-fixed reading.** "Initial parameters … as a measured fact" overstates, since CL587 measured no parameters. The gate's later reading (two measurements plus one inference) is the right one.
- **CL602 line 39's exception.** A replay beside M_X v2 is moot: the registered job's `own_process` state stops it first. Delete the exception.

## 2. A stronger approach without retraining M_X

Keep CL602's structure and add the following.

1. **Pre-flight rebuild with CUDA.** Before the replays, run `diag_init` in its CUDA-initialising variant for the M_X v2 and M_Y configurations, in the entry's environment. CL117 checked "with or without CUDA" only for the seed-20261006 configuration. The expectation is `b8b01e0d…`. This fixes what the hook should read, so a later mismatch can be attributed.

2. **Record more at the hook, all with read-only getters.**
   - Per-parameter digest, a buffer digest, and a state file saved from CPU clones in fixed key order. Set the expectation on `param_bytes_sha256`, not the file digest; the file digest can differ from `24bee786…` with device tags.
   - Torch, NumPy and Python random-state digests. Compare the torch digest with the rebuild's `5c768ec5…` only if the code walk shows nothing consumes torch randomness between lines 699 and 853.
   - CPU capability, thread count, torch version, the two dispatch variables and the parameter device.
   - Do not call `model.cpu()`, do not hold GPU copies (the memory margin is about 1,400 MiB), and save synchronously.

3. **Close the timing gap.** Show from code that nothing between `run_fit` entry and the first forward writes parameters (module `setup`, `on_fit_start`, lazy layers, sanity validation). If the walk cannot show it, add a one-shot forward-pre-hook that digests again at batch 0 and removes itself.

4. **Per-tensor table.** For each parameter tensor, compare the initial digest with the epoch-1 checkpoint. Any tensor unchanged in the replay is thereby read directly from the real run's own checkpoint (provided no weight decay acts on it). The rest are constrained through the loss.

5. **Compare M_X's replay with v1 as well as v2.** This is free.

6. **Run M_Y's replay before the real M_Y, and leave the real M_Y unhooked.** Its first epoch then becomes a test of a prediction fixed in advance. A hook in the real M_Y alone would make the arms' launch chains differ and would not strengthen the M_X side.

7. **Operations.**
   - Run strictly in sequence: v2 ends, M_X replay exits, M_Y replay exits, then the installer.
   - Write the stop request after start, using the replay's own `run_id` and `branch_id`, well inside the roughly 45-minute epoch.
   - Set a rule in advance for `free_short_wait`, since other accounts can erase the margin.
   - Write the outcome table of Q6 before any run.

Cost: two replays at about 50-60 minutes each, so about 2-3 hours of delay to M_Y, and about 150 MB of disk per replay.

## 3. Must M_X be retrained?

Not on the evidence, if the replays pass. Retraining is required in two cases:

- **The user's standard is a reading taken in the evaluated runs themselves.** Then both arms need the same capture, or their launch chains differ.
- **The M_X replay fails to reproduce v2** and the failure is not the hook's.

Cost of the symmetric version (M_Y and M_X v3 both hooked, in sequence on the one bound card):

| Item | Value |
|---|---|
| M_X v3 | 413,700 steps, about 78 h (71-86 h) |
| M_Y | 411,100 steps, about 77 h (71-86 h) |
| End, symmetric retrain | about 12-01, from v2's end on 11-24 near 22:40 |
| End, CL602 path | about 11-28 |
| Extra | about 3.2 days and about 78 GPU-hours on a shared card |

These are linear estimates at 5,330 steps/h. The two runs cannot be parallel: the bus binding and `own_process` forbid it.

What it buys: the injectivity inference is removed, and v2 becomes a 100-epoch unhooked twin of v3. If the replays pass, v3 would by all evidence be the same bytes as v2, so the gain is one phrase in the paper.

Timing matters. If M_Y launches unhooked and the user later wants direct capture, both arms must be rerun (about 6.4 days). He should decide after the replay results and before the installer is released.

## 4. How could a recording point change training undetected?

Anything reaching a loss value or the epoch-1 state is caught. What is not caught:

- **Wrong object or time.** A copy of the model, or weights that are changed later before step 0.
- **Serialisation errors.** A deferred save, or a save that omits buffers.
- **Launch-chain changes.** The hook has to enter somewhere (launcher, `.pth`, import path, or running the entry as a module instead of `__main__`). That can change import order or the worker start method with no numeric trace.
- **Config differences hidden in the excused hash.** `binding_config_sha256` is excused wholesale, so only the scripted diff catches a non-name difference.
- **Things outside the compared set.** Memory footprint, timing, lineage rows, manifest bytes and environment are not compared.
- **Effects after epoch 1.** These are irrelevant for a discarded replay, but would not be if the hook were placed in a real run.

## 5. Is one epoch enough?

Yes, and it is also the minimum. The stop is read only at epoch boundaries. A shorter run has no checkpoint, which CL587's own rule limits to "identical losses over K steps".

One epoch exercises every training sample once and yields the first full-state comparison. Once that state is bit-equal, later epochs test determinism, not initial weights. v1-v2 already cover three epochs of determinism. A second epoch costs about 47 minutes per arm and adds nothing about the starting weights.

## 6. Disclosure by outcome

| Outcome | Disclosure and action |
|---|---|
| Both replays reproduce their runs; digests equal each other and the rebuild | "Initial parameters of the formal runs were not saved. For each arm, a relaunch of the registered job (configuration differing only in names and paths) recorded them before the first step and reproduced the formal run bit for bit over epoch 1 (all step losses, batch indices, epoch-1 checkpoint). The recorded parameters of the two arms are byte-identical. The formal runs' own start state was not recorded." Also state that the method was fixed after the design freeze and before any evaluation data were read. |
| As above, but the digest differs from the CPU rebuild | Same sentence. Report that the CPU reconstruction was not used and why. |
| Replays match their runs, but the X digest differs from the Y digest | The sentence is false. Do not launch M_Y. Find the config key responsible. The user rules, because the design presupposes equal initialisation. |
| A replay diverges at row 0 | No claim yet. Run an unhooked relaunch. If that matches, the hook is at fault: fix and repeat. If not, the environment has drifted and replay cannot verify v2. Then retrain with capture, or state "unverified". |
| A replay diverges at a later row | Claim limited to identical losses over the first K steps. Report the nondeterminism. |
| Real M_Y does not match its replay | Stop M_Y at the epoch boundary (about 1 h lost) and diagnose before continuing. |
| Retrain path taken | Report both M_X runs, which one was designated beforehand, and their checkpoint comparison. |

## 7. Facts I lacked

- **The user's meaning of "measurement".** Does it mean a reading in the evaluated run, or a measured bit-identical relaunch?
- **Launch chain.** How does the launcher start the entry (flags, `__main__`, site enabled, worker start method)? Do the bound digests cover the launcher or detect an added `.pth`?
- **Lineage rules.** Can a third formal-phase launch of seed 20261007 start with only names and directories changed (`preregistered_recovery_reasons`, `formal_run_application`)? Does its lineage row or stopped state affect watcher v4 or M_Y?
- **Model and optimiser.** Which optimiser and weight decay are used? Are there frozen, unused or lazily initialised parameters, or dropout? What runs between line 699 and the first forward?
- **`deep_compare`.** Is it bitwise on tensors?
- **Sensitivity evidence.** Does any existing pair of runs with different initial weights (the two dispatch variants) show different `loss_hex` at row 0?
- **Environment at v2's start.** Driver and library state, to judge drift. The CPU dispatch at v2's start is unrecorded.
- **Dev truth log.** Does a training run append to it? Presumably not, since v2 is running, but it is not stated.
- **Card load.** What are the other accounts' usage patterns on GPU 1, given the 1,400 MiB margin?
- **Ledger 14:38.** Who rejected retraining, and why?
- **Checkpoint size.** Why does the size grow by 64 bytes at epoch 16? It looks benign to me (possibly an integer encoding crossing 65,535 with 64-byte alignment), but that is my guess.
- **Handoff count.** The handoff says "four" unchecked items where CL602 lists five.