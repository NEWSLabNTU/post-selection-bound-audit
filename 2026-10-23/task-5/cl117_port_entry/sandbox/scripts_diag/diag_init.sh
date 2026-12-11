#!/usr/bin/env bash
# CL117 diagnostic only: initial model state on 241, three variants; writes only under /mnt/evo/thsxw/cl117_dev/diag/init_01
set -u
export LC_ALL=C
DEV=/mnt/evo/thsxw/cl117_dev
D=$DEV/code/rev11_a01
P=$DEV/payload/p_seg_241_a01.json
PSHA=cd2753b0810dde3d4e3ab02960bf2a4fc60c5c12be0f30550c492c25317884d0
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
OUT=$DEV/diag/init_01
echo "=== gpu (checked first)"; nvidia-smi --query-gpu=index,pci.bus_id,memory.used --format=csv; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
AVAIL=$(df -B1 --output=avail /mnt/evo | tail -1 | tr -d ' '); echo "avail=$AVAIL"
if [ "$AVAIL" -lt 50000000000 ]; then echo "STOP low"; echo "=== end"; exit 3; fi
if [ -e "$OUT" ]; then echo "STOP: $OUT exists"; echo "=== end"; exit 3; fi
echo "=== cpu"; grep -m1 "model name" /proc/cpuinfo; grep -m1 -o -w "avx512f\|avx512_bf16\|amx_tile" /proc/cpuinfo | sort -u | tr '\n' ' '; echo; nproc
mkdir -p "$OUT"
base64 -d > "$OUT/diag_init.py" <<'B64_EOF'
IiIiQ0wxMTcgZGlhZ25vc3RpYyBvbmx5ICgyNDEgc2FuZGJveCk6IHJlYnVpbGQgdGhlIGluaXRp
YWwgbW9kZWwgdGhlIHdheSB0aGUgcmV2MTEgZW50cnkgZG9lcywgc2F2ZSBpdCB0aGUgd2F5IHRo
ZSBlbnRyeSBkb2VzLCBhbmQgcHJpbnQKU0hBLTI1NnMuICBDaGFuZ2VzIG5vIHNldHRpbmcgb2Yg
YW55IHJ1bjsgaXQgaXMgbm90IGEgdHJhaW5pbmcgcnVuLiAgYXJndjogREVQTE9ZX0RJUiBQQVlM
T0FEIFBBWUxPQURfU0hBIE9VVF9ESVIgVkFSSUFOVApWQVJJQU5UOiBlbnRyeSAoQ1VEQSBpbml0
aWFsaXplZCBiZXR3ZWVuIHNlZWRpbmcgYW5kIHRoZSBtb2RlbCwgYXMgY2hlY2tfZ3B1X2J1cyBk
b2VzKSB8IG5vY3VkYSAobm8gQ1VEQSBhdCBhbGwpLiIiIgppbXBvcnQgaGFzaGxpYgppbXBvcnQg
anNvbgppbXBvcnQgb3MKaW1wb3J0IHN5cwoKZGVwbG95LCBwYXlsb2FkX3BhdGgsIHBheWxvYWRf
c2hhLCBvdXRfZGlyLCB2YXJpYW50ID0gc3lzLmFyZ3ZbMTo2XQpzeXMucGF0aC5pbnNlcnQoMCwg
ZGVwbG95KQp3aXRoIG9wZW4ocGF5bG9hZF9wYXRoLCAncmInKSBhcyBoYW5kbGU6CiAgICBkYXRh
ID0gaGFuZGxlLnJlYWQoKQphc3NlcnQgaGFzaGxpYi5zaGEyNTYoZGF0YSkuaGV4ZGlnZXN0KCkg
PT0gcGF5bG9hZF9zaGEKdmFsdWVzID0ganNvbi5sb2FkcyhkYXRhKVsnZmllbGRzJ10KaW1wb3J0
IGVudHJ5X2J1ZGdldCAgIyBub3FhOiBFNDAyCmltcG9ydCBlbnRyeV9kZXRlcm1pbmlzbSAgIyBu
b3FhOiBFNDAyCmltcG9ydCB0cmFpbl9lbnRyeSAgIyBub3FhOiBFNDAyCgpydCA9IHRyYWluX2Vu
dHJ5LmxvYWRfcnVudGltZSh2YWx1ZXMpCnRvcmNoID0gcnQudG9yY2gKb3V0ID0geyd2YXJpYW50
JzogdmFyaWFudCwgJ2NwdV9jYXBhYmlsaXR5JzogdG9yY2guYmFja2VuZHMuY3B1LmdldF9jcHVf
Y2FwYWJpbGl0eSgpLCAndG9yY2gnOiB0b3JjaC5fX3ZlcnNpb25fXywKICAgICAgICdBVEVOX0NQ
VV9DQVBBQklMSVRZJzogb3MuZW52aXJvbi5nZXQoJ0FURU5fQ1BVX0NBUEFCSUxJVFknKSwgJ21r
bCc6IHRvcmNoLmJhY2tlbmRzLm1rbC5pc19hdmFpbGFibGUoKSwgJ251bV90aHJlYWRzJzogdG9y
Y2guZ2V0X251bV90aHJlYWRzKCl9CmVudHJ5X2RldGVybWluaXNtLmVuYWJsZV9zdHJpY3RfZGV0
ZXJtaW5pc20odG9yY2gpCnRvcmNoLnNldF9mbG9hdDMyX21hdG11bF9wcmVjaXNpb24odmFsdWVz
WydmbG9hdDMyX21hdG11bF9wcmVjaXNpb24nXSkKb3V0WydzZWVkZWQnXSA9IGVudHJ5X2RldGVy
bWluaXNtLnNlZWRfYWxsKHZhbHVlc1snc2VlZCddLCB0b3JjaCwgcnQubnAsIHJ0LnBsKQppZiB2
YXJpYW50ID09ICdlbnRyeSc6CiAgICBwcm9wcyA9IHRvcmNoLmN1ZGEuZ2V0X2RldmljZV9wcm9w
ZXJ0aWVzKDApCiAgICBvdXRbJ2N1ZGEnXSA9IHsnbmFtZSc6IHByb3BzLm5hbWUsICdidXMnOiAn
JTA4WDolMDJYOiUwMlguMCcgJSAocHJvcHMucGNpX2RvbWFpbl9pZCwgcHJvcHMucGNpX2J1c19p
ZCwgcHJvcHMucGNpX2RldmljZV9pZCl9CmNmZyA9IHRyYWluX2VudHJ5LnJlc29sdmVfbW9kZWxf
Y29uZmlnKHJ0LCB2YWx1ZXMpCm1vZGVsID0gcnQuYnVpbGRfbW9kZWwoY2ZnKQpvdXRbJ3RvcmNo
X3N0YXRlX2FmdGVyX21vZGVsJ10gPSBlbnRyeV9kZXRlcm1pbmlzbS50b3JjaF9zdGF0ZV9zaGEo
dG9yY2gpCm9zLm1ha2VkaXJzKG9zLnBhdGguam9pbihvdXRfZGlyLCB2YXJpYW50KSwgZXhpc3Rf
b2s9RmFsc2UpCnBhdGggPSBvcy5wYXRoLmpvaW4ob3V0X2RpciwgdmFyaWFudCwgJ2luaXRpYWxf
bW9kZWxfc3RhdGUucHQnKQplbnRyeV9idWRnZXQuc2F2ZV9zdGF0ZV9ib3VuZGVkKHRvcmNoLCBt
b2RlbC5zdGF0ZV9kaWN0KCksIHBhdGgsIHZhbHVlc1snYnVkZ2V0X3NhdmVfaGFyZF9saW1pdF9i
eXRlcyddLCBOb25lKQp3aXRoIG9wZW4ocGF0aCwgJ3JiJykgYXMgaGFuZGxlOgogICAgb3V0Wydp
bml0aWFsX21vZGVsX3N0YXRlX3NoYTI1NiddID0gaGFzaGxpYi5zaGEyNTYoaGFuZGxlLnJlYWQo
KSkuaGV4ZGlnZXN0KCkKcGFyYW1zID0ge30KZm9yIG5hbWUsIHRlbnNvciBpbiBtb2RlbC5zdGF0
ZV9kaWN0KCkuaXRlbXMoKToKICAgIHBhcmFtc1tuYW1lXSA9IGhhc2hsaWIuc2hhMjU2KHRlbnNv
ci5kZXRhY2goKS5jcHUoKS5jb250aWd1b3VzKCkubnVtcHkoKS50b2J5dGVzKCkpLmhleGRpZ2Vz
dCgpCm91dFsncGFyYW1fYnl0ZXNfc2hhMjU2J10gPSBoYXNobGliLnNoYTI1Nihqc29uLmR1bXBz
KHBhcmFtcywgc29ydF9rZXlzPVRydWUpLmVuY29kZSgpKS5oZXhkaWdlc3QoKQp3aXRoIG9wZW4o
b3MucGF0aC5qb2luKG91dF9kaXIsIHZhcmlhbnQsICdwYXJhbV9zaGEuanNvbicpLCAneCcsIGVu
Y29kaW5nPSd1dGYtOCcpIGFzIGhhbmRsZToKICAgIGpzb24uZHVtcChwYXJhbXMsIGhhbmRsZSwg
c29ydF9rZXlzPVRydWUsIGluZGVudD0wKQpwcmludCgnRElBRyAnICsganNvbi5kdW1wcyhvdXQs
IHNvcnRfa2V5cz1UcnVlKSwgZmx1c2g9VHJ1ZSkK
B64_EOF
sha256sum "$OUT/diag_init.py"
used=$(nvidia-smi --id=1 --query-gpu=memory.used --format=csv,noheader,nounits | tr -d ' ')
uuid=$(nvidia-smi --id=1 --query-gpu=uuid --format=csv,noheader | tr -d ' ')
napps=$(nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader | tr -d ' ' | grep -c "^$uuid$")
cd "$DEV"
COMMON="PYTHONHASHSEED=20261006 CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet"
if [ "$used" -lt 1000 ] && [ "$napps" -eq 0 ]; then
  echo "=== variant entry (GPU1 idle: used=$used apps=$napps)"
  env -u PYTHONPATH $COMMON CUDA_VISIBLE_DEVICES=1 "$PY" -B "$OUT/diag_init.py" "$D" "$P" "$PSHA" "$OUT" entry < /dev/null 2>&1 | grep -E "^DIAG|Error|error" | tail -5
else echo "=== variant entry skipped: GPU1 not idle (used=$used apps=$napps)"; fi
echo "=== variant nocuda"
env -u PYTHONPATH $COMMON CUDA_VISIBLE_DEVICES= "$PY" -B "$OUT/diag_init.py" "$D" "$P" "$PSHA" "$OUT" nocuda < /dev/null 2>&1 | grep -E "^DIAG|Error|error" | tail -5
for cap in avx2 default; do
  echo "=== variant nocuda_$cap (ATEN_CPU_CAPABILITY=$cap, diagnostic only)"
  env -u PYTHONPATH $COMMON CUDA_VISIBLE_DEVICES= ATEN_CPU_CAPABILITY=$cap "$PY" -B "$OUT/diag_init.py" "$D" "$P" "$PSHA" "$OUT" nocuda_$cap < /dev/null 2>&1 | grep -E "^DIAG|Error|error" | tail -5
done
du -sb "$OUT"
echo "=== end"
