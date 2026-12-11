R=/home/thsxw/cl131/policy_real_cl231
cd $R/runs
echo "== diag dirs"; for d in diag_additive diag_loso_mean; do echo "$d files=$(find $d -type f | wc -l)"; find $d | sort; done
echo "== final dirs"; find own/final -type f | wc -l; ls own/final | head -40
echo "== runs du"; cat $R/logs/runs.du
echo "== time"; for n in own add loso; do echo "-- $n"; grep -E "Elapsed|Maximum resident|Exit status|Percent of CPU" $R/logs/$n.time; done
echo "== stderr grep"; grep -lE "LabelRefused|VariantRefused|out of memory|Traceback" $R/logs/*.stderr || echo none
echo "== label table still"; sha256sum /home/thsxw/cl131/cl183_seed1/table_real/*
echo === end
