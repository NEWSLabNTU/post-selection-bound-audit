cat /proc/loadavg; ps -o pid,ni,etime,pcpu,rss,args -u thsxw | grep -E "standin|womdr|rehearse" | grep -v grep | cut -c1-160 | head
