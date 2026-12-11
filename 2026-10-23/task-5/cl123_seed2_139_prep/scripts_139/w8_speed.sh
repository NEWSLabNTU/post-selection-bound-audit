#!/usr/bin/env bash
# CL123 W8 on 139: speed
set -u
export LC_ALL=C
SBX=/mnt/wd/thsxw/cl123_sbx
PY=/mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "=== gpu (checked first)"; nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.used,utilization.gpu --format=csv 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv 2>&1
echo "=== host"; hostname; date -Is; uptime
echo "=== df"; df -B1 /mnt/wd
AVAIL=$(df -B1 --output=avail /mnt/wd | tail -1 | tr -d ' ')
echo "avail=$AVAIL"
if [ "$AVAIL" -lt 150000000000 ]; then echo "STOP: /mnt/wd available below 150,000,000,000 B, no new content"; echo "=== end"; exit 3; fi
S=$SBX/speed_01
if [ -e "$S" ]; then echo "STOP: $S exists"; echo "=== end"; exit 3; fi
if [ ! -f /mnt/wd/thsxw/cl123_sbx/diag/order_01/s4_order/sample_manifest.jsonl ] || [ ! -f /mnt/wd/thsxw/cl123_sbx/runtime/s1/cl123-s1-139-s20261006-o20261006/runs/566cd9dde31f45b59d438d554daa9813/sample_manifest.jsonl ]; then echo "STOP: a manifest is missing"; echo "=== end"; exit 3; fi
mkdir "$S" || { echo "STOP: mkdir"; echo "=== end"; exit 3; }
base64 -d > "$S/speed_139.py" <<'B64_EOF'
aW1wb3J0IGhhc2hsaWIsIGltcG9ydGxpYiwgaW1wb3J0bGliLm1hY2hpbmVyeSwgaW1wb3J0bGli
LnV0aWwsIGpzb24sIG9zLCByYW5kb20sIHN1YnByb2Nlc3MsIHN5cywgdGltZQojIENMMTIzIEIy
IChjb3BpZWQgZnJvbSBDTDEyMSBzcGVlZC5weSwgYjcxZTY3ZDkuLi4sIGFuZCBjaGFuZ2VkIGZv
ciAxMzkpOiBvbmUgb3JkZXIgb3B0aW9uLCBmaWxlIHwgc2VlZDIuCiMgYXJndjogU1JDIFBST0og
TUFYU1RFUFMgT1JERVIgU0VFRDJfTUFOSUZFU1QgU0VFRDFfTUFOSUZFU1QKU1JDLCBFVk8sIE1B
WFNURVBTID0gc3lzLmFyZ3ZbMV0sIHN5cy5hcmd2WzJdLCBpbnQoc3lzLmFyZ3ZbM10pCk9SREVS
LCBTRUVEMl9NQU5JRkVTVCwgU0VFRDFfTUFOSUZFU1QgPSBzeXMuYXJndls0XSwgc3lzLmFyZ3Zb
NV0sIHN5cy5hcmd2WzZdClJPT1QgPSAidHJhaW4tczAyLWJhdGNoLTAwMDEtYXV0b2JvdC1mdWxs
IgpPTEQgPSAiL21udC9kaXNrMS90aHN4dy91bml0cmFqX2F2Ml92MSIKb3V0ID0geyJub3RlIjog
InRocm91Z2hwdXQgdGVzdCBvbmx5OyBub3QgYSBzdHVkeSB0cmFpbmluZyBydW4iLCAib3JkZXIi
OiBPUkRFUn0KZGVmIGVtaXQoKToKICAgIHByaW50KCJSRVNVTFRfSlNPTiAiICsganNvbi5kdW1w
cyhvdXQsIHNvcnRfa2V5cz1UcnVlKSwgZmx1c2g9VHJ1ZSkKZGVmIG1hbmlmZXN0X2tleXMocGF0
aCk6CiAgICB3aXRoIG9wZW4ocGF0aCwgInJiIikgYXMgZmg6CiAgICAgICAgcmV0dXJuIFtqc29u
LmxvYWRzKHgpWyJyZWNvcmRfa2V5Il0gZm9yIHggaW4gZmggaWYgeC5zdHJpcCgpXQpkZWYga2V5
c19zaGEoa2V5cyk6CiAgICByZXR1cm4gaGFzaGxpYi5zaGEyNTYoIlxuIi5qb2luKGtleXMpLmVu
Y29kZSgidXRmLTgiKSkuaGV4ZGlnZXN0KCkKdHJ5OgogICAgaW1wb3J0IG51bXB5IGFzIG5wLCB0
b3JjaAogICAgZnJvbSBvbWVnYWNvbmYgaW1wb3J0IE9tZWdhQ29uZgogICAgb3V0WyJ0b3JjaCJd
ID0gdG9yY2guX192ZXJzaW9uX18KICAgIHN5cy5wYXRoLmluc2VydCgwLCBTUkMpCiAgICB1bml0
cmFqID0gaW1wb3J0bGliLmltcG9ydF9tb2R1bGUoInVuaXRyYWoiKQogICAgZm9yIHNob3J0IGlu
ICgiZGF0YXNldHMiLCAibW9kZWxzIik6ICAjIHNhbWUgcm91dGUtcGFja2FnZSBhcHByb2FjaCBh
cyB0aGUgQ0wxMDcgZW50cnk6IHBhY2thZ2UgX19pbml0X18gZmlsZXMgYXJlIG5vdCBydW4KICAg
ICAgICBuYW1lID0gInVuaXRyYWouIiArIHNob3J0CiAgICAgICAgc3BlYyA9IGltcG9ydGxpYi5t
YWNoaW5lcnkuTW9kdWxlU3BlYyhuYW1lLCBOb25lLCBpc19wYWNrYWdlPVRydWUpCiAgICAgICAg
c3BlYy5zdWJtb2R1bGVfc2VhcmNoX2xvY2F0aW9ucyA9IFtvcy5wYXRoLmpvaW4oU1JDLCAidW5p
dHJhaiIsIHNob3J0KV0KICAgICAgICBtb2QgPSBpbXBvcnRsaWIudXRpbC5tb2R1bGVfZnJvbV9z
cGVjKHNwZWMpCiAgICAgICAgc3lzLm1vZHVsZXNbbmFtZV0gPSBtb2QKICAgICAgICBzZXRhdHRy
KHVuaXRyYWosIHNob3J0LCBtb2QpCiAgICBBdXRvQm90RGF0YXNldCA9IGltcG9ydGxpYi5pbXBv
cnRfbW9kdWxlKCJ1bml0cmFqLmRhdGFzZXRzLmF1dG9ib3RfZGF0YXNldCIpLkF1dG9Cb3REYXRh
c2V0CiAgICBBdXRvQm90RWdvID0gaW1wb3J0bGliLmltcG9ydF9tb2R1bGUoInVuaXRyYWoubW9k
ZWxzLmF1dG9ib3QuYXV0b2JvdCIpLkF1dG9Cb3RFZ28KZXhjZXB0IEV4Y2VwdGlvbiBhcyBlOgog
ICAgb3V0WyJpbXBvcnRfZXJyb3IiXSA9IHJlcHIoZSlbOjgwMF07IGVtaXQoKTsgc3lzLmV4aXQo
MCkKdHJ5OgogICAgaWYgT1JERVIgbm90IGluICgiZmlsZSIsICJzZWVkMiIpOgogICAgICAgIHJh
aXNlIFZhbHVlRXJyb3IoIm9yZGVyIG11c3QgYmUgZmlsZSBvciBzZWVkMiIpCiAgICBzZWVkID0g
MjAyNjEwMDYKICAgIHJhbmRvbS5zZWVkKHNlZWQpOyBucC5yYW5kb20uc2VlZChzZWVkKTsgdG9y
Y2gubWFudWFsX3NlZWQoc2VlZCkKICAgIHRvcmNoLnNldF9mbG9hdDMyX21hdG11bF9wcmVjaXNp
b24oIm1lZGl1bSIpCiAgICBiYXNlID0gT21lZ2FDb25mLmxvYWQob3MucGF0aC5qb2luKFNSQywg
InVuaXRyYWovY29uZmlncy9jb25maWcueWFtbCIpKQogICAgbWV0aG9kID0gT21lZ2FDb25mLmxv
YWQob3MucGF0aC5qb2luKFNSQywgInVuaXRyYWovY29uZmlncy9tZXRob2QvYXV0b2JvdC55YW1s
IikpCiAgICBPbWVnYUNvbmYuc2V0X3N0cnVjdChiYXNlLCBGYWxzZSk7IGJhc2UubWV0aG9kID0g
bWV0aG9kCiAgICBjZmcgPSBPbWVnYUNvbmYubWVyZ2UoYmFzZSwgbWV0aG9kKTsgT21lZ2FDb25m
LnNldF9zdHJ1Y3QoY2ZnLCBGYWxzZSkKICAgIGlmICJ2YWxfZGF0YV9wYXRoIiBpbiBjZmc6IGRl
bCBjZmdbInZhbF9kYXRhX3BhdGgiXQogICAgb3ZlcmxheSA9IHsic2VlZCI6IHNlZWQsICJkZWJ1
ZyI6IEZhbHNlLCAiZGV2aWNlcyI6IFswXSwgImNrcHRfcGF0aCI6IE5vbmUsICJsb2FkX251bV93
b3JrZXJzIjogNCwKICAgICAgICAgICAgICAgImNhY2hlX3BhdGgiOiBFVk8gKyAiL2RhdGEiLCAi
dHJhaW5fZGF0YV9wYXRoIjogWyJkYXRhLyVzL2g1X3RyYWlub3JkZXIiICUgUk9PVF0sICJtYXhf
ZGF0YV9udW0iOiBbMTU3NzJdLAogICAgICAgICAgICAgICAic3RhcnRpbmdfZnJhbWUiOiBbMF0s
ICJ1c2VfY2FjaGUiOiBUcnVlLCAib3ZlcndyaXRlX2NhY2hlIjogRmFsc2UsICJyZW1vdmVfb3V0
bGllcnMiOiBGYWxzZSwKICAgICAgICAgICAgICAgInRyYWluX2JhdGNoX3NpemUiOiAxMjgsICJs
ZWFybmluZ19yYXRlIjogMC4wMDA3NX0KICAgIGZvciBrLCB2IGluIG92ZXJsYXkuaXRlbXMoKTog
Y2ZnW2tdID0gdgogICAgY2ZnLm1ldGhvZC50cmFpbl9iYXRjaF9zaXplID0gMTI4OyBjZmcubWV0
aG9kLmxlYXJuaW5nX3JhdGUgPSAwLjAwMDc1CiAgICB0ID0gdGltZS50aW1lKCk7IGRzID0gQXV0
b0JvdERhdGFzZXQoY29uZmlnPWNmZywgaXNfdmFsaWRhdGlvbj1GYWxzZSk7IG91dFsiZGF0YXNl
dF9idWlsZF9zIl0gPSByb3VuZCh0aW1lLnRpbWUoKSAtIHQsIDIpCiAgICBvdXRbImRhdGFzZXRf
bGVuIl0gPSBsZW4oZHMpCiAgICBuID0gMAogICAgZm9yIHYgaW4gZHMuZGF0YV9sb2FkZWQudmFs
dWVzKCk6CiAgICAgICAgcCA9IHZbImg1X3BhdGgiXQogICAgICAgIGlmIHAuc3RhcnRzd2l0aChP
TEQpOgogICAgICAgICAgICB2WyJoNV9wYXRoIl0gPSBFVk8gKyBwW2xlbihPTEQpOl07IG4gKz0g
MQogICAgcGF0aHMgPSBzb3J0ZWQoc2V0KHZbImg1X3BhdGgiXSBmb3IgdiBpbiBkcy5kYXRhX2xv
YWRlZC52YWx1ZXMoKSkpCiAgICBvdXRbImg1X3BhdGhzX3JlbWFwcGVkIl0gPSBuOyBvdXRbImg1
X3BhdGhzX2FmdGVyIl0gPSBwYXRoc1s6M10KICAgIGJ1aWx0ID0gbGlzdChkcy5kYXRhX2xvYWRl
ZF9rZXlzKQogICAgb3V0WyJidWlsdF9vcmRlcl9zaGEyNTYiXSA9IGtleXNfc2hhKGJ1aWx0KQog
ICAgb3V0WyJidWlsdF9vcmRlcl9lcXVhbHNfc2VlZDFfbWFuaWZlc3QiXSA9IGJ1aWx0ID09IG1h
bmlmZXN0X2tleXMoU0VFRDFfTUFOSUZFU1QpCiAgICBpZiBPUkRFUiA9PSAic2VlZDIiOgogICAg
ICAgIGtleXMgPSBtYW5pZmVzdF9rZXlzKFNFRUQyX01BTklGRVNUKQogICAgICAgIGlmIHNvcnRl
ZChrZXlzKSAhPSBzb3J0ZWQoYnVpbHQpOgogICAgICAgICAgICByYWlzZSBWYWx1ZUVycm9yKCJ0
aGUgc2VlZC0yIG1hbmlmZXN0IGhvbGRzIG90aGVyIHNhbXBsZXMgdGhhbiB0aGUgZGF0YXNldCIp
CiAgICAgICAgZHMuZGF0YV9sb2FkZWRfa2V5cyA9IGtleXMgICMgX19nZXRpdGVtX18gcmVhZHMg
ZGF0YV9sb2FkZWRfa2V5c1tpZHhdOyB0aGUgbG9hZGVyIGJlbG93IGdvZXMgMC4uTi0xIGluIHRo
aXMgb3JkZXIKICAgIG91dFsicmVhZF9vcmRlcl9zaGEyNTYiXSA9IGtleXNfc2hhKGxpc3QoZHMu
ZGF0YV9sb2FkZWRfa2V5cykpCiAgICBmb3IgcCBpbiBwYXRoczoKICAgICAgICBmZCA9IG9zLm9w
ZW4ocCwgb3MuT19SRE9OTFkpOyBvcy5wb3NpeF9mYWR2aXNlKGZkLCAwLCAwLCBvcy5QT1NJWF9G
QURWX0RPTlRORUVEKTsgb3MuY2xvc2UoZmQpCiAgICBmYyA9IHN1YnByb2Nlc3MucnVuKFsiZmlu
Y29yZSIsICItLWJ5dGVzIiwgIi0tbm9oZWFkaW5ncyIsICItLW91dHB1dCIsICJQQUdFUyJdICsg
cGF0aHMsIHN0ZGluPXN1YnByb2Nlc3MuREVWTlVMTCwgY2FwdHVyZV9vdXRwdXQ9VHJ1ZSwgdGV4
dD1UcnVlKQogICAgb3V0WyJmaW5jb3JlX3BhZ2VzX2FmdGVyX2V2aWN0Il0gPSBmYy5zdGRvdXQu
c3BsaXQoKQogICAgbG9hZGVyID0gdG9yY2gudXRpbHMuZGF0YS5EYXRhTG9hZGVyKGRzLCBiYXRj
aF9zaXplPTEyOCwgbnVtX3dvcmtlcnM9NCwgc2h1ZmZsZT1GYWxzZSwgZHJvcF9sYXN0PUZhbHNl
LCBjb2xsYXRlX2ZuPWRzLmNvbGxhdGVfZm4pCiAgICBkZXYgPSB0b3JjaC5kZXZpY2UoImN1ZGE6
MCIpCiAgICBtb2RlbCA9IEF1dG9Cb3RFZ28oY29uZmlnPWNmZykudG8oZGV2KTsgbW9kZWwudHJh
aW4oKQogICAgb3B0ID0gdG9yY2gub3B0aW0uQWRhbShtb2RlbC5wYXJhbWV0ZXJzKCksIGxyPTAu
MDAwNzUsIGVwcz0xZS00KQogICAgZGVmIHRvX2Rldih4KToKICAgICAgICBpZiB0b3JjaC5pc190
ZW5zb3IoeCk6IHJldHVybiB4LnRvKGRldikKICAgICAgICBpZiBpc2luc3RhbmNlKHgsIGRpY3Qp
OiByZXR1cm4ge2s6IHRvX2Rldih2KSBmb3IgaywgdiBpbiB4Lml0ZW1zKCl9CiAgICAgICAgaWYg
aXNpbnN0YW5jZSh4LCBsaXN0KTogcmV0dXJuIFt0b19kZXYodikgZm9yIHYgaW4geF0KICAgICAg
ICByZXR1cm4geAogICAgcm93cywgaXQgPSBbXSwgaXRlcihsb2FkZXIpCiAgICBmb3Igc3RlcCBp
biByYW5nZShNQVhTVEVQUyk6CiAgICAgICAgdDAgPSB0aW1lLnRpbWUoKQogICAgICAgIHRyeTog
YmF0Y2ggPSBuZXh0KGl0KQogICAgICAgIGV4Y2VwdCBTdG9wSXRlcmF0aW9uOiBicmVhawogICAg
ICAgIHQxID0gdGltZS50aW1lKCkKICAgICAgICBiYXRjaCA9IHRvX2RldihiYXRjaCkKICAgICAg
ICByZXMgPSBtb2RlbChiYXRjaCkKICAgICAgICBsb3NzID0gcmVzWzFdIGlmIGlzaW5zdGFuY2Uo
cmVzLCAodHVwbGUsIGxpc3QpKSBlbHNlIHJlcwogICAgICAgIG9wdC56ZXJvX2dyYWQoc2V0X3Rv
X25vbmU9VHJ1ZSk7IGxvc3MuYmFja3dhcmQoKTsgb3B0LnN0ZXAoKTsgdG9yY2guY3VkYS5zeW5j
aHJvbml6ZSgpCiAgICAgICAgdDIgPSB0aW1lLnRpbWUoKQogICAgICAgIHJvd3MuYXBwZW5kKCh0
MSAtIHQwLCB0MiAtIHQxKSkKICAgIG91dFsic3RlcHMiXSA9IGxlbihyb3dzKQogICAgb3V0WyJw
ZWFrX21lbV9taWIiXSA9IHJvdW5kKHRvcmNoLmN1ZGEubWF4X21lbW9yeV9hbGxvY2F0ZWQoKSAv
IDIqKjIwLCAxKQogICAgYm9keSA9IHJvd3NbMzpdIGlmIGxlbihyb3dzKSA+IDYgZWxzZSByb3dz
CiAgICBpZiBib2R5OgogICAgICAgIGR3ID0gc29ydGVkKHJbMF0gZm9yIHIgaW4gYm9keSk7IGNw
ID0gc29ydGVkKHJbMV0gZm9yIHIgaW4gYm9keSkKICAgICAgICB0b3RfZCwgdG90X2MgPSBzdW0o
ZHcpLCBzdW0oY3ApCiAgICAgICAgb3V0WyJkYXRhX3dhaXRfbWVhbl9zIl0gPSByb3VuZCh0b3Rf
ZCAvIGxlbihib2R5KSwgNCk7IG91dFsiZGF0YV93YWl0X21lZGlhbl9zIl0gPSByb3VuZChkd1ts
ZW4oZHcpIC8vIDJdLCA0KQogICAgICAgIG91dFsiY29tcHV0ZV9tZWFuX3MiXSA9IHJvdW5kKHRv
dF9jIC8gbGVuKGJvZHkpLCA0KTsgb3V0WyJjb21wdXRlX21lZGlhbl9zIl0gPSByb3VuZChjcFts
ZW4oY3ApIC8vIDJdLCA0KQogICAgICAgIG91dFsiZGF0YV93YWl0X3NoYXJlIl0gPSByb3VuZCh0
b3RfZCAvICh0b3RfZCArIHRvdF9jKSwgNCkKICAgICAgICBvdXRbInNhbXBsZXNfcGVyX3NfZXhj
bF9maXJzdDMiXSA9IHJvdW5kKDEyOCAqIGxlbihib2R5KSAvICh0b3RfZCArIHRvdF9jKSwgMSkK
ICAgICAgICBvdXRbInN0ZXBfc19tZWFuX2V4Y2xfZmlyc3QzIl0gPSByb3VuZCgodG90X2QgKyB0
b3RfYykgLyBsZW4oYm9keSksIDQpCiAgICAgICAgb3V0WyJmaXJzdDNfc3RlcHMiXSA9IFtbcm91
bmQoYSwgMyksIHJvdW5kKGIsIDMpXSBmb3IgYSwgYiBpbiByb3dzWzozXV0KZXhjZXB0IEV4Y2Vw
dGlvbiBhcyBlOgogICAgaW1wb3J0IHRyYWNlYmFjawogICAgb3V0WyJlcnJvciJdID0gcmVwcihl
KVs6ODAwXTsgb3V0WyJ0cmFjZWJhY2tfdGFpbCJdID0gdHJhY2ViYWNrLmZvcm1hdF9leGMoKVst
MTUwMDpdCmVtaXQoKQo=
B64_EOF
sha256sum "$S/speed_139.py"
cd "$S" || exit 3
echo "=== run 1: order file (ABBA)"
echo "--- pressure/io"; cat /proc/pressure/io; echo "--- loadavg"; cat /proc/loadavg
echo "--- diskstats sda sdb"; grep -E ' sd[ab] ' /proc/diskstats
echo "--- other users' processes (ps only, top 15 by cpu)"; ps -eo user,pid,pcpu,pmem,etime,stat,comm --sort=-pcpu | awk -v me="$(id -un)" 'NR==1 || $1 != me' | head -16
echo "--- D-state processes (any user)"; ps -eo user,pid,stat,comm | awk '$3 ~ /^D/' | head -20
used=$(nvidia-smi --id=0 --query-gpu=memory.used --format=csv,noheader,nounits 2>/dev/null | tr -d ' ')
uuid=$(nvidia-smi --id=0 --query-gpu=uuid --format=csv,noheader 2>/dev/null | tr -d ' ')
napps=$(nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader 2>/dev/null | tr -d ' ' | grep -c "^$uuid$")
echo "gpu0 used_mib=$used compute_apps=$napps"
GPU_IDLE=0; if [ -n "$used" ] && [ "$used" -lt 1000 ] && [ "$napps" -eq 0 ]; then GPU_IDLE=1; fi
if [ "$GPU_IDLE" != 1 ]; then echo "SKIP run 1: GPU0 not idle"; else
  echo "--- fincore before"; fincore /mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5 2>&1
  CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=0 PYTHONHASHSEED=20261006 CUBLAS_WORKSPACE_CONFIG=:4096:8 \
    PYTHONPATH="/mnt/wd/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/wd/thsxw/unitraj_av2_v1/repos/ScenarioNet" timeout 1500 "$PY" -B -s "$S/speed_139.py" "/mnt/wd/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch" "/mnt/wd/thsxw/unitraj_av2_v1" 124 file /mnt/wd/thsxw/cl123_sbx/diag/order_01/s4_order/sample_manifest.jsonl /mnt/wd/thsxw/cl123_sbx/runtime/s1/cl123-s1-139-s20261006-o20261006/runs/566cd9dde31f45b59d438d554daa9813/sample_manifest.jsonl \
    < /dev/null > "$S/run1_file.out" 2> "$S/run1_file.err"
  echo "speed_rc=$?"
  grep '^RESULT_JSON' "$S/run1_file.out"; echo "--- stderr tail"; tail -8 "$S/run1_file.err"
