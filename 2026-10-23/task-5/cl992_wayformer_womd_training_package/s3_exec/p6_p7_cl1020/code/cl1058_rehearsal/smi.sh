#!/bin/bash
# stand-in nvidia-smi: the stand-in programs that run now, and the free memory written in free.txt
D=$(dirname "$0")
case "$*" in
 *compute-apps*) for f in "$D"/card/*; do [ -e "$f" ] || continue; q=${f##*/}; [ -d /proc/$q ] || continue; case "$*" in *used_memory*) echo "$q, 22000";; *) echo $q;; esac; done;;
 *) cat "$D/free.txt";;
esac
exit 0
