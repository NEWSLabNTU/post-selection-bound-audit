# Fixed-budget r=2 cutoff sensitivity — frozen panel v1

Purpose: assess whether restricting eligible neighbor ranks to <=40 materially understates r=2 oracle headroom. Keep K=18 neighbors plus ego, checkpoint version_3, preprocessing, ordering, ADE objective, and model weights fixed.

Selection: 12 scenes selected using Python random.Random(20260926), four per N stratum (41–60 / 61–80 / >80), from sorted eligible scene IDs. Sampling uses N and IDs only, not gains, errors, or the 13 known cutoff-related reversals. Population sizes are 59 / 24 / 23. The original 111 r=2-feasible scenes with N<=40 already have full-pool results from cutoff40.

The panel is small: it can demonstrate sensitivity but cannot certify saturation across every scene. Report within each stratum and retain every per-scene value. Equal-stratum sampling overrepresents larger pools; any N>40 population mean must weight stratum means by 59/106, 24/106, 23/106. Do not claim the unweighted panel mean is representative of all 106 scenes.

Compare G2(60)-G2(40), G2(full)-G2(60), and G2(full)-G2(40), including their ratios to J0. Retain the original 1e-6 threshold and additionally report 1e-5 and 2% of J0. Do not treat failure to find large gaps in twelve scenes as a formal equivalence test.

Reuse saved cutoff40 results. Do not run a separate cutoff40 job. The unmodified runner will still recompute full r=1 for each selected scene, then exact r=2 cutoff60 followed by full. Its in-memory cache reuses all cutoff60 subsets during full, so total unique new r=2 forward calls are 2,513,178 rather than 1,357,569+2,513,178. The first 40 ranks' r=2 subsets are necessarily evaluated again inside the broader searches because the old result files do not store the full r=2 score cache. Original completed 217-scene jobs are not rerun wholesale.

Exact threshold is increased from 100000 to 500000 so all panel r=2 searches remain exact (maximum 391068). This is an enumeration-versus-beam switch, not a model/input budget change. Estimated runtime ~10 hours using one prior 4090 pilot rate; not a guarantee. The same 60/full invocation is required for within-scene cache reuse.

For N<=60, cutoff60 and full cover the same pool; their equality is an implementation check, not independent evidence of saturation above rank60.

Runtime instructions:
1. Start existing AutoDL instance. Do not replace environment or model files.
2. Upload cutoff_sensitivity_v1.zip into /root/autodl-tmp using JupyterLab.
3. In the SERVER JupyterLab terminal:

```bash
cd /root/autodl-tmp
/root/autodl-tmp/envs/skillformer/bin/python -m zipfile -e cutoff_sensitivity_v1.zip .
bash /root/autodl-tmp/cutoff_sensitivity_v1/run_sensitivity.sh
```

Preflight verifies saved pool/reference hashes, checkpoint, VAE, source hashes, package versions and GPU availability. Any failure stops before inference. Experiment outputs use a NEW directory: /root/autodl-tmp/skillformer-project/diagnostic_r2_cutoff_sensitivity_v1. Timestamped logs live in diagnostic_logs. Expected 12 scene completion lines and final `Run exit code: 0`.

After an interruption, repeat the same bash command; compatible completed scenes are resumed, incomplete scenes restart. Do not start a second copy while the first is running. The server remains on after completion. Download and verify the results before shutting it down.

Before interpreting cutoff differences, compare each scene's new baseline/full-r1 results with its saved cutoff40 run. Current reference records include 11 cloud scenes and 1 local scene (see panel_counts.csv); do not assume a manifest's `cuda:0` identifies a GPU model. Numerical discrepancies or non-monotonic G2 across cutoffs require review.

All matched random r=2 runs here enumerate the whole shell, so their best values must equal exact results. They provide no evidence of algorithmic superiority over random search.

