set -u
# Read-only: which job do the two co-running processes belong to (research 11). Process table and tmux names only.
date +%FT%T%z
for p in 2114218 2114216; do q=$p; for i in 1 2 3 4 5 6; do [ "$q" -gt 1 ] || break; ps -o pid=,ppid=,lstart=,args= -p $q | cut -c1-260; q=$(ps -o ppid= -p $q | tr -d ' '); done; echo --; done
tmux ls 2>/dev/null
