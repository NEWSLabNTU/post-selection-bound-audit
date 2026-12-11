# Complete full-pool r=2 coverage of N>40 scenes

Objective: finish cutoff60/full exact r2 for the remaining 94 scenes; preserve the previous 12. Together with 111 N<=40 scenes already covered at cutoff40, this yields a full-pool r<=2 reference for all 217 feasible scenes. No model training, new candidate filtering, or r>=3 is introduced.

Upload this ZIP into /root/autodl-tmp using JupyterLab, then run in a SERVER terminal:

```bash
cd /root/autodl-tmp
/root/autodl-tmp/envs/skillformer/bin/python -m zipfile -e cutoff_full106_v1.zip .
bash /root/autodl-tmp/cutoff_full106_v1/run_remaining.sh
```

Start the existing instance with a GPU (not cardless mode). Check the platform's scheduled shutdown before a ~60-hour run. Do not run another diagnostics job concurrently. The launcher records GPU identity and a timestamped log and uses a lock to prevent two copies of itself. It does not automatically shut down the instance.

The checker validates the existing manifest and 12 reference results, gains file hashes, pool hashes, all completed r2 shell counts, model/code hashes, and package versions. It regenerates remaining_ids.json from actual validated completion records. Damaged/mismatched records cause a stop rather than a silent rerun or overwrite. Incomplete scenes without result.json restart from that scene's beginning.

Unchanged settings: K=18 plus ego; frozen version3 checkpoint and VAE; ADE; cutoff60/full; max-r2; exact-limit500000; seed42; baseline repeats3; random repeats1; ordering repeats0. Full scene maximum shell size459459 fits exact-limit. Existing diagnostic_r2_cutoff_sensitivity_v1 output is reused; diagnostics source files are not changed. Scene lists are not part of the runner's configuration signature.

First run expected: validated12/106, remaining94, remaining unique r2 forwards14897151. Estimate ~59.3 hours from measured 12-scene elapsed time, not a completion guarantee. Full r1 is recomputed for each new scene. cutoff60 results are cached within each scene and reused during full; old cutoff40 full r2 caches were not persisted, so those subsets are evaluated within larger searches again. No independent cutoff40 run is launched.

Progress, in a separate server terminal:

```bash
/root/autodl-tmp/envs/skillformer/bin/python /root/autodl-tmp/cutoff_full106_v1/check.py progress
```

This counts validated results, not log lines. Completion is106/106 plus Run exit code:0 in the latest diagnostic_logs/r2_cutoff_full106_*.log. This is 106 sensitivity scenes; the total217 full-pool r2 cohort also includes111 N<=40 scenes in earlier directories. Do not count12 twice.

If interrupted, rerun the same launcher after confirming no previous process is still running. Valid completed scenes are excluded; partially completed scenes restart. Keep the server running during inference. Browser/local PC may disconnect when using the server JupyterLab terminal. Download and verify a fresh results backup before shutting down the server; earlier local backups do not include this continuation.

No inference was run while creating this package. The read-only result checker was exercised locally on the uploaded12-scene results and archived pools; live GPU/environment/startup checks run on the server.
