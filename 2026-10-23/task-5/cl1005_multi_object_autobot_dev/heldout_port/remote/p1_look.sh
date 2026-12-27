# read only: progress of the pre-label program
date -Iseconds; R=/home/thsxw/cl131/cl1005_multiobj/heldout; tail -c 9000 $R/prelabel/a1.log; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader -i 0; ps -o pid,etimes,rss,cmd -u thsxw | grep "ho_prelabel.py\|ho_child.py" | grep -v grep | cut -c1-120; tail -3 $R/prelabel/a1/work/child.err
