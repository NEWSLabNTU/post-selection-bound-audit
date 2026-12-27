nvidia-smi
set -eu
R=/tmp3/thsxw_mtr_formal/throughput06_20261206
W=/tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_mig_b1_r3
B=/tmp3/thsxw_mtr_formal/throughput06_20261206/tree_b1_r3
date +%Y-%m-%dT%H:%M:%S%:z
(cd "$W" && sha256sum -c <<'SUMS'
8de1c632be5eaf6706c01337ea1d1a96e5f11cdaf1a66f1c72bfbb2b69e1341b  waiter_mig_b1_r3.py
d8aed4c32c427a5005077c85c3cae9518002cb818a92237e3e3852290324d918  launch_mig_b1_r3.sh
SUMS
)
(cd "$B" && sha256sum -c <<'SUMS'
95ddabf5b9e6cead31b49d323ac26a9c44cd97b8756ce46862f048636f81548c  mig_cert_r3.py
2a03030f5d0786b43607c7b434e818043c9597b870430e1774b3f31d80999bda  compare_mig_r3.py
c0ea25524661ea734e622cb56ed01872b75e5f5b68aa75824b381a1615fabe9c  PLAN_MIG_B1_R3.json
38c5fe9b5469c78a85b46db661f5da95cbc95a942cfa9ab44577ff13ce61eef5  PLAN_BUILD2.json
SUMS
)
O2=$R/waiter_mig_b1_r2/launch_mig_b1_r2.sh
if [ "$(sha256sum "$O2" | cut -d" " -f1)" = 2439072aed56a5278d24eda0afeb7a5577c26cc159cc4bf01672709dc9d931b5 ]; then echo "# disabled by b1 r3 (supplement CL1017-19 section 1): the r2 waiter refuses on the digest" >> "$O2"; fi
echo "R2_LAUNCH_COPY $(sha256sum "$O2" | cut -d" " -f1)"
pgrep -af waiter_mig_b1_r2 | cut -c1-160
test ! -e "$W/state/called"
test ! -e "$R/launch_b1"
test ! -e "$R/run_b1"
mkdir -p "$W/state"
cd /home/thsxw
setsid nohup /usr/bin/python3 -I -S -B "$W/waiter_mig_b1_r3.py" --mode real > "$W/state/stdout.txt" 2>&1 < /dev/null &
echo "WAITER_PID $!"
sleep 5
cut -c1-1500 "$W/state/waiter.log"
echo ARM_DONE
