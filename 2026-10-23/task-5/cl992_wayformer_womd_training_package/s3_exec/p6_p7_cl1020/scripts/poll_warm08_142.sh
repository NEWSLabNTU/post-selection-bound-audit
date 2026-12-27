# read-only: is the other line's warm-up program running on 142
date -Is
ps -eo pid,etimes,args | grep -F warm_cache08 | grep -v grep | cut -c1-300
echo POLLED
