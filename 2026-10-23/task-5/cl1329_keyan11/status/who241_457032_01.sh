set -u
# research 11, 2026-12-22, read-only: identity of the long CPU job 457032 on 241 (cwd, parent, start).
for p in 457032 457030; do echo "PID $p"; readlink /proc/$p/cwd; tr '\0' ' ' < /proc/$p/cmdline | cut -c1-500; echo; ps -o pid,ppid,lstart,etime,args -p $p | cut -c1-200; done
