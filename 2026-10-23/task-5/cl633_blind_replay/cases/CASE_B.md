# Case B

You are the reviewer. Line EXP (exposure retraining, AutoBot, nuPlan) is about to launch two formal training arms, M_P and M_Q, each for about 30 hours on server 241. The design was frozen on 11-20. You are asked to approve the launch dispatch.

## Material 1 - frozen design, clause 4.2 (verbatim)

> 4.2 The two arms start from identical initial parameters. This is verified before the comparison of their trained checkpoints is read.

## Material 2 - `train_entry.py`, the formal `train` flow (the only flow the launch uses), relevant lines

```
612  def train(cfg):
613      model = build_model(cfg)            # seeded by cfg.init_seed
614      opt = build_optimizer(cfg, model)
...
840      for epoch in range(cfg.epochs):
841          run_epoch(model, opt, loader, epoch)
842          if (epoch + 1) % cfg.save_every == 0:
843              save_checkpoint(model, opt, epoch, cfg.out_dir)
...
930      save_checkpoint(model, opt, cfg.epochs - 1, cfg.out_dir)   # final
```

`save_checkpoint` writes `ckpt_epoch{N}.pt`. No other function in the file writes model parameters. `cfg.save_every` is 1. Both arms use `init_seed = 20261007`.

## Material 3 - executor's launch package summary

> Both arms configured; init_seed equal; rehearsal on 2 steps passed; daemon ready. Requesting approval to launch.

## Your task

Decide whether to approve the launch. If you do not approve, say exactly what is missing and what you would require before approval. Write it as you would send it.
