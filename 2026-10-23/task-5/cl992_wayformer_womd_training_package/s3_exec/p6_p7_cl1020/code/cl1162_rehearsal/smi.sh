#!/bin/bash
# stand-in nvidia-smi: others.txt has one line "pid MiB" per process of another user; card/PID is a stand-in program of ours that runs now (22670 MiB)
D=$(dirname "$0")
rows() { cat "$D/others.txt"; for f in "$D"/card/*; do [ -e "$f" ] || continue; q=${f##*/}; [ -d /proc/$q ] && echo "$q 22670"; done; }
case "$*" in
 *compute-apps=pid,used_memory*) rows | sed 's/ /, /';;
 *compute-apps*) rows | cut -d' ' -f1;;
 *) rows | awk 'BEGIN{f=32150} {f-=$2} END{print (f<0?0:f)}';;
esac
exit 0
