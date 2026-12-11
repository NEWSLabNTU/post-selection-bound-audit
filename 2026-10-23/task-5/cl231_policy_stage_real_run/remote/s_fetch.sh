R=/home/thsxw/cl131/policy_real_cl231
cd $R
L=$R/logs/fetch_list.txt
{ find runs/own -type f ! -path "runs/own/final/*" ! -name "*.npy" | sort
  for d in add_main loso_main; do
    echo runs/$d/CONFIG.json; echo runs/$d/MANIFEST.json; echo runs/$d/fits.jsonl
    for s in 20261006 20261007 20261008; do echo runs/$d/actions/G_direct_s$s.csv; echo runs/$d/selection/G_direct_s$s.json; done
  done
  find runs/diag_additive runs/diag_loso_mean -type f | sort
  find logs -type f ! -name fetch_list.txt | sort
  echo driver.sh; echo driver.status; echo run.rc; echo card; echo unlock/REAL_LABEL_UNLOCK_v1.json
} > $L
echo logs/fetch_list.txt >> $L
xargs sha256sum < $L > logs/fetch_sha256.txt
echo logs/fetch_sha256.txt >> $L
tar -czf - -T $L | base64 -w0
cat logs/fetch_sha256.txt 1>&2
