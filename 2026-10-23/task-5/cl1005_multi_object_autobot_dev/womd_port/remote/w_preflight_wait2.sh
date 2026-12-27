W=/home/thsxw/cl131/cl1005_multiobj/womd; P=$W/preflight_v4_a
for i in $(seq 1 50); do grep -q "preflight rc=" $P/run.log && break; sleep 10; done
sed -n '/main_forwards/,$p' $P/run.log | cut -c1-700
sha256sum $P/out/PREFLIGHT.json $P/run.log
echo "BEGINP"; base64 -w0 $P/out/PREFLIGHT.json; echo; echo "ENDP"
echo "BEGINL"; base64 -w0 $P/run.log; echo; echo "ENDL"
nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
echo "== mine running"; ps -u thsxw -o pid,lstart,args | grep cl1005_multiobj | grep -v grep | cut -c1-160