fi
echo "=== run 2: order seed2 (ABBA)"
echo "--- pressure/io"; cat /proc/pressure/io; echo "--- loadavg"; cat /proc/loadavg
echo "--- diskstats sda sdb"; grep -E ' sd[ab] ' /proc/diskstats
echo "--- other users' processes (ps only, top 15 by cpu)"; ps -eo user,pid,pcpu,pmem,etime,stat,comm --sort=-pcpu | awk -v me="$(id -un)" 'NR==1 || $1 != me' | head -16
echo "--- D-state processes (any user)"; ps -eo user,pid,stat,comm | awk '$3 ~ /^D/' | head -20
used=$(nvidia-smi --id=0 --query-gpu=memory.used --format=csv,noheader,nounits 2>/dev/null | tr -d ' ')
uuid=$(nvidia-smi --id=0 --query-gpu=uuid --format=csv,noheader 2>/dev/null | tr -d ' ')
napps=$(nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader 2>/dev/null | tr -d ' ' | grep -c "^$uuid$")
echo "gpu0 used_mib=$used compute_apps=$napps"
GPU_IDLE=0; if [ -n "$used" ] && [ "$used" -lt 1000 ] && [ "$napps" -eq 0 ]; then GPU_IDLE=1; fi
if [ "$GPU_IDLE" != 1 ]; then echo "SKIP run 2: GPU0 not idle"; else
  echo "--- fincore before"; fincore /mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5 2>&1
  CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=0 PYTHONHASHSEED=20261006 CUBLAS_WORKSPACE_CONFIG=:4096:8 \
    PYTHONPATH="/mnt/wd/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/wd/thsxw/unitraj_av2_v1/repos/ScenarioNet" timeout 1500 "$PY" -B -s "$S/speed_139.py" "/mnt/wd/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch" "/mnt/wd/thsxw/unitraj_av2_v1" 124 seed2 /mnt/wd/thsxw/cl123_sbx/diag/order_01/s4_order/sample_manifest.jsonl /mnt/wd/thsxw/cl123_sbx/runtime/s1/cl123-s1-139-s20261006-o20261006/runs/566cd9dde31f45b59d438d554daa9813/sample_manifest.jsonl \
    < /dev/null > "$S/run2_seed2.out" 2> "$S/run2_seed2.err"
  echo "speed_rc=$?"
  grep '^RESULT_JSON' "$S/run2_seed2.out"; echo "--- stderr tail"; tail -8 "$S/run2_seed2.err"
