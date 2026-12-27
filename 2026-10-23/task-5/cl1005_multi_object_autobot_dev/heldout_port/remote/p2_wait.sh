# read only: wait up to 50 minutes for the end of the reference program, then look what the rest of the script did
R=/home/thsxw/cl131/cl1005_multiobj/heldout
for i in $(seq 1 300); do pgrep -u thsxw -f "reference.py $R/v2" > /dev/null || break; sleep 10; done
sleep 60; date -Iseconds; tail -n 3 $R/standin/reference.log | cut -c1-700; ls -la $R/standin/*.json $R/cfg; pgrep -u thsxw -af "heldout/v2\|preflight_real"; iostat -dxm 2 2 2>/dev/null | tail -15; df /home | tail -1; free -g | head -2
