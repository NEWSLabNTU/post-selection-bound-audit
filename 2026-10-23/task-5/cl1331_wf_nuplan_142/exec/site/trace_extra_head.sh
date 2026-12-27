date '+NOW %F %T'; uptime; nproc; ps -eo user:12,pcpu,etime,comm --sort=-pcpu | head -n 12
grep -v '^ ' /tmp3/thsxw_wf/wf1206_walk_03/service/ex/chain.traced.log | cut -c1-200
