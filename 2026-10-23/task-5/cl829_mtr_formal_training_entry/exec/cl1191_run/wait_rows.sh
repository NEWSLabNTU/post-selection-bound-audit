# waits on the PC for lines of the running watch: the eight rows are done, or the watch ended
O=$1; until grep -qE 'PQ_DONE rows|ROWS_PLACED 8|CAUSE_UNKNOWN|TWIN_LATE|REPORT|STOP' "$O" || [ "$(date +%H%M)" -ge 1830 ]; do sleep 60; done; date; tail -n 25 "$O" | cut -c1-300