fi
echo "=== run 3: order seed2 (ABBA)"
echo "--- pressure/io"; cat /proc/pressure/io; echo "--- loadavg"; cat /proc/loadavg
echo "--- diskstats sda sdb"; grep -E ' sd[ab] ' /proc/diskstats
echo "--- other users' processes (ps only, top 15 by cpu)"; ps -eo user,pid,pcpu,pmem,etime,stat,comm --sort=-pcpu | awk -v me="$(id -un)" 'NR==1 || $1 != me' | head -16
echo "--- D-state processes (any user)"; ps -eo user,pid,stat,comm | awk '$3 ~ /^D/' | head -20
used=$(nvidia-smi --id=0 --query-gpu=memory.used --format=csv,noheader,nounits 2>/dev/null | tr -d ' ')
uuid=$(nvidia-smi --id=0 --query-gpu=uuid --format=csv,noheader 2>/dev/null | tr -d ' ')
napps=$(nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader 2>/dev/null | tr -d ' ' | grep -c "^$uuid$")
echo "gpu0 used_mib=$used compute_apps=$napps"
GPU_IDLE=0; if [ -n "$used" ] && [ "$used" -lt 1000 ] && [ "$napps" -eq 0 ]; then GPU_IDLE=1; fi
if [ "$GPU_IDLE" != 1 ]; then echo "SKIP run 3: GPU0 not idle"; else
  echo "--- fincore before"; fincore /mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5 2>&1
  CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=0 PYTHONHASHSEED=20261006 CUBLAS_WORKSPACE_CONFIG=:4096:8 \
    PYTHONPATH="/mnt/wd/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/wd/thsxw/unitraj_av2_v1/repos/ScenarioNet" timeout 1500 "$PY" -B -s "$S/speed_139.py" "/mnt/wd/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch" "/mnt/wd/thsxw/unitraj_av2_v1" 124 seed2 /mnt/wd/thsxw/cl123_sbx/diag/order_01/s4_order/sample_manifest.jsonl /mnt/wd/thsxw/cl123_sbx/runtime/s1/cl123-s1-139-s20261006-o20261006/runs/566cd9dde31f45b59d438d554daa9813/sample_manifest.jsonl \
    < /dev/null > "$S/run3_seed2.out" 2> "$S/run3_seed2.err"
  echo "speed_rc=$?"
  grep '^RESULT_JSON' "$S/run3_seed2.out"; echo "--- stderr tail"; tail -8 "$S/run3_seed2.err"
