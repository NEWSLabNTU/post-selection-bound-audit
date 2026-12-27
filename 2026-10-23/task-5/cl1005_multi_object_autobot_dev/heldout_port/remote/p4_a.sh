# read only: events of case a
date -Iseconds; R=/home/thsxw/cl131/cl1005_multiobj/heldout/reh; cut -c1-260 $R/a/root/run/EVENTS.jsonl | tail -12; tail -4 $R/a_launch/2*/DURING.txt; cat $R/a_launch/2*/std*.log | tail -5 | cut -c1-300
