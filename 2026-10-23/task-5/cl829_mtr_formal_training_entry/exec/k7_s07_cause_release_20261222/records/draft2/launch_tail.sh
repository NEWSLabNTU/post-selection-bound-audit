setsid nohup bash --noprofile --norc run.sh > RUN.log 2>&1 < /dev/null &
echo "ISSUED pid $! free $FREE MiB"
sleep 5
cat RUN.log
ls -l
echo START_DONE
