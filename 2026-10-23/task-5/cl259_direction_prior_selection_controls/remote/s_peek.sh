V=/home/thsxw/cl131/cl259_dirprior/v1
date -Iseconds; uptime; cat $V/stage1.started; ls $V | grep -E "done|rc"; tail -12 $V/dry.stderr
ps -u thsxw -o pid,nlwp,pcpu,rss,etime,args | grep cl259_run | grep -v grep | cut -c1-150
