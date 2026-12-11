nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 s03: deploy the full code set (read-only inside the sandbox) and start the CPU gate chain detached:
# roster -> ptu -> k -> pseudo, one worker at a time, nice 19, ionice idle, host-side bounded monitor.
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1
chmod -R u+w "$T/code"
echo '__B64__' | base64 -d > "$T/ctl/deploy_s03.tar"
echo "tar_sha256 $(sha256sum "$T/ctl/deploy_s03.tar" | cut -d' ' -f1) expected __TARSHA__"
tar -xf "$T/ctl/deploy_s03.tar" -C "$T/code" --no-same-owner
cat > "$T/ctl/manifest_s03.sha256" <<'MAN'
__MANIFEST__
MAN
( cd "$T/code" && sha256sum -c --quiet "$T/ctl/manifest_s03.sha256" && echo manifest_ok )
chmod -R a-w "$T/code"
C=$T/code
cat > "$T/ctl/plan_A.txt" <<PLAN
roster cpu 1000000000 -I -B $C/cl308_cpu.py roster
ptu cpu 1000000000 -I -B $C/cl308_cpu.py ptu
k cpu 20000000000 -I -B $C/cl308_cpu.py k
pseudo cpu 1000000000 -I -B $C/cl308_cpu.py pseudo
PLAN
sha256sum "$T/ctl/plan_A.txt"
ls "$T/work/status"
date -Ins; cat /proc/loadavg
nohup setsid bash "$C/chain.sh" "$T/ctl/plan_A.txt" > "$T/work/status/chain_A.out" 2>&1 < /dev/null &
echo "chain pid $!"
sleep 20
cat "$T/work/status/stages.log"; tail -n 2 "$T/work/status/admission.jsonl"; tail -n 5 "$T/work/logs/roster.log" 2>/dev/null
echo === end
