#!/bin/bash
# CL968 round 22 on 241: read-only diagnosis of the 10 records round 21 left unclassified (supplement 07 section 3
# item 5: stop and report; no rerun, no parameter change). Writes only inputs/s07_slotdiag.py, run/slotdiag.json and
# run/slotdiag.out under /home/thsxw/cl968_h5rehearsal. Reads the new H5 and the current dev H5 (read-only; only the
# 10 records named in run/compare.json); first checks that the dev H5 directory listing still equals run/devdir_pre.txt.
# Output passes fm after an on-server self-test.
set -u
export LC_ALL=C
T=/home/thsxw/cl968_h5rehearsal; J=$T/run
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
DH=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'; echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
  echo "== free -g"; free -g 2>&1; echo "== load"; cat /proc/loadavg; echo "== df /home"; df -h /home | tail -1; } | fm
[ -e "$J/job_end.txt" ] || { echo "STOP: job not ended"; exit 4; }
for f in "$T/inputs/s07_slotdiag.py" "$J/slotdiag.json" "$J/slotdiag.out"; do
  [ -e "$f" ] && { echo "STOP: $f exists"; exit 4; }; done

base64 -d > "$T/inputs/s07_slotdiag.py" <<'B64_S07_SLOTDIAG_PY'
IiIiQ0w5Njggc3VwcGxlbWVudCAwNywgcmVhZC1vbmx5IGRpYWdub3NpcyBvZiB0aGUgcmVjb3Jk
cyBzMDdfY29tcGFyZS5weSBsZWZ0IHVuY2xhc3NpZmllZCAobm8gcmVydW4sIG5vIG5ldyBidWls
ZCkuCnVzYWdlOiBweXRob24gLUkgLUIgczA3X3Nsb3RkaWFnLnB5IC0tY29tcGFyZS1qc29uIHJ1
bi9jb21wYXJlLmpzb24gLS1uZXctaDUgSDUgLS1uZXctcHJvdiBKU09OTCAtLWRldi1oNSBINQog
ICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAtLWRldi1wcm92IEpTT05MIC0tb3V0
LWpzb24gT1VUCkZvciBldmVyeSByZWNvcmQgaW4gY29tcGFyZS5qc29uIHVuY2xhc3NpZmllZF9y
ZWNvcmRfaWRzX2ZpcnN0NTAsIGZyb20gcHJvdmVuYW5jZSBzbG90X29iamVjdF9pZHMgYW5kIHRo
ZSB0d28gcmVjb3JkczoKICBuX3ZhbGlkX3Nsb3RzIGRldiAvIG5ldzsgc2xvdCBwb3NpdGlvbnMg
d2hvc2Ugb2JqZWN0IGlkIGRpZmZlcnM7IHdoZXRoZXIgdGhlIHZhbGlkIGlkIHNldHMgYXJlIGVx
dWFsOyBpZHMgb25seSBpbiBkZXYgLwogIG9ubHkgaW4gbmV3OwogIG9ial90cmFqc19tYXNrW3Ns
b3QsIC0xXSAodmFsaWRpdHkgYXQgdGhlIGxhc3QgaGlzdG9yeSBmcmFtZSkgYXQgdGhlIGRpZmZl
cmluZyBzbG90cywgZGV2IGFuZCBuZXc6IHRoZSB3cml0ZXIgZ2l2ZXMKICBldmVyeSBvYmplY3Qg
aW52YWxpZCBhdCB0aGF0IGZyYW1lIGRpc3RhbmNlIDFlMTAgYmVmb3JlIHRoZSBhcmdzb3J0IChi
YXNlX2RhdGFzZXRfcHJvdmVuYW5jZV9jbDEzMy5weSBsaW5lcyA2MjctNjMwKSwKICBzbyBhIGRp
ZmZlcmluZyBzbG90IHdob3NlIG9iamVjdCBpcyBpbnZhbGlkIHRoZXJlIGluIGJvdGggcmVjb3Jk
cyBzaXRzIGluIGEgZGlzdGFuY2UgdGllOwogIHdoZXRoZXIgZXZlcnkgc2xvdCB2YWxpZCBhdCB0
aGUgbGFzdCBoaXN0b3J5IGZyYW1lIGhvbGRzIHRoZSBzYW1lIGlkIGluIGRldiBhbmQgbmV3Owog
IGZvciBldmVyeSBpZCBwcmVzZW50IGluIGJvdGgsIHdoZXRoZXIgaXRzIHNsb3Qgcm93cyBhcmUg
ZWxlbWVudC13aXNlIGVxdWFsIChOYU4gPT0gTmFOKSBpbiBvYmpfdHJhanMsIG9ial90cmFqc19t
YXNrLAogIG9ial90cmFqc19wb3MsIG9ial90cmFqc19sYXN0X3Bvcywgb2JqX3RyYWpzX2Z1dHVy
ZV9zdGF0ZSwgb2JqX3RyYWpzX2Z1dHVyZV9tYXNrIChwZXIgZmllbGQ6IG9iamVjdHMgbm90IGVx
dWFsKTsKICB3aGV0aGVyIGV2ZXJ5IG90aGVyIGZpZWxkIG9mIHRoZSByZWNvcmQgaXMgZXF1YWwu
ClByaW50cyBhbmQgc3RvcmVzIGJvb2xlYW5zLCBjb3VudHMsIHNsb3QgaW5kaWNlcyBhbmQgcmVj
b3JkIGlkZW50aXRpZXMgb25seTsgbmV2ZXIgYSB2YWx1ZS4gV3JpdGVzIG9ubHkgT1VULgoiIiIK
aW1wb3J0IGFyZ3BhcnNlLCBjb2xsZWN0aW9ucywganNvbiwgb3MsIHN5cwoKaW1wb3J0IGg1cHkK
aW1wb3J0IG51bXB5IGFzIG5wCgphcCA9IGFyZ3BhcnNlLkFyZ3VtZW50UGFyc2VyKCkKZm9yIGEg
aW4gKCctLWNvbXBhcmUtanNvbicsICctLW5ldy1oNScsICctLW5ldy1wcm92JywgJy0tZGV2LWg1
JywgJy0tZGV2LXByb3YnLCAnLS1vdXQtanNvbicpOgogICAgYXAuYWRkX2FyZ3VtZW50KGEsIHJl
cXVpcmVkPVRydWUpCkEgPSBhcC5wYXJzZV9hcmdzKCkKaWYgb3MucGF0aC5sZXhpc3RzKEEub3V0
X2pzb24pOgogICAgcHJpbnQoJ1NUT1A6IG91dHB1dCBleGlzdHMnKTsgc3lzLmV4aXQoMikKU0xP
VF9GSUVMRFMgPSAoJ29ial90cmFqcycsICdvYmpfdHJhanNfbWFzaycsICdvYmpfdHJhanNfcG9z
JywgJ29ial90cmFqc19sYXN0X3BvcycsICdvYmpfdHJhanNfZnV0dXJlX3N0YXRlJywKICAgICAg
ICAgICAgICAgJ29ial90cmFqc19mdXR1cmVfbWFzaycpCmtleXMgPSBbdHVwbGUoaykgZm9yIGsg
aW4ganNvbi5sb2FkKG9wZW4oQS5jb21wYXJlX2pzb24sIGVuY29kaW5nPSd1dGYtOCcpKVsndW5j
bGFzc2lmaWVkX3JlY29yZF9pZHNfZmlyc3Q1MCddXQp3YW50ID0gc2V0KGtleXMpCgoKZGVmIHBy
b3YocCk6CiAgICBvdXQgPSB7fQogICAgZm9yIGxpbmUgaW4gb3BlbihwLCBlbmNvZGluZz0ndXRm
LTgnKToKICAgICAgICBkID0ganNvbi5sb2FkcyhsaW5lKQogICAgICAgIGsgPSAoZFsnc2NlbmFy
aW9faWQnXSwgZFsnY2VudGVyX29iamVjdHNfaWQnXSkKICAgICAgICBpZiBrIGluIHdhbnQ6CiAg
ICAgICAgICAgIG91dFtrXSA9IGQKICAgIHJldHVybiBvdXQKCgpkZWYgZXEoYSwgYik6CiAgICBh
LCBiID0gbnAuYXNhcnJheShhKSwgbnAuYXNhcnJheShiKQogICAgaWYgYS5zaGFwZSAhPSBiLnNo
YXBlIG9yIGEuZHR5cGUgIT0gYi5kdHlwZToKICAgICAgICByZXR1cm4gRmFsc2UKICAgIGlmIGEu
ZHR5cGUua2luZCA9PSAnZic6CiAgICAgICAgcmV0dXJuIGJvb2wobnAuYWxsKChhID09IGIpIHwg
KG5wLmlzbmFuKGEpICYgbnAuaXNuYW4oYikpKSkKICAgIHJldHVybiBib29sKG5wLmFsbChhID09
IGIpKQoKCnBkXywgcG4gPSBwcm92KEEuZGV2X3Byb3YpLCBwcm92KEEubmV3X3Byb3YpCnJvd3Ms
IHRvdCA9IFtdLCBjb2xsZWN0aW9ucy5Db3VudGVyKCkKd2l0aCBoNXB5LkZpbGUoQS5kZXZfaDUs
ICdyJykgYXMgZmQsIGg1cHkuRmlsZShBLm5ld19oNSwgJ3InKSBhcyBmbjoKICAgIGZvciBrIGlu
IGtleXM6CiAgICAgICAgZCwgbiA9IHBkX1trXSwgcG5ba10KICAgICAgICByZCA9IHt4OiBmZFtk
Wydncm91cF9uYW1lJ11dW3hdWygpXSBmb3IgeCBpbiBmZFtkWydncm91cF9uYW1lJ11dLmtleXMo
KX0KICAgICAgICBybiA9IHt4OiBmbltuWydncm91cF9uYW1lJ11dW3hdWygpXSBmb3IgeCBpbiBm
bltuWydncm91cF9uYW1lJ11dLmtleXMoKX0KICAgICAgICBkaSwgbmkgPSBkWydzbG90X29iamVj
dF9pZHMnXSwgblsnc2xvdF9vYmplY3RfaWRzJ10KICAgICAgICBudl9kLCBudl9uID0gZFsnbl92
YWxpZF9zbG90cyddLCBuWyduX3ZhbGlkX3Nsb3RzJ10KICAgICAgICBkaWZmX3Nsb3RzID0gW2kg
Zm9yIGkgaW4gcmFuZ2UobGVuKGRpKSkgaWYgZGlbaV0gIT0gbmlbaV1dCiAgICAgICAgbHZfZCwg
bHZfbiA9IHJkWydvYmpfdHJhanNfbWFzayddWzosIC0xXS5hc3R5cGUoYm9vbCksIHJuWydvYmpf
dHJhanNfbWFzayddWzosIC0xXS5hc3R5cGUoYm9vbCkKICAgICAgICB2ZCwgdm4gPSBzZXQoZGlb
Om52X2RdKSwgc2V0KG5pWzpudl9uXSkKICAgICAgICBib3RoID0gc29ydGVkKHZkICYgdm4pCiAg
ICAgICAgcGVyX2ZpZWxkID0gY29sbGVjdGlvbnMuQ291bnRlcigpCiAgICAgICAgb2JqX2FsbF9l
cXVhbCA9IDAKICAgICAgICBmb3Igb2lkIGluIGJvdGg6CiAgICAgICAgICAgIGksIGogPSBkaS5p
bmRleChvaWQpLCBuaS5pbmRleChvaWQpCiAgICAgICAgICAgIG9rID0gVHJ1ZQogICAgICAgICAg
ICBmb3IgZiBpbiBTTE9UX0ZJRUxEUzoKICAgICAgICAgICAgICAgIGlmIGYgbm90IGluIHJkIG9y
IGYgbm90IGluIHJuOgogICAgICAgICAgICAgICAgICAgIHBlcl9maWVsZFtmICsgJyAoZmllbGQg
YWJzZW50KSddICs9IDEKICAgICAgICAgICAgICAgICAgICBvayA9IEZhbHNlCiAgICAgICAgICAg
ICAgICBlbGlmIG5vdCBlcShyZFtmXVtpXSwgcm5bZl1bal0pOgogICAgICAgICAgICAgICAgICAg
IHBlcl9maWVsZFtmXSArPSAxCiAgICAgICAgICAgICAgICAgICAgb2sgPSBGYWxzZQogICAgICAg
ICAgICBvYmpfYWxsX2VxdWFsICs9IG9rCiAgICAgICAgb3RoZXJzID0gc29ydGVkKGYgZm9yIGYg
aW4gc2V0KHJkKSB8IHNldChybikgaWYgZiBub3QgaW4gU0xPVF9GSUVMRFMgYW5kIChmIG5vdCBp
biByZCBvciBmIG5vdCBpbiBybiBvciBub3QgZXEocmRbZl0sIHJuW2ZdKSkpCiAgICAgICAgciA9
IHsna2V5JzogbGlzdChrKSwgJ25fdmFsaWRfc2xvdHNfZGV2JzogbnZfZCwgJ25fdmFsaWRfc2xv
dHNfbmV3JzogbnZfbiwKICAgICAgICAgICAgICdkaWZmZXJpbmdfc2xvdHMnOiBkaWZmX3Nsb3Rz
LCAnbl9kaWZmZXJpbmdfc2xvdHMnOiBsZW4oZGlmZl9zbG90cyksCiAgICAgICAgICAgICAndmFs
aWRfaWRfc2V0c19lcXVhbCc6IHZkID09IHZuLCAnaWRzX29ubHlfaW5fZGV2JzogbGVuKHZkIC0g
dm4pLCAnaWRzX29ubHlfaW5fbmV3JzogbGVuKHZuIC0gdmQpLAogICAgICAgICAgICAgJ2RpZmZl
cmluZ19zbG90c19pbnZhbGlkX2F0X2xhc3RfaGlzdG9yeV9mcmFtZV9kZXYnOiBhbGwobm90IGx2
X2RbaV0gZm9yIGkgaW4gZGlmZl9zbG90cyksCiAgICAgICAgICAgICAnZGlmZmVyaW5nX3Nsb3Rz
X2ludmFsaWRfYXRfbGFzdF9oaXN0b3J5X2ZyYW1lX25ldyc6IGFsbChub3QgbHZfbltpXSBmb3Ig
aSBpbiBkaWZmX3Nsb3RzKSwKICAgICAgICAgICAgICdzbG90c192YWxpZF9hdF9sYXN0X2ZyYW1l
X2Rldic6IGludChsdl9kWzpudl9kXS5zdW0oKSksICdzbG90c192YWxpZF9hdF9sYXN0X2ZyYW1l
X25ldyc6IGludChsdl9uWzpudl9uXS5zdW0oKSksCiAgICAgICAgICAgICAndmFsaWRfYXRfbGFz
dF9mcmFtZV9zbG90c19zYW1lX2lkcyc6IGFsbChkaVtpXSA9PSBuaVtpXSBmb3IgaSBpbiByYW5n
ZShsZW4oZGkpKSBpZiBsdl9kW2ldIG9yIGx2X25baV0pLAogICAgICAgICAgICAgJ2NvbW1vbl9p
ZHMnOiBsZW4oYm90aCksICdjb21tb25faWRzX3Jvd3NfYWxsX2VxdWFsJzogb2JqX2FsbF9lcXVh
bCwKICAgICAgICAgICAgICdjb21tb25faWRzX3Jvd3Nfbm90X2VxdWFsX2J5X2ZpZWxkJzogZGlj
dChwZXJfZmllbGQpLCAnb3RoZXJfZmllbGRzX2RpZmZlcmluZyc6IG90aGVyc30KICAgICAgICBy
b3dzLmFwcGVuZChyKQogICAgICAgIHRvdFsncmVjb3JkcyddICs9IDEKICAgICAgICB0b3RbJ3Zh
bGlkX2lkX3NldHNfZXF1YWwnXSArPSByWyd2YWxpZF9pZF9zZXRzX2VxdWFsJ10KICAgICAgICB0
b3RbJ2RpZmZlcmluZ19zbG90c19hbGxfaW52YWxpZF9hdF9sYXN0X2ZyYW1lX2JvdGgnXSArPSAo
clsnZGlmZmVyaW5nX3Nsb3RzX2ludmFsaWRfYXRfbGFzdF9oaXN0b3J5X2ZyYW1lX2RldiddCiAg
ICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAg
ICAgICAgYW5kIHJbJ2RpZmZlcmluZ19zbG90c19pbnZhbGlkX2F0X2xhc3RfaGlzdG9yeV9mcmFt
ZV9uZXcnXSkKICAgICAgICB0b3RbJ3ZhbGlkX2F0X2xhc3RfZnJhbWVfc2xvdHNfc2FtZV9pZHMn
XSArPSByWyd2YWxpZF9hdF9sYXN0X2ZyYW1lX3Nsb3RzX3NhbWVfaWRzJ10KICAgICAgICB0b3Rb
J2NvbW1vbl9pZHNfcm93c19hbGxfZXF1YWxfcmVjb3JkcyddICs9IG9ial9hbGxfZXF1YWwgPT0g
bGVuKGJvdGgpCiAgICAgICAgdG90Wydub19vdGhlcl9maWVsZF9kaWZmZXJzJ10gKz0gbm90IG90
aGVycwogICAgICAgIHByaW50KGpzb24uZHVtcHMociwgc29ydF9rZXlzPVRydWUpKQpyZXMgPSB7
J3NjaGVtYSc6ICdjbDk2OC1zMDctc2xvdGRpYWctdjEnLCAndG90YWxzJzogZGljdCh0b3QpLCAn
cmVjb3Jkcyc6IHJvd3N9CndpdGggb3BlbihBLm91dF9qc29uLCAneCcsIGVuY29kaW5nPSd1dGYt
OCcpIGFzIGY6CiAgICBqc29uLmR1bXAocmVzLCBmLCBpbmRlbnQ9MSkKcHJpbnQoJ1RPVEFMUyAl
cycgJSBqc29uLmR1bXBzKGRpY3QodG90KSwgc29ydF9rZXlzPVRydWUpKQo=
B64_S07_SLOTDIAG_PY

