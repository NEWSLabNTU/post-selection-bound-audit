nvidia-smi --query-gpu=index,name,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1017-09 deploy on 133: create /var/tmp/thsxw_dense08_root_20261211 (root partition) with runtime/ and checkpoints/densetnt/, place the wrapper
# run_ledger_08_root.sh and check its digest. Starts nothing; writes nothing on /mnt/p5plus.
set -eu
N=/var/tmp/thsxw_dense08_root_20261211
echo "START $(date -Is)"
if test -e "$N"; then echo "REFUSED: $N exists"; exit 1; fi
avail=$(df -B1 --output=avail /var/tmp | tail -1 | tr -d " "); echo "AVAIL_ROOT_B $avail"
if [ "$avail" -lt 100000000000 ]; then echo "REFUSED: root partition below 100 GB"; exit 1; fi
mkdir -m 700 "$N"; mkdir "$N/runtime" "$N/checkpoints" "$N/checkpoints/densetnt"
base64 -d > "$N/run_ledger_08_root.sh" <<'B64'
IyEvYmluL2Jhc2gKc2V0IC1ldQpXPS9tbnQvcDVwbHVzL3Roc3h3L25kcG5ldF9kZW5zZXRudF9l
dmFscHJlcF8yMDI2MTIwMwpOPS92YXIvdG1wL3Roc3h3X2RlbnNlMDhfcm9vdF8yMDI2MTIxMQpN
T0RFTD0kMTsgU0VFRD0kMjsgREVWSUNFPSR7MzotY3VkYTowfQpjYXNlICIkTU9ERUwiIGluIGRl
bnNldG50KSBOQU1FPWxhc3QucHQ7OyBuZHBuZXQpIE5BTUU9ZXBvY2gzMi5ja3B0OzsgKikgZXhp
dCAyOzsgZXNhYwpjYXNlICIkU0VFRCIgaW4gMjAyNjEwMDZ8MjAyNjEwMDd8MjAyNjEwMDgpIDs7
ICopIGV4aXQgMjs7IGVzYWMKZXhwb3J0IFRNUERJUj0iJE4vcnVudGltZSIgWERHX0NBQ0hFX0hP
TUU9IiROL3J1bnRpbWUiIFhER19DT05GSUdfSE9NRT0iJE4vcnVudGltZSIgTVBMQ09ORklHRElS
PSIkTi9ydW50aW1lIiBUT1JDSF9IT01FPSIkTi9ydW50aW1lIiBDVURBX0NBQ0hFX1BBVEg9IiRO
L3J1bnRpbWUiCmV4cG9ydCBQWVRIT05ET05UV1JJVEVCWVRFQ09ERT0xIE9NUF9OVU1fVEhSRUFE
Uz0xIE9QRU5CTEFTX05VTV9USFJFQURTPTEgTUtMX05VTV9USFJFQURTPTEKY2QgIiRXL2VudHJ5
X3MwOCIKZXhlYyAiJFcvdmVudi9iaW4vcHl0aG9uIiAtQiBwcmVkaWN0X2xlZGdlcl8xMzMucHkg
LS1tb2RlbCAiJE1PREVMIiAtLXNlZWQgIiRTRUVEIiAtLWNoZWNrcG9pbnQgIiROL2NoZWNrcG9p
bnRzLyRNT0RFTC8kU0VFRC8kTkFNRSIgLS1pbnB1dHMgIiRXL25hdGl2ZV92MSIgLS1vdXRwdXQg
IiROL2xlZGdlcl8ke01PREVMfV8ke1NFRUR9IiAtLWRldmljZSAiJERFVklDRSIK
B64
echo "a3ee0ecddba5dd8b0cf37a18779bdc90aa25f86c9ec2243dcf78cddf054505ba  $N/run_ledger_08_root.sh" | sha256sum -c
bash -n "$N/run_ledger_08_root.sh" && echo "WRAPPER_BASH_N_OK"
ls -la "$N" "$N/checkpoints/densetnt"; stat -c "MODE %a %U:%G %n" "$N"
df -B1 /var/tmp /mnt/p5plus
echo "END $(date -Is)"
