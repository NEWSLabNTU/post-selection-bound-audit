# Task D v0.8 gate-only recovery

This package is a fail-closed preparation for the user-authorized recovery of
`train-s02-batch-0001`'s fixed-sample preprocessing gate.

It never reconverts scenes and never starts a later batch.  It reuses the
already committed 1,416-scene artifact, the frozen eight-anchor/292-target
sample, and the existing batch index.  Both models run serially with one CPU
worker in `unitraj_cu128`.

Execution is blocked until Task C publishes and tests one shared reservation
capacity function.  Task D will import that function; no margin formula is
implemented in this package.

