ps -u thsxw -o pid,ni,pcpu,rss,etime,args --sort=etime | grep -E "harness|womdr.entry" | grep -v grep | cut -c1-220
R=/home/thsxw/cl436_womd_reader
for t in 09 10; do echo "== $t newest files"; find $R/harness_$t -type f -newermt '-3 minutes' -printf '%TT %P\n' 2>/dev/null | sort | tail -5; find $R/harness_$t -maxdepth 3 -type d | sort | tail -8; done
