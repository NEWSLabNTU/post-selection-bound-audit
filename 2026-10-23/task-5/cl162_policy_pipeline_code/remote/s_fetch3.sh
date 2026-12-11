N=/home/thsxw/cl131/policy_pipeline_v1_0
cd $N && tar -cf - logs/T8.* logs/cmp_T8.json t8.rc runs/T8_planted_gpu1/report_P7.json runs/T8_planted_gpu1/report_P8.json runs/T8_planted_gpu1/CONFIG.json runs/T8_planted_gpu1/MANIFEST.json runs/T8_planted_gpu1/selection runs/T8_planted_gpu1/final/*.json runs/T8_planted_gpu1/fits.jsonl | gzip -n | base64 -w0
