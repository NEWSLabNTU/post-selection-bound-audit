for t in 09 10; do O=/home/thsxw/cl436_womd_reader/harness_$t; echo "== $t rc=$(cat $O.rc 2>/dev/null) started=$(cat $O.started 2>/dev/null)"; ls $O 2>/dev/null | tr '\n' ' '; echo; tail -c 600 $O.err 2>/dev/null; echo; tail -c 300 $O.out 2>/dev/null; echo; done
uptime | sed 's/.*load/load/'
