# Reproduction and audit

Archive has two sibling directories: selector_risk_veto_v1 and selector_listwise_v1. Linux Python3.10, Torch2.7.1+cpu, NumPy2.0.2 and SciPy1.15.3; all production computation on server48329 CPU. LocalPC only packaging/transfers/plots.

1. Extract under one dedicated directory; verify BUNDLE_SHA256_MANIFEST.json.
2. In selector_listwise_v1 run hydrate.py: original4200 feature matrices restored bitwise from compact_inputs.zip. Do not retrain B; frozen30 B80 refits and all scores included.
3. In selector_risk_veto_v1 run preflight.py: unzip/hash-check assets and verify600 frozen B outer decisions. Completed20 motion donors and360 deep/240calibration/30outer risk runs are included.
4. Run motion_features.py without --worker to regenerate deep feature NPZs from saved donor descriptors and unchanged feature family. No model training occurs here.
5. Run audit.py to verify partitions, file hashes, full calibration isolation, no second-action selection and same-K. report_repair.py regenerates tables, converting NumPy scalar counts to native JSON without changing sealed report/training source. Then finalize.py adds classification diagnostics, uncertainty and deployed-membership annotations; write_interpretation.py adds the result interpretation.

Training rerun: preserve old results, use a new dedicated directory. orchestrate.py executes CPU motion20 → deep B/risk40 checkpoint selection → isolated60 refits → inner Top1 thresholds → risk80. Its sealed original report.py has a NumPy-count serialization bug: after the fit stages complete, use report_repair.py and finalize.py for reporting/audit. No raw nuPlan validation database or frozen trajectory-backbone rerun is required. Motion training targets in assets are supplied only for allowed donor training domains, never feature inference.

One preprocessing-edge repair occurred before any WF risk training: four native WF scenes have N=K and zero legal swaps; these contribute prevalence0 rather than an undefined empty mean. Verified unaffected20 donors and15SF models were preserved, three partial fits restarted; both registrations and empty_list_fix_audit.json are retained. This did not alter objectives, thresholds, model architecture or nonempty-domain weights.

Main coverage curves use only thresholds calibrated inside outertrain80; test coverage may differ and must not be rematched. Descriptive OOF curves and perfect-veto diagnostics cannot select a deployment rule. Class balancing is train-only, clipped inverse scene-equal prevalence; sigmoid output is an ordinal risk score, not a certified probability. All Val100 results remain exploratory.
