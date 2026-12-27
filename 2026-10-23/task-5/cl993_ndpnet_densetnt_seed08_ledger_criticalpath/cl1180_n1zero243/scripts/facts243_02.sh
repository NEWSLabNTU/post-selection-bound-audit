nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# read only: who else of this account works on 243, sizes of the formal ledgers, the JSON names of the repeat's checks
echo "NOW $(date -Is)"; ps -u thsxw -o pid=,ppid=,etimes=,stat=,args= | grep -v "ps -u\|sshd\|/usr/sbin\|bash -s\|systemd\|(sd-pam)" | cut -c1-230 | head -40
A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; B=${A}_s08_20261211; H=/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
for d in $A/ledger_ndpnet_20261006 $H/ledger_ndpnet_20261007 $B/ledger_ndpnet_20261008; do ls -la $d | tail -n +4 | cut -c1-140; sha256sum $d/receipt.json; done
J=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; ls -la $J/checks; head -c 900 $J/checks/a_20261006.json; echo; tail -c 700 $J/checks/formal_20261006_p1.json; tail -1 $J/job.log | cut -c1-200
ls -la $J/weights/* $B/weights $A/venv/bin/python; sha256sum $J/lists/smoke_windows.txt
