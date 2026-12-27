nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
set -u
W=/tmp3/thsxw_cl1103_rehearsal_20261213
D=$W/cl1103_rehearsal_02
date -Is
test ! -e $W/stop08 || exit 3
mkdir $W/stop08
base64 -d > $W/stop08/check_stop08.py <<'B64'
IiIiQ0wxMTAzIHN1cHBsZW1lbnQgMDEsIHBvaW50IDI6IHRvbmlnaHQncyByZWFsIHN0b3Agb2Yg
c2VlZCAwOCwgcmVhZC1vbmx5LCBCRUZPUkUgdGhlIGNhcmQgaXMgZ2l2ZW4gYXdheS4gIFByaW50
cyBlYWNoIGl0ZW0gd2l0aCB3aGF0IGl0IG11c3QgYmUgYW5kIHdoeS4KIDEgZXhpdDogdGVybWlu
YWwuanNvbiByYyAxMiAodHJhaW5fZW50cnkucHkgRVhJVF9DT05UUk9MTEVEX1NUT1AgPSAxMiks
IG5vIGVycm9yLCB0aGUgcHJvY2VzcyBpcyBnb25lCiAyIGNoZWNrcG9pbnQ6IG9uZSBjb21wbGV0
ZWQgZXBvY2gsIGdsb2JhbCBzdGVwIDI3NTggKDExMDI5IGJhdGNoZXMgaW4gZ3JvdXBzIG9mIDQs
IHJvdW5kZWQgdXApOyB0aGUgZGlnZXN0IGluIHRoZSBydW4ncyBvd24gbGluZWFnZSBsaW5lID0g
ZmlsZSA9IGxhYi1kcml2ZSBjb3B5CiAzIHN0b3AgcmVjb3JkczogcnVuX2VuZF9yZWNvcmQgY29u
dHJvbGxlZF9zdG9wcGVkIGFmdGVyIGVwb2NoIDEgb2YgNDA7IGV4YWN0bHkgb25lIGVmZmVjdGl2
ZSBjb250cm9sbGVkX3N0b3BfYWNjZXB0ZWQgbmFtaW5nIHRoZSByZXF1ZXN0IHBsYWNlZCBhdCAx
OTozMTo0NAogICAoMGI4YjIzNTcuLi4pOyBubyBydW5fZmFpbGVkOyBubyBhdHRlbXB0IGEwMDAy
IGV4aXN0cyAobm90aGluZyByZXN0YXJ0ZWQgaXQpCiA0IEdQVTA6IG5vIGNvbXB1dGUgcHJvY2Vz
cywgYXQgbW9zdCA2NCBNaUIgaW4gdXNlICh0aGUgbGF1bmNoZXIncyBvd24gYWRtaXNzaW9uIGxp
bWl0KSwgdGhlIHNhbWUgTUlHIGRldmljZSBsaXN0ZWQKdXNhZ2U6IC91c3IvYmluL3B5dGhvbjMg
LUkgLVMgLUIgY2hlY2tfc3RvcDA4LnB5IFstLXJvb3QgUl0gWy0tbmFzIE5dICAgICAgKHRoZSB0
d28gb3B0aW9uczogcmVoZWFyc2FsIG9ubHkpIiIiCmltcG9ydCBhcmdwYXJzZQppbXBvcnQgaGFz
aGxpYgppbXBvcnQganNvbgppbXBvcnQgc3VicHJvY2VzcwppbXBvcnQgc3lzCmZyb20gcGF0aGxp
YiBpbXBvcnQgUGF0aAoKSUQsIFJFUVVFU1QgPSAnY2w4MjktbXRyLW51cGxhbi1zMjAyNjEwMDgn
LCAnMGI4YjIzNTcwNDYzYWZjMTEzNDE2NjYwNjk4OWI3MTFiYTBiM2YyMWFhOTc5MDcwM2IwYzU0
OTVlZTFhYjJiMScKR1BVLCBNSUcgPSAnR1BVLWQ2NzU3NzJiLTJiMTQtNTE1NS04ODU1LTE0Nzg2
YjQyNWY1OCcsICdNSUcgN2cuNDBnYiAgICAgRGV2aWNlICAwOiAoVVVJRDogTUlHLTFmOTg1NDI3
LWM0ZDUtNTMyNS04MjQ4LTlkNjI5NDkzMWNlOCknCmFwID0gYXJncGFyc2UuQXJndW1lbnRQYXJz
ZXIoKQphcC5hZGRfYXJndW1lbnQoJy0tcm9vdCcsIHR5cGU9UGF0aCwgZGVmYXVsdD1QYXRoKCcv
dG1wMy90aHN4d19tdHJfZm9ybWFsJykpCmFwLmFkZF9hcmd1bWVudCgnLS1uYXMnLCB0eXBlPVBh
dGgsIGRlZmF1bHQ9UGF0aCgnL2hvbWUvdGhzeHcvbGFiZHJpdmVfaG9tZS9tdHJfZm9ybWFsL251
cGxhbi8yMDI2MTAwOCcpKQphID0gYXAucGFyc2VfYXJncygpCmJhZCA9IFtdCgoKZGVmIHNoYShw
KToKICAgIGggPSBoYXNobGliLnNoYTI1NigpCiAgICB3aXRoIG9wZW4ocCwgJ3JiJykgYXMgZjoK
ICAgICAgICBmb3IgYiBpbiBpdGVyKGxhbWJkYTogZi5yZWFkKDEgPDwgMjIpLCBiJycpOgogICAg
ICAgICAgICBoLnVwZGF0ZShiKQogICAgcmV0dXJuIGguaGV4ZGlnZXN0KCkKCgpkZWYgcm93cyhw
KToKICAgIHJldHVybiBbanNvbi5sb2Fkcyh4KSBmb3IgeCBpbiBQYXRoKHApLnJlYWRfYnl0ZXMo
KS5zcGxpdGxpbmVzKCkgaWYgeC5zdHJpcCgpXQoKCmRlZiBpdGVtKG5hbWUsIGdvb2QsIHNlZW4p
OgogICAgcHJpbnQoJyVzICAlLTM0cyAlcycgJSAoJ1BBU1MnIGlmIGdvb2QgZWxzZSAnRkFJTCcs
IG5hbWUsIGpzb24uZHVtcHMoc2VlbiwgZW5zdXJlX2FzY2lpPUZhbHNlLCBzb3J0X2tleXM9VHJ1
ZSkpLCBmbHVzaD1UcnVlKQogICAgYmFkLmV4dGVuZChbXSBpZiBnb29kIGVsc2UgW25hbWVdKQoK
CmN0cmwsIHJ1biA9IGEucm9vdCAvICdjb250cm9sJyAvIElELCBhLnJvb3QgLyAncnVucycgLyAo
SUQgKyAnLWEwMDAxJykKam9iID0gY3RybCAvICgncnVubmVyLScgKyBJRCArICctYTAwMDEnKQpp
ZiBub3QgKGpvYiAvICd0ZXJtaW5hbC5qc29uJykuaXNfZmlsZSgpOgogICAgc3lzLmV4aXQoJ05P
VF9FTkRFRDogbm8gdGVybWluYWwuanNvbiB5ZXQ7IG5vdGhpbmcganVkZ2VkJykKdCwgcCA9IGpz
b24ubG9hZHMoKGpvYiAvICd0ZXJtaW5hbC5qc29uJykucmVhZF9ieXRlcygpKSwganNvbi5sb2Fk
cygoam9iIC8gJ3RyYWluaW5nLmpzb24nKS5yZWFkX2J5dGVzKCkpCnN0YXQgPSBQYXRoKCcvcHJv
Yy8lZC9zdGF0JyAlIHBbJ3BpZCddKQphbGl2ZSA9IHN0YXQuaXNfZmlsZSgpIGFuZCBzdGF0LnJl
YWRfdGV4dCgpLnJzcGxpdCgnKScsIDEpWzFdLnNwbGl0KClbMTldID09IHN0cihwWydzdGFydF90
aWNrcyddKQppdGVtKCcxIGV4aXQgY29kZSAxMiwgcHJvY2VzcyBnb25lJywgdC5nZXQoJ3JjJykg
PT0gMTIgYW5kICdlcnJvcicgbm90IGluIHQgYW5kIG5vdCBhbGl2ZSwgeydyYyc6IHQuZ2V0KCdy
YycpLCAnZW5kZWQnOiB0LmdldCgndGltZScpLCAnYWxpdmUnOiBhbGl2ZX0pCmRvbmUgPSBbciBm
b3IgciBpbiByb3dzKHJ1biAvICdSVU5fTElORUFHRS5qc29ubCcpIGlmIHIuZ2V0KCdjaGVja3Bv
aW50X3BhdGgnKV0KciA9IGRvbmVbLTFdIGlmIGRvbmUgZWxzZSB7fQpjayA9IFBhdGgoci5nZXQo
J2NoZWNrcG9pbnRfcGF0aCcsICcvbm9uZScpKQpjb3B5ID0gYS5uYXMgLyAoY2submFtZSArICcu
cmVwbGljYScpCnRocmVlID0geydsaW5lYWdlJzogci5nZXQoJ2NoZWNrcG9pbnRfc2hhMjU2Jyks
ICdmaWxlJzogc2hhKGNrKSBpZiBjay5pc19maWxlKCkgZWxzZSBOb25lLCAnbGFiX2RyaXZlJzog
c2hhKGNvcHkpIGlmIGNvcHkuaXNfZmlsZSgpIGVsc2UgTm9uZX0KaXRlbSgnMiBjaGVja3BvaW50
LCB0aHJlZSBkaWdlc3RzJywgbGVuKGRvbmUpID09IDEgYW5kIHIuZ2V0KCdlcG9jaCcpID09IDEg
YW5kIHIuZ2V0KCdnbG9iYWxfc3RlcCcpID09IDI3NTggYW5kIE5vbmUgbm90IGluIHRocmVlLnZh
bHVlcygpIGFuZCBsZW4oc2V0KHRocmVlLnZhbHVlcygpKSkgPT0gMSwKICAgICBkaWN0KHRocmVl
LCBlcG9jaD1yLmdldCgnZXBvY2gnKSwgZ2xvYmFsX3N0ZXA9ci5nZXQoJ2dsb2JhbF9zdGVwJyks
IGNoZWNrcG9pbnQ9c3RyKGNrKSwgY29weT1zdHIoY29weSkpKQpuYXRpdmUgPSBzb3J0ZWQoKHJ1
biAvICdydW5zJykuaXRlcmRpcigpKQplbmQgPSBqc29uLmxvYWRzKChuYXRpdmVbMF0gLyAncnVu
X2VuZF9yZWNvcmQuanNvbicpLnJlYWRfYnl0ZXMoKSkgaWYgbGVuKG5hdGl2ZSkgPT0gMSBhbmQg
KG5hdGl2ZVswXSAvICdydW5fZW5kX3JlY29yZC5qc29uJykuaXNfZmlsZSgpIGVsc2Uge30KZXZl
bnRzID0gcm93cyhuYXRpdmVbMF0gLyAncnVuX2V2ZW50cy5qc29ubCcpCnRvb2sgPSBbZSBmb3Ig
ZSBpbiBldmVudHMgaWYgZS5nZXQoJ2tpbmQnKSA9PSAnY29udHJvbGxlZF9zdG9wX2FjY2VwdGVk
J10KaXRlbSgnMyBzdG9wIHJlY29yZHMnLCBlbmQuZ2V0KCd0ZXJtaW5hbF9zdGF0ZScpID09ICdj
b250cm9sbGVkX3N0b3BwZWQnIGFuZCBlbmQuZ2V0KCdjb21wbGV0ZWRfZXBvY2hzJykgPT0gMSBh
bmQgZW5kLmdldCgndGFyZ2V0X2Vwb2NocycpID09IDQwIGFuZCBsZW4odG9vaykgPT0gMQogICAg
IGFuZCB0b29rWzBdLmdldCgnZWZmZWN0aXZlJykgaXMgVHJ1ZSBhbmQgdG9va1swXS5nZXQoJ2Vw
b2NoJykgPT0gMSBhbmQgdG9va1swXS5nZXQoJ2NvbnRlbnRfc2hhMjU2JykgPT0gUkVRVUVTVCBh
bmQgbm90IGFueShlLmdldCgna2luZCcpID09ICdydW5fZmFpbGVkJyBmb3IgZSBpbiBldmVudHMp
LAogICAgIHsnc3RhdGUnOiBlbmQuZ2V0KCd0ZXJtaW5hbF9zdGF0ZScpLCAnZXBvY2hzJzogW2Vu
ZC5nZXQoJ2NvbXBsZXRlZF9lcG9jaHMnKSwgZW5kLmdldCgndGFyZ2V0X2Vwb2NocycpXSwgJ2Fj
Y2VwdGVkJzogW2UuZ2V0KCdjb250ZW50X3NoYTI1NicpIGZvciBlIGluIHRvb2tdLCAncnVucyc6
IGxlbihuYXRpdmUpfSkKbGF0ZXIgPSBzb3J0ZWQoeC5uYW1lIGZvciB4IGluIGxpc3QoY3RybC5n
bG9iKCdydW5uZXItKicpKSArIGxpc3QoY3RybC5nbG9iKCdyZXN1bWVfYSonKSkgKyBsaXN0KChh
LnJvb3QgLyAncnVucycpLmdsb2IoSUQgKyAnLWEqJykpIGlmIG5vdCB4Lm5hbWUuZW5kc3dpdGgo
Jy1hMDAwMScpKQppdGVtKCczIG5vdGhpbmcgcmVzdGFydGVkIGl0Jywgbm90IGxhdGVyLCBsYXRl
cikKYXNrID0gbGFtYmRhICpxOiBzdWJwcm9jZXNzLnJ1bihbJ252aWRpYS1zbWknXSArIGxpc3Qo
cSksIGNhcHR1cmVfb3V0cHV0PVRydWUsIHRleHQ9VHJ1ZSwgdGltZW91dD02MCkuc3Rkb3V0LnN0
cmlwKCkKYXBwcyA9IGFzaygnLWknLCBHUFUsICctLXF1ZXJ5LWNvbXB1dGUtYXBwcz1waWQnLCAn
LS1mb3JtYXQ9Y3N2LG5vaGVhZGVyJykuc3BsaXQoKQp1c2VkID0gYXNrKCctaScsIEdQVSwgJy0t
cXVlcnktZ3B1PW1lbW9yeS51c2VkLHV0aWxpemF0aW9uLmdwdScsICctLWZvcm1hdD1jc3Ysbm9o
ZWFkZXIsbm91bml0cycpLnNwbGl0KCcsJylbMF0uc3RyaXAoKQppdGVtKCc0IEdQVTAgZW1wdHks
IE1JRyB1bmNoYW5nZWQnLCBub3QgYXBwcyBhbmQgdXNlZC5pc2RpZ2l0KCkgYW5kIGludCh1c2Vk
KSA8PSA2NCBhbmQgTUlHIGluIGFzaygnLUwnKSwgeydwcm9jZXNzZXMnOiBhcHBzLCAndXNlZF9t
aWInOiB1c2VkLCAnbWlnX2xpc3RlZCc6IE1JRyBpbiBhc2soJy1MJyl9KQpwcmludCgnUkVTVUxU
OiAlcyAoNSByb3dzKSVzJyAlICgnUEFTUycgaWYgbm90IGJhZCBlbHNlICdGQUlMJywgJycgaWYg
bm90IGJhZCBlbHNlICcgJyArICc7ICcuam9pbihiYWQpKSkKc3lzLmV4aXQoYm9vbChiYWQpKQo=
B64
echo "c7798b430f9d886801695f60ac29893011a8b68de1b34432219e86760600359b  $W/stop08/check_stop08.py" | sha256sum -c || exit 4
one() {
  PATH=$D/$1/bin:/usr/bin:/bin /usr/bin/python3 -I -S -B $W/stop08/check_stop08.py --root $D/$1/tmp3 --nas $D/$1/nas/mtr_formal/nuplan/20261008 > $W/stop08/$3.txt 2>&1
  L=$(tail -n 1 $W/stop08/$3.txt)
  if [ "$L" = "$2" ]; then echo "PASS  $3: $L"; else echo "FAIL  $3: $L"; cat $W/stop08/$3.txt; fi
}
G='RESULT: PASS (5 rows)'
B='RESULT: FAIL (5 rows)'
one R8_no_owner_words "$G" stopped_as_asked
one R1_checkpoint_byte "$B 2 checkpoint, three digests" checkpoint_byte
one R1_lab_copy_byte "$B 2 checkpoint, three digests" lab_copy_byte
one R4_no_accepted_line "$B 3 stop records" no_accepted_line
one killed_not_stopped "$B 1 exit code 12, process gone" killed
one next_attempt_exists "$B 3 nothing restarted it" restarted
one R2_other_mig_device "$B 4 GPU0 empty, MIG unchanged" other_mig_device
cp -r $D/R8_no_owner_words/bin $W/stop08/ && cp $D/R8_no_owner_words/mig $W/stop08/ && echo 4242 > $W/stop08/gpu_apps
PATH=$W/stop08/bin:/usr/bin:/bin /usr/bin/python3 -I -S -B $W/stop08/check_stop08.py --root $D/R8_no_owner_words/tmp3 --nas $D/R8_no_owner_words/nas/mtr_formal/nuplan/20261008 > $W/stop08/card_in_use.txt 2>&1
L=$(tail -n 1 $W/stop08/card_in_use.txt); if [ "$L" = "$B 4 GPU0 empty, MIG unchanged" ]; then echo "PASS  card_in_use: $L"; else echo "FAIL  card_in_use: $L"; fi
echo "== real run, still training"
/usr/bin/python3 -I -S -B $W/stop08/check_stop08.py
echo "== seconds per batch of 08 around the rehearsal"
/usr/bin/python3 -I -S -B - <<'PY'
import datetime, glob, json, time
rows = [json.loads(x) for x in open(glob.glob('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl')[0]) if x.endswith('\n')]
shift = time.time() - time.perf_counter()
ends = [r['end_s'] + shift for r in rows]
for a, b in (('19:46', '19:56'), ('19:56', '20:06'), ('20:06', '20:16'), ('20:17', '20:23'), ('20:23', '20:27'), ('20:27', '20:33'), ('20:33', '20:59')):
    lo, hi = (datetime.datetime.fromisoformat('2026-12-13 ' + x).timestamp() for x in (a, b))
    e = [t for t in ends if lo <= t < hi]
    if len(e) > 2:
        print('08 %s-%s batches %d seconds per batch %.2f' % (a, b, len(e), (e[-1] - e[0]) / (len(e) - 1)))
PY
echo "== files the Wayformer training writes"
ls -l /proc/778564/fd 2>/dev/null | grep -v -E 'socket|pipe|/dev|\.h5|anon' | awk '{print $NF}' | sort -u | head -20
tr '\0' ' ' < /proc/778564/cmdline | cut -c1-600; echo
date -Is
echo TEST_DONE
