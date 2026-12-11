nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 s02: deploy the read-only inspection script and run it inside the sandbox (cpu, nice 19, ionice idle).
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1
chmod u+w "$T/code"
echo '__B64__' | base64 -d > "$T/ctl/deploy_s02.tar"
echo "tar_sha256 $(sha256sum "$T/ctl/deploy_s02.tar" | cut -d' ' -f1) expected __TARSHA__"
tar -xf "$T/ctl/deploy_s02.tar" -C "$T/code" --no-same-owner
cat > "$T/ctl/manifest_s02.sha256" <<'MAN'
__MANIFEST__
MAN
( cd "$T/code" && sha256sum -c "$T/ctl/manifest_s02.sha256" ); chmod 0555 "$T/code"
cat /proc/loadavg
/usr/bin/time -v nice -n 19 ionice -c3 "$T/code/sandbox.sh" cpu -I -B "$T/code/inspect_roster.py" > "$T/work/logs/inspect.log" 2> "$T/work/logs/inspect.time"
echo "rc=$?"; grep -E 'Elapsed|Maximum resident|Percent' "$T/work/logs/inspect.time"
cat "$T/work/logs/inspect.log" | head -400
echo === end
