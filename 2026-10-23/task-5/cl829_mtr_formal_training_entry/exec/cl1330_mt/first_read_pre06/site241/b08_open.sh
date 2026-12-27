nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date "+%F %T"
for i in 1 2 3 4 5 6 7 8; do for p in 601878 601887 601890; do ls -l /proc/$p/fd 2>/dev/null | grep -o '/home/.*' | sed "s/^/$p /"; done; sleep 1.5; done | cut -c1-200
for p in 601878 601887 601890; do awk -v p=$p '/^rchar/{printf "%s %.2f GB\n",p,$2/1e9}' /proc/$p/io; done
