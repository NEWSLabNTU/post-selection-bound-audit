# CL722 Phase B launcher r5 reason

R1 exited at native `configure_optimizers` before the first training batch. The deployed MTR passes `verbose=True` to `torch.optim.lr_scheduler.LambdaLR`. The installed constructor rejected that keyword in receipt 0073. This is a trial-runner compatibility failure under Phase B release section 5. The output label R1 is spent. The same native constructor is used by R2 and R3.

The alternate trial training wrapper scopes an adapter to `Trainer.fit`. On an installed `LambdaLR` without `verbose`, it accepts the single legacy value `True` and invokes the same constructor with the original optimizer, schedule and `last_epoch`. The class, numerical schedule, native optimizer configuration, forward, training step, gradient clipping and seven-call observer are retained. The adapter is restored at exit. It does not change source files in the task copy or the shared environment. A CPU check exercises numerical equivalence and restoration before any new GPU segment.

The new r5 launcher is limited to `R1r5`, `R2r5` and `R3r5`. Each label maps to its corresponding original configuration while using distinct outputs. The r4 release and unchanged r4 launcher still govern R4 and R5. The diff covers the three alternate files only. The readback helpers bind additional artifacts and use the new terminal labels to enforce ordering.
