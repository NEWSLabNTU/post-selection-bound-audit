# WF selector diagnosis: no retraining or feature changes

See 诊断报告.md and results/. Same original100 scenes, five folds, three seeds; retain native pools. Formal artifacts stay unchanged.

Server Python: /root/autodl-tmp/envs/confirmation/bin/python. Modules reference the audited /root/autodl-tmp/cross_backbone_validation_v2 package and its config. Original data/checkpoints/feature donors are required and not bundled.

```bash
cd /root/autodl-tmp/wf_diagnostics_code_v1
python -m unittest discover -p test_metrics.py -v
python learnability.py --out /root/autodl-tmp/wf_selector_diagnostics_v1 # CPU; original weights, no updates
export CUBLAS_WORKSPACE_CONFIG=:4096:8
python modes.py --out /root/autodl-tmp/wf_selector_diagnostics_v1 # GPU: all native query modes; resumable scenes
python aggregate.py --out /root/autodl-tmp/wf_selector_diagnostics_v1 # CPU
```

Use the verified server Python absolute path rather than an arbitrary shell python. Running modes.py requires GPU even if cached scenes exist, because it validates a frozen CUDA backbone; aggregation/learnability need no GPU. All completed mode raw arrays and final OOF scores were verified against formal results. Local headroom.py reads the earlier cross_backbone_selector_results_v2.zip. Duplicate score quantiles can produce empty bins; undefined metrics keep null, never force zero. minADE uses GT solely for analysis and never changes model selection/labels.

Raw diagnostic ZIP: 100 modes NPZ (all logits/probabilities/ADE, baseline and swaps) and 3000 train/OOF score NPZ, summaries/CSV/hash manifest. No native predictor checkpoints/datasets are included. The earlier formal ZIP contains original unchanged ranker weights. Training scores are in-sample diagnostics with inner-crossfit motion features, not proof of out-of-sample performance.
