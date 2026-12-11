# CL462 step 1 (read-only): reachability of 10.2.15.142 from this host. Writes nothing.
nvidia-smi -L
echo "=== host"; date -Iseconds; hostname; whoami
echo "=== route to 10.2.15.142"
ip route get 10.2.15.142 2>&1
echo "=== tcp 22 probe (3 s timeout)"
if timeout 3 bash -c '</dev/tcp/10.2.15.142/22' 2>/dev/null; then echo "PORT22=OPEN"; else echo "PORT22=CLOSED_OR_TIMEOUT rc=$?"; fi
echo "=== ssh banner (5 s, no auth attempted)"
timeout 5 bash -c 'exec 3<>/dev/tcp/10.2.15.142/22; head -c 200 <&3' 2>&1 | tr -d '\r' | head -2
echo "=== known_hosts entry for 10.2.15.142 (host-key lookup only)"
ssh-keygen -F 10.2.15.142 2>/dev/null | grep -v '^#' | awk '{print $2}' | sort -u || true
echo "=== ssh config mentions of 10.2.15 / a100 (Host lines only)"
grep -inE '^\s*(host|hostname)\s+.*(10\.2\.15|a100|142)' ~/.ssh/config 2>/dev/null || echo "none"
