# On the PC. The VPN to 133/139 (NEWSLAB442) dropped (18:27). Rule: wait about 5 min, test port 22 once; if still closed and no ssh.exe runs,
# one run of net_tools/reconnect_wifi_vpn_r2.ps1; then up to 3 tests 2 min apart. As soon as port 22 is open: one reading of 133 (read_turn_133_r1.sh).
cd "D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr_133_gap_20261211"; nap() { read -t "$1" < <(sleep "$1") || true; }
open() { timeout 8 bash -c "exec 3<>/dev/tcp/10.4.42.$1/22" 2>/dev/null; }
entries() { rasdial.exe | tr -d '\r' | tr '\n' ' ' | iconv -f GBK -t UTF-8 2>/dev/null; echo; }
out=records/ssh133_90_turn_2.txt
get() { [ -e "$out" ] && { echo "EXISTS $out"; return 1; }; timeout 90 ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.133 'bash -s' < share_s34/read_turn_133_r1.sh > "$out" 2>&1; echo "SSH_RC $?" >> "$out"; tail -n 1 "$out"; }
nap 300; echo "TEST1 $(date -Iseconds) vpn: $(entries)"
if open 133; then echo "OPEN without a reconnect"; get; echo "END $(date -Iseconds)"; exit; fi
n=$(tasklist.exe //FI "IMAGENAME eq ssh.exe" //NH 2>/dev/null | grep -ci 'ssh.exe'); echo "ssh.exe running: $n"
if [ "$n" -gt 0 ]; then echo "NOT RECONNECTED: an ssh of another session is in use"; echo "END $(date -Iseconds)"; exit; fi
powershell.exe -NoProfile -ExecutionPolicy Bypass -File 'D:\Codex\2026-10-23\task-5\net_tools\reconnect_wifi_vpn_r2.ps1' | tr -d '\r' | grep -v 'Physical address'
for k in 1 2 3; do if open 133; then echo "OPEN after the reconnect, test $k $(date -Iseconds)"; get; break; fi; echo "closed, test $k $(date -Iseconds)"; [ $k -lt 3 ] && nap 120; done
echo "END $(date -Iseconds)"
