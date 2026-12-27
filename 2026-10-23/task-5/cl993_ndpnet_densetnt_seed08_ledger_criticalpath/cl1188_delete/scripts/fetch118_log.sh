nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# Read only: the whole log of the CL1188 deletion, what is left under runs, free space.
cat /home/thsxw/dense_main118_20261214/cl1188_delete/delete.log; echo "screen.log lines $(wc -l < /home/thsxw/dense_main118_20261214/cl1188_delete/screen.log)"; sha256sum /home/thsxw/dense_main118_20261214/cl1188_delete/delete.log
R=/home/thsxw/dense_n1zero118_20261213/runs; echo "files $(find $R -type f | wc -l) N1_0.sqlite left $(find $R -name N1_0.sqlite | wc -l) folders $(find $R -mindepth 1 -maxdepth 1 -type d | wc -l)"; find $R -name N1_0.sqlite; df -B1 --output=avail / | tail -1; cat /home/thsxw/dense_main118_20261214/cl1185_copy/copy.log
