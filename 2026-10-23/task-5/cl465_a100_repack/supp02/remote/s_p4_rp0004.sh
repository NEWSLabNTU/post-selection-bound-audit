nvidia-smi -L >/dev/null
R=/tmp3/thsxw_wf/pilot3
cat > $R/code/run_rp_later.sh <<'EOS'
R=/tmp3/thsxw_wf/pilot3; V=/home/thsxw/cl464/venv310/bin; D=/tmp3/thsxw_wf/repack/lzf
export PYTHONDONTWRITEBYTECODE=1
until grep -q 'repack end\|STOP' $R/run_chain.log; do sleep 30; done
for p in "$@"; do
  echo "=== $p start $(date -Iseconds)"
  mkdir -p $D/$p; cp -p /tmp3/thsxw_wf/data/$p/file_list.pkl $D/$p/file_list.pkl
  $V/python -B /tmp3/thsxw_wf/tools/repack_h5.py /tmp3/thsxw_wf/data/$p/0.h5 $D/$p/0.h5 lzf > $R/repack_$p.log 2>&1; echo "repack $p rc=$?" >> $R/repack_$p.log
  $V/python -B /tmp3/thsxw_wf/tools/verify_repack.py /tmp3/thsxw_wf/data/$p/0.h5 $D/$p/0.h5 >> $R/repack_$p.log 2>&1; echo "verify $p rc=$?" >> $R/repack_$p.log
  sha256sum /tmp3/thsxw_wf/data/$p/0.h5 $D/$p/0.h5 /tmp3/thsxw_wf/data/$p/file_list.pkl $D/$p/file_list.pkl >> $R/repack_$p.log
  echo "=== $p end $(date -Iseconds)"; grep -h "REPACK\|VERIFY\|rc=" $R/repack_$p.log | cut -c1-600
done
echo RP_LATER_DONE
EOS
cd $R && nohup setsid bash $R/code/run_rp_later.sh train-s02-batch-0004-wayformer-full > $R/run_rp_later_0004.log 2>&1 < /dev/null &
echo launched
