# Reference smoke CLI repair

The first new reference-smoke invocation failed in argument parsing before model construction. The supervisor supplied `--mode start`; the unchanged entry accepts `train`, `resume`, `segment` and `test`. The original native smoke supervisor correctly uses `segment`. The saved first output reports exit 2 and an empty GPU compute list after exit.

Repair only the supervisor CLI mode to `segment` for the two independent bounded segments. Preserve the same generated config digests, data, eight microbatches per epoch, two epochs, deterministic settings, exception table and expected comparisons. Save the supervisor and local driver under r2 names, and preserve new stdout/trace files with r2 suffixes. Retry A once. The original failure is retained; it is an own-tool CLI error under CL829 section 5 and discipline E.
