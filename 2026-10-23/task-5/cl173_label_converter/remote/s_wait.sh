N=/home/thsxw/cl131/cl173_converter; V=/home/thsxw/cl131/policy_pipeline_v1_1
for i in $(seq 1 700); do grep -q "^all_done=1" $N/run.rc 2>/dev/null && break; sleep 10; done
date -Iseconds
cat $N/run.rc; echo --; cat $V/repro.rc
echo "== checks"; for s in 20261007 20261008; do cat $N/logs/checks_$s.json; tail -3 $N/logs/checks_$s.stderr; grep Elapsed $N/logs/checks_$s.time; done
echo "== slices"; for f in $N/slices/*/HEADER.json; do sha256sum $f; done; for d in $N/slices/*; do (cd $d && sha256sum *.npy); done
echo "== test1"; for k in heavy planted noise; do cat $N/logs/test1_$k.json; tail -3 $N/logs/test1_$k.stdout | cut -c1-300; done
echo "== asm"; cat $N/logs/asm_*.log | cut -c1-400
echo "== v11"; cat $N/logs/v11_fullscale.json; tail -3 $N/logs/v11_fullscale.stdout | cut -c1-300
echo "== repro"; cat $V/logs/repro_diff.txt; head -20 $V/logs/repro_diff_detail.txt; for r in planted_r noise_r planted_r_shuf2 noise_r_repeat planted_r_clip5 heavy_r; do grep Elapsed $V/logs/$r.time; done
echo "== errors"; for f in $N/logs/cvsyn_* $N/logs/rev_* $N/logs/cvreal_*; do grep -l -i "error\|traceback" $f; done; tail -5 $N/logs/run_wrapper.log
echo === end
