nvidia-smi
cd /home/thsxw/wf_train; V=/home/thsxw/cl464/venv310/bin/python
mkdir -p /tmp3/thsxw_wf/gates
$V -B tools/make_frozen.py /home/thsxw/wf_train/entry /home/thsxw/wf_train/frozen g0001 train-s02-batch-0001-wayformer-full-a2 | cut -c1-600
$V -c "import json;json.dump(list(range(15772)),open('/home/thsxw/wf_train/frozen/gate_indices_0001_all.json','w'))"
base64 -d > /home/thsxw/wf_train/tools/compare_gate.py <<'B64EOF'
IiIiQ0w0NzEgZ2F0ZSBjb21wYXJpc29uOiB0aGUgZW50cnkncyBzdGVwLTMwMCBjaGVja3BvaW50
IHdpdGhvdXQgdGhlIGVudHJ5J3Mgb3duIHR3byBrZXlzIChjbDg5X3JuZywgY2w4OV9tZXRhLCBh
ZGRlZCBieSBpdHMgcHVibGlzaGVyJ3MKb25fc2F2ZV9jaGVja3BvaW50KSwgd3JpdHRlbiBieSBM
aWdodG5pbmcncyBUb3JjaENoZWNrcG9pbnRJTyAodGhlIHdyaXRlciB0aGUgQ0w0NjUgcGlsb3Qn
cyB0cmFpbmVyLnNhdmVfY2hlY2twb2ludCB1c2VkKSBhcyBwaWxvdF9sYXN0LmNrcHQ7Cml0cyBT
SEEtMjU2IGFnYWluc3QgNTRmYTA5ODcuLi4uICBBbHNvIGEga2V5LWJ5LWtleSwgdGVuc29yLWJ5
LXRlbnNvciBieXRlIGNvbXBhcmlzb24gd2l0aCB0aGUgcGlsb3QgZmlsZS4KdXNhZ2U6IHB5dGhv
biBjb21wYXJlX2dhdGUucHkgRU5UUllfQ0tQVCBPVVRfRElSIFBJTE9UX0NLUFQiIiIKaW1wb3J0
IGhhc2hsaWIsIGpzb24sIG9zLCBzeXMKaW1wb3J0IHRvcmNoCmZyb20gbGlnaHRuaW5nX2ZhYnJp
Yy5wbHVnaW5zLmlvLnRvcmNoX2lvIGltcG9ydCBUb3JjaENoZWNrcG9pbnRJTwpzcmMsIG91dF9k
aXIsIHBpbG90ID0gc3lzLmFyZ3ZbMTo0XQpkZWYgc2hhKHApOgogICAgaCA9IGhhc2hsaWIuc2hh
MjU2KCk7IGgudXBkYXRlKG9wZW4ocCwgJ3JiJykucmVhZCgpKTsgcmV0dXJuIGguaGV4ZGlnZXN0
KCkKY2sgPSB0b3JjaC5sb2FkKHNyYywgbWFwX2xvY2F0aW9uPSdjcHUnLCB3ZWlnaHRzX29ubHk9
RmFsc2UpCmtleXNfZW50cnkgPSBsaXN0KGNrLmtleXMoKSkKcmVtb3ZlZCA9IFtrIGZvciBrIGlu
ICgnY2w4OV9ybmcnLCAnY2w4OV9tZXRhJykgaWYgayBpbiBja10KbWV0YSA9IGNrLmdldCgnY2w4
OV9tZXRhJykKZm9yIGsgaW4gcmVtb3ZlZDoKICAgIGRlbCBja1trXQpvcy5tYWtlZGlycyhvdXRf
ZGlyLCBleGlzdF9vaz1UcnVlKQpkc3QgPSBvcy5wYXRoLmpvaW4ob3V0X2RpciwgJ3BpbG90X2xh
c3QuY2twdCcpClRvcmNoQ2hlY2twb2ludElPKCkuc2F2ZV9jaGVja3BvaW50KGNrLCBkc3QpCnAg
PSB0b3JjaC5sb2FkKHBpbG90LCBtYXBfbG9jYXRpb249J2NwdScsIHdlaWdodHNfb25seT1GYWxz
ZSkKZGVmIHNhbWUoYSwgYik6CiAgICBpZiBpc2luc3RhbmNlKGEsIHRvcmNoLlRlbnNvcik6CiAg
ICAgICAgcmV0dXJuIGlzaW5zdGFuY2UoYiwgdG9yY2guVGVuc29yKSBhbmQgYS5kdHlwZSA9PSBi
LmR0eXBlIGFuZCBhLnNoYXBlID09IGIuc2hhcGUgYW5kIGJvb2wodG9yY2guZXF1YWwoYSwgYikp
IGFuZCBhLm51bXB5KCkudG9ieXRlcygpID09IGIubnVtcHkoKS50b2J5dGVzKCkgaWYgYS5kdHlw
ZSAhPSB0b3JjaC5iZmxvYXQxNiBlbHNlIGJvb2wodG9yY2guZXF1YWwoYSwgYikpCiAgICBpZiBp
c2luc3RhbmNlKGEsIGRpY3QpOgogICAgICAgIHJldHVybiBpc2luc3RhbmNlKGIsIGRpY3QpIGFu
ZCBsaXN0KGEua2V5cygpKSA9PSBsaXN0KGIua2V5cygpKSBhbmQgYWxsKHNhbWUoYVtrXSwgYltr
XSkgZm9yIGsgaW4gYSkKICAgIGlmIGlzaW5zdGFuY2UoYSwgKGxpc3QsIHR1cGxlKSk6CiAgICAg
ICAgcmV0dXJuIHR5cGUoYSkgPT0gdHlwZShiKSBhbmQgbGVuKGEpID09IGxlbihiKSBhbmQgYWxs
KHNhbWUoeCwgeSkgZm9yIHgsIHkgaW4gemlwKGEsIGIpKQogICAgcmV0dXJuIGEgPT0gYgpwZXJf
a2V5ID0ge2s6IHNhbWUoY2suZ2V0KGspLCBwLmdldChrKSkgZm9yIGsgaW4gc29ydGVkKHNldChj
aykgfCBzZXQocCkpfQpyZXMgPSB7J2VudHJ5X2NoZWNrcG9pbnQnOiBzcmMsICdlbnRyeV9jaGVj
a3BvaW50X3NoYTI1Nic6IHNoYShzcmMpLCAnZW50cnlfa2V5cyc6IGtleXNfZW50cnksICdyZW1v
dmVkX2VudHJ5X2tleXMnOiByZW1vdmVkLAogICAgICAgJ3Jlc2F2ZWQnOiBkc3QsICdyZXNhdmVk
X3NoYTI1Nic6IHNoYShkc3QpLCAncGlsb3QnOiBwaWxvdCwgJ3BpbG90X3NoYTI1Nic6IHNoYShw
aWxvdCksCiAgICAgICAnYnl0ZV9pZGVudGljYWwnOiBzaGEoZHN0KSA9PSBzaGEocGlsb3QpLCAn
cGVyX2tleV9lcXVhbCc6IHBlcl9rZXksICdhbGxfa2V5c19lcXVhbCc6IGFsbChwZXJfa2V5LnZh
bHVlcygpKSwKICAgICAgICdnbG9iYWxfc3RlcCc6IGNrLmdldCgnZ2xvYmFsX3N0ZXAnKSwgJ2Vw
b2NoJzogY2suZ2V0KCdlcG9jaCcpLCAnZW50cnlfbWV0YV9nbG9iYWxfc3RlcCc6IChtZXRhIG9y
IHt9KS5nZXQoJ2dsb2JhbF9zdGVwJyl9CnByaW50KCdHQVRFICcgKyBqc29uLmR1bXBzKHJlcykp
Cg==
B64EOF
cat > /home/thsxw/wf_train/tools/run_gate.sh <<'EOS'
# usage: run_gate.sh TAG PIN   (GPU 1, seed 1, batch 0001 lzf, 300 steps)
set -u
cd /home/thsxw/wf_train; V=/home/thsxw/cl464/venv310/bin/python; TAG=$1; PIN=$2
G1=GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe
echo "=== $TAG start $(date -Iseconds)"; nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
$V -B tools/make_config.py gate configs/$TAG.json run_identity=$TAG seed=1 device=$G1 bus=00000001:01:00.0 pin=$PIN frozen_tag=g0001 \
   out_root=/tmp3/thsxw_wf/gates indices=/home/thsxw/wf_train/frozen/gate_indices_0001_all.json exceptions=configs/approved_env_exceptions_142.json
C=/home/thsxw/wf_train/configs/$TAG.json; S=$(sha256sum $C | cut -c1-64)
s=$(date +%s)
(cd entry && /usr/bin/python3 -B -I -S entry_launcher.py --config $C --config-sha256 $S --mode segment > ../logs/$TAG.out 2> ../logs/$TAG.err); echo "entry rc=$? secs=$(( $(date +%s)-s ))"
tail -c 1500 logs/$TAG.out; echo
R=$(ls -d /tmp3/thsxw_wf/gates/$TAG/runs/*/ | head -1)
$V -B tools/compare_gate.py ${R}pilot_last.ckpt /tmp3/thsxw_wf/gates/$TAG/compare /tmp3/thsxw_wf/pilot3/run_F1_fp32_w8_nodet/pilot_last.ckpt
echo "=== $TAG end $(date -Iseconds)"
EOS
cd /home/thsxw/wf_train && nohup setsid bash tools/run_gate.sh gate1_s1_nopin 0 > logs/run_gate1.log 2>&1 < /dev/null &
echo launched
