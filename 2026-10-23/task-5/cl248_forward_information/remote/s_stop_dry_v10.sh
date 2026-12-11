date -Iseconds
V=/home/thsxw/cl131/cl248_fwdinfo/v1
cat $V/tests.rc 2>/dev/null; ls $V
ps -u thsxw -o pid,ppid,etime,args | grep "cl248_run.py run --config config_dry.json" | grep -v grep