echo "== input digests"
BAD=0
while read -r h n; do
  g=$(sha256sum "$T/$n" 2>/dev/null | cut -c1-64)
  if [ "$g" = "$h" ]; then echo "ok   $n $g"; else echo "BAD  $n got ${g:-none} expected $h"; BAD=1; fi
done <<'SUMS'
9092936e299074113ec45176ecd5357befdf5fa582889e4bd8cf734d8f2c2c32 inputs/s07_slotdiag.py
SUMS
[ "$BAD" = 0 ] || { echo "STOP: digest mismatch"; exit 5; }
ls -l --time-style=full-iso -i "$DH" > "$T/tmp/devdir_r22.txt" 2>&1
if cmp -s "$J/devdir_pre.txt" "$T/tmp/devdir_r22.txt"; then echo "dev H5 dir listing equals devdir_pre.txt: yes"; else echo "STOP: dev H5 dir listing changed"; exit 6; fi
cd "$J" || exit 7
env -i HOME="$HOME" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= TMPDIR="$T/tmp" \
  nice -n 19 ionice -c2 -n7 "$PY" -I -B "$T/inputs/s07_slotdiag.py" --compare-json "$J/compare.json" \
  --new-h5 "$T/h5/0.h5" --new-prov "$T/h5/provenance.jsonl" --dev-h5 "$DH/0.h5" --dev-prov "$DH/provenance.jsonl" \
  --out-json "$J/slotdiag.json" > "$J/slotdiag.out" 2>&1
echo "slotdiag rc $?"
cat "$J/slotdiag.out" | fm
echo "== end $(date '+%F %T %z')"
