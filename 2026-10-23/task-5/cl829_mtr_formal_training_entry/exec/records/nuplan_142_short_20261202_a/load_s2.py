from target import remote
remote('s2_load','date -Is\nnvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv\nps -u thsxw -o pid,ppid,etime,time,stat,pcpu,rss,comm --sort=-pcpu | head -12\nvmstat 1 2\n')
