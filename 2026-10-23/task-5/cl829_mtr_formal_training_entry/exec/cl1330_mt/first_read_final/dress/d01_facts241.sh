nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime
echo "== b01"; cat /home/thsxw/cl1341_first_read_b01/probe/console.txt | cut -c1-240; ls /home/thsxw/cl1341_first_read_b01/probe | tr '\n' ' '; echo
echo "== transfer"; tail -n 4 /home/thsxw/cl1341_transfer_code/receive_r2.log | cut -c1-200; ls /home/thsxw/cl1341_mtr_ledgers_from139_20261223/admin | grep ACCEPTED | tr '\n' ' '; echo
echo "== the correction tables, names and sizes only"
cd /home/thsxw/mtr_formal_241/mt_cl1308_a02
for s in 20261006 20261007 20261008; do ls -ld ${s}_pair; find ${s}_pair -maxdepth 2 -printf '%M %s %p\n' | sort -k3 | head -40; sha256sum ${s}_pair/CLOSED.json; done
echo "== the ledgers of 06"
for d in /home/thsxw/cl1284_mtr06_gpu0/formal /home/thsxw/cl1286_mtr06_gpu0/certificate; do echo "$d"; stat -c '%A %U %n' "$d"; ls "$d" | head -8; ls "$d" | wc -l; done
echo "== the order ledgers of 06"; find /home/thsxw/MT_CL1330_ORDER_HIGH_06 -maxdepth 3 \( -name 'HEADER.json' -o -name 'LEDGER.jsonl' -o -name 'READBACK.json' -o -name 'RUN_IDENTITY.json' -o -name 'CLOSED*' -o -type d \) -printf '%M %s %p\n' | sort -k3 | head -40
echo "== arrived"; for k in 07_O 07_O_CERT 08_O 08_O_CERT; do ls /home/thsxw/cl1341_mtr_ledgers_from139_20261223/$k | head -7 | tr '\n' ' '; ls /home/thsxw/cl1341_mtr_ledgers_from139_20261223/$k | wc -l; done
echo "== inputs"; ls -l /home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209 | head; ls /home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209/w | wc -l
stat -c '%A %U %s %n' /mnt/evo/thsxw/womd_eval/formal_v1/stage0/windows.jsonl
echo "== others"; ps -o pid=,etimes=,cputimes=,ni=,rss=,args= -p 2099191,2099192,2099193 | cut -c1-120; ps -u thsxw -o pid=,etimes=,cputimes=,ni=,rss=,args= | grep -a -i "ndp" | grep -v grep | cut -c1-150 | head -6
free -g | sed -n 2p; df -BG --output=avail,target /home /mnt/evo | tail -2; nproc
