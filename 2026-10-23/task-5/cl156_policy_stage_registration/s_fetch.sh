N=/home/thsxw/cl131/policy_features_v0_1
cd $N && sha256sum out/CHECKS.json out/MANIFEST.json out/feature_summary.csv out/folds.csv out/fold_summary.csv out/windows_index.csv out/columns.json tests.log stage.rc run.time run.stderr run.stdout run.sh 1>&2
tar -cf - out/CHECKS.json out/MANIFEST.json out/feature_summary.csv out/folds.csv out/fold_summary.csv out/windows_index.csv out/columns.json tests.log stage.rc run.time run.stderr run.stdout run.sh | base64 -w0
