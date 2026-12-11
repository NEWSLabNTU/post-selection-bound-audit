nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
# CL308 RESUME7: (1) normal priority for the next stages: stage.sh line 13 'nice -n 19 ionice -c3' -> 'ionice -c2 -n4'
# (stage.sh is not a pinned producer file); replaced by rename so the running stage.sh instance keeps its old inode.
# (2) archive STOP_cl417card if the CL417 smoke (3634792) is gone and no CL417 training process is on GPU 0.
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; S=$T/work/status; N=$T/ctl/w1r7_notes
date -Ins
mkdir -p "$N"
( cd "$C" && sha256sum -c --quiet "$T/ctl/manifest_w1r4.sha256" && echo code_is_w1r4 ) || { echo "STOP: code differs from w1r4"; exit 3; }
echo "IyEvYmluL2Jhc2gKIyBDTDMwOCBob3N0LXNpZGUgc3RhZ2UgcnVubmVyOiBhZG1pc3Npb24sIG9uZSBjb25maW5lZCB3b3JrZXIgKG5vcm1hbCBDUFUgcHJpb3JpdHksIGlvbmljZSBiZXN0LWVmZm9ydCA0IHBlcgojIFJFU1VNRTcgcnVsaW5nIDI7IHdhcyBuaWNlIDE5ICsgaW9uaWNlIGlkbGUpLCBib3VuZGVkIG1vbml0b3IsIHJjIHJlY29yZC4KIyAgIHN0YWdlLnNoIE5BTUUgTU9ERSBORUVEX0JZVEVTIDxweXRob24gYXJncyBmb3IgdGhlIHNhbmRib3g+CiMgRXhpdCBjb2Rlczogd29ya2VyIHJjOyA4IGRlZmVycmVkIGJ5IGFkbWlzc2lvbjsgOSBzdG9wcGVkIGJ5IGFkbWlzc2lvbjsgNyBhbiBleGlzdGluZyBTVE9QIC8gWUlFTEQgcmVjb3JkLgpzZXQgLXUKVD0vaG9tZS90aHN4dy9jbDEzMS9jbDMwOF93b21kX25vaXNlX3cxOyBXPSRUL3dvcms7IFM9JFcvc3RhdHVzCk5BTUU9JDE7IE1PREU9JDI7IE5FRUQ9JDM7IHNoaWZ0IDMKaWYgbHMgIiRTIi9TVE9QKiA+L2Rldi9udWxsIDI+JjEgfHwgWyAtZSAiJFMvWUlFTEQiIF07IHRoZW4gZWNobyAiJChkYXRlIC1JbnMpICROQU1FIGJsb2NrZWQ6IFNUT1AvWUlFTEQgcHJlc2VudCIgPj4gIiRTL3N0YWdlcy5sb2ciOyBleGl0IDc7IGZpCnB5dGhvbjMgIiRUL2NvZGUvYWRtaXNzaW9uLnB5IiBlbnRyeSAiJE5BTUUiICIkTU9ERSIgIiRORUVEIiA+PiAiJFMvYWRtaXNzaW9uLmpzb25sIjsgQUQ9JD8KaWYgWyAiJEFEIiAhPSAwIF07IHRoZW4gZWNobyAiJChkYXRlIC1JbnMpICROQU1FIGFkbWlzc2lvbiByYz0kQUQgKDggZGVmZXIsIDkgc3RvcCkiID4+ICIkUy9zdGFnZXMubG9nIjsgZXhpdCAkQUQ7IGZpCmVjaG8gIiQoZGF0ZSAtSW5zKSAkTkFNRSBzdGFydCBtb2RlPSRNT0RFIiA+PiAiJFMvc3RhZ2VzLmxvZyIKZGF0ZSArJXMuJU4gPiAiJFMvJE5BTUUuc3RhcnQiCmlvbmljZSAtYzIgLW40ICIkVC9jb2RlL3NhbmRib3guc2giICIkTU9ERSIgIiRAIiA+ICIkVy9sb2dzLyROQU1FLmxvZyIgMj4mMSAmCldQSUQ9JCEKZWNobyAiJFdQSUQiID4gIiRTLyROQU1FLnBpZCIKd2hpbGUgWyAtZCAiL3Byb2MvJFdQSUQiIF07IGRvCiAgc2xlZXAgNjAKICBbIC1kICIvcHJvYy8kV1BJRCIgXSAmJiBweXRob24zICIkVC9jb2RlL2FkbWlzc2lvbi5weSIgbW9uaXRvciAiJE5BTUUiID4+ICIkUy9tb25pdG9yLmpzb25sIgpkb25lCndhaXQgIiRXUElEIjsgUkM9JD8KZGF0ZSArJXMuJU4gPiAiJFMvJE5BTUUuZW5kIgplY2hvICIkUkMiID4gIiRTLyROQU1FLnJjIgplY2hvICIkKGRhdGUgLUlucykgJE5BTUUgZW5kIHJjPSRSQyIgPj4gIiRTL3N0YWdlcy5sb2ciCmV4aXQgIiRSQyIK" | base64 -d > "$N/stage_w1r7.sh"; echo "0e88a38bc94aaeb1f1c4d666b658d97cadd32538c124d0ebc803b6fbcc1e97e4  $N/stage_w1r7.sh" | sha256sum -c || exit 3
cp -p "$C/stage.sh" "$N/stage_s03.sh"; diff -u "$N/stage_s03.sh" "$N/stage_w1r7.sh" > "$N/stage_w1r7.diff"; sha256sum "$N/stage_w1r7.diff"
chmod u+w "$C"; cp "$N/stage_w1r7.sh" "$C/.stage.sh.new"; chmod 555 "$C/.stage.sh.new"; mv -f "$C/.stage.sh.new" "$C/stage.sh"; chmod a-w "$C"
cat > "$T/ctl/manifest_w1r7.sha256" <<'MAN'
231c41120166a450b891c40ea94c49e3b8d05f40382841ee98dc74e9915e6bb1  admission.py
27a3a34bb511d0800aafe5015bfcb00e522362cbcc9c85d4e7f7c818ee29d36b  chain.sh
7704c4ad89f2a63edbba22792ef21d18c709abfce561bd731e9f6d8583947faa  cl308_common.py
e713eff6c7cceb4bf08a84ecca01d1dd757ceab3513f3157a4b10de6c2a20cb7  cl308_config.json
2a59b539503ee48a7c54b2dd6d8ab9218bb85adb8f2361ae955759a15f04a6dd  cl308_consumer.py
52e8078bb71e3f9e11993eb7222c76fea3ca91cc15ae9e564914ad89952e98bc  cl308_cpu.py
2b76c78a5139a6341bb8dddc896249a5cbb491ebdff2ab2950f2c49a83b45ba8  cl308_forward.py
20b07f9b8fa053ad45750fb78c0a26340d5947f3ac8395f8c058e27c7ad6ba24  cl308_gpu.py
87dd559ba07ecb93b6533744a09146693f0542566dea74564b9fda33a2f19987  cl308_kernel.py
b4837097e0f49dea6db22b43f9a3343653502baef9c12e5771e1770613034184  cl308_trace.py
4123757d523d2ef26787df0dba1d29ff586e5c2245c88960af6e0c50c24160a8  denial_test.py
4e9adaebb139c81c882f8d76204b87144fc963152356259f7ef0c900b5d9d62c  inspect_roster.py
83e468adb4dc21057428fcb3cee2f118747cd763aecee78c40bdf2f7fba708d0  sandbox.sh
0e88a38bc94aaeb1f1c4d666b658d97cadd32538c124d0ebc803b6fbcc1e97e4  stage.sh
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  tests/__init__.py
11dd01198c08fc01db344892b693609ae39438611f53ff7983438427e71379d0  tests/cl308_reference.py
MAN
( cd "$C" && sha256sum -c --quiet "$T/ctl/manifest_w1r7.sha256" && echo code_is_w1r7 ) || { echo "STOP: code check failed"; exit 3; }
ls -la "$C/stage.sh"; sha256sum "$T/ctl/manifest_w1r7.sha256"
echo "$(date -Ins) RESUME7: stage.sh priority line changed to 'ionice -c2 -n4' (normal CPU priority); effective from the next stage; manifest_w1r7" >> "$S/stages.log"
ps -o pid,args -p 3634792 --no-headers && SMOKE=1 || SMOKE=0
CL=0; for p in $(nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader | grep GPU-0b2c709a | cut -d, -f2); do tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | grep -q "cl417.*train_entry" && CL=1; done
echo "smoke alive $SMOKE, cl417 training on GPU0 $CL"
if [ "$SMOKE" = 0 ] && [ "$CL" = 0 ] && [ -e "$S/STOP_cl417card" ]; then
  mv "$S/STOP_cl417card" "$N/STOP_cl417card_2312"
  echo "$(date -Ins) STOP_cl417card (23:12, CL417 smoke 3634792 on GPU 0) archived: the smoke has exited and no CL417 training is on GPU 0; CL417 M_Y told not to use GPU 0 until CL308 wave 1 ends (RESUME7)" > "$N/NOTE_STOP_cl417card_2312.txt"
  echo "$(date -Ins) STOP_cl417card archived (smoke gone; RESUME7)" >> "$S/stages.log"
fi
ls $S | grep -E "STOP|YIELD"; tail -n 4 $S/stages.log
ps -o pid,ni,args -u thsxw --no-headers | grep -E "stage.sh|cl308_gpu" | grep -v -E "bwrap|grep" | cut -c1-140
wc -l < $T/work/data/20261006/N1/a0/INDEX.jsonl
date -Ins
echo === end