fi
echo "=== run 4: order file (ABBA)"
echo "--- pressure/io"; cat /proc/pressure/io; echo "--- loadavg"; cat /proc/loadavg
echo "--- diskstats sda sdb"; grep -E ' sd[ab] ' /proc/diskstats
echo "--- other users' processes (ps only, top 15 by cpu)"; ps -eo user,pid,pcpu,pmem,etime,stat,comm --sort=-pcpu | awk -v me="$(id -un)" 'NR==1 || $1 != me' | head -16
echo "--- D-state processes (any user)"; ps -eo user,pid,stat,comm | awk '$3 ~ /^D/' | head -20
used=$(nvidia-smi --id=0 --query-gpu=memory.used --format=csv,noheader,nounits 2>/dev/null | tr -d ' ')
uuid=$(nvidia-smi --id=0 --query-gpu=uuid --format=csv,noheader 2>/dev/null | tr -d ' ')
napps=$(nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader 2>/dev/null | tr -d ' ' | grep -c "^$uuid$")
echo "gpu0 used_mib=$used compute_apps=$napps"
GPU_IDLE=0; if [ -n "$used" ] && [ "$used" -lt 1000 ] && [ "$napps" -eq 0 ]; then GPU_IDLE=1; fi
if [ "$GPU_IDLE" != 1 ]; then echo "SKIP run 4: GPU0 not idle"; else
  echo "--- fincore before"; fincore /mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5 2>&1
  CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=0 PYTHONHASHSEED=20261006 CUBLAS_WORKSPACE_CONFIG=:4096:8 \
    PYTHONPATH="/mnt/wd/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/wd/thsxw/unitraj_av2_v1/repos/ScenarioNet" timeout 1500 "$PY" -B -s "$S/speed_139.py" "/mnt/wd/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch" "/mnt/wd/thsxw/unitraj_av2_v1" 124 file /mnt/wd/thsxw/cl123_sbx/diag/order_01/s4_order/sample_manifest.jsonl /mnt/wd/thsxw/cl123_sbx/runtime/s1/cl123-s1-139-s20261006-o20261006/runs/566cd9dde31f45b59d438d554daa9813/sample_manifest.jsonl \
    < /dev/null > "$S/run4_file.out" 2> "$S/run4_file.err"
  echo "speed_rc=$?"
  grep '^RESULT_JSON' "$S/run4_file.out"; echo "--- stderr tail"; tail -8 "$S/run4_file.err"
fi
echo "=== after"
echo "--- pressure/io"; cat /proc/pressure/io; echo "--- loadavg"; cat /proc/loadavg
echo "--- diskstats sda sdb"; grep -E ' sd[ab] ' /proc/diskstats
echo "--- other users' processes (ps only, top 15 by cpu)"; ps -eo user,pid,pcpu,pmem,etime,stat,comm --sort=-pcpu | awk -v me="$(id -un)" 'NR==1 || $1 != me' | head -16
echo "--- D-state processes (any user)"; ps -eo user,pid,stat,comm | awk '$3 ~ /^D/' | head -20
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv 2>&1
ls -la "$S"; du -sb "$S"
echo "=== end"
