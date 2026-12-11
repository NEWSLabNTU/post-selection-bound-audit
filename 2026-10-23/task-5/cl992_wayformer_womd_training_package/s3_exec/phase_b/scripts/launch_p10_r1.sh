set -u
export LC_ALL=C
W=/tmp3/thsxw_wf/womd_v1; J=/tmp3/thsxw_wf/womd_v1/logs/jobs/p10_r1; PY=/home/thsxw/cl464/venv310/bin/python
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
G=$($PY -I -B $W/code/s3_throttle_r3.py gate 2>&1); echo "$G"
case "$G" in *'"running": false'*) ;; *'"running": true'*) echo GATE_HOLD; exit 9;; *) echo GATE_ERROR; exit 10;; esac
nvidia-smi -L; df -B1 /tmp3; free -b; cat /proc/loadavg
test ! -e $J || { echo "STOP $J exists"; exit 6; }
mkdir -p $J
printf '%s\n' \
'c2V0IC11CiMgQ0w5OTItUzMgcGhhc2UgQiwgUDEwIG9uIDE0MiBhcyBvbmUgZGV0YWNoZWQgam9i' \
'IChvd25lciAyMDI2LTEyLTA4OiBQMTAgdW5kZXIgdGhlIHIyIHJlYWRlciwgdGhlbiBzM2NoZWNr' \
'c19yMy5weSBwMTA7CiMgd3JpdGUgb25seSB0aGlzIHRhc2sncyB3b21kX3YxIGRpcmVjdG9yeTsg' \
'ZGVsZXRlIG5vdGhpbmc7IHN0YXR1cyBieSAvcHJvYykuICBPcmRlciAocGxhbiByNCBzZWN0aW9u' \
'IDMgIkdhdGUgc2NhbiBsb2ciLAojIHN1cHBsZW1lbnQgQSBzZWN0aW9uIDUgaXRlbSAzKTogdGhl' \
'IGhhbmQgZ2F0ZSBzY2FuIGJlZm9yZSBQMTAgd2l0aCBzM19jb250cm9sbGVyX3dmX3I0YS5weSBj' \
'b250cm9sbGVyXzE0Mi5qc29uCiMgLS1nYXRlLXNoYXJkcy1vbmNlIChpbnRvIHRoZSBzaGFyZWQg' \
'Z2F0ZV9zY2Fucy5qc29ubDsgd2FpdHMgNjAwIHMgd2hpbGUgYSBDTDgwNyBjcHUtc2hhcmQgcnVu' \
'cykgLT4gdGhlIFAxMCBkcml2ZXIKIyBzM19yZWFkX2FsbF9yMy5zaCAodGhpcyBqb2IncyBpbnB1' \
'dDsgcjIgd2l0aCB0aGUgb25lIG1pc3Npbmcgc3BhY2UgYmVmb3JlIHRoZSAtLWNvbmZpZyBwYXRo' \
'IHJlcGFpcmVkKTogdGhlIHJlYWRlcgojIHMzX3JlYWRfYWxsX3dmX3IyLnB5IHVuZGVyIHMzX3J1' \
'bl9jaGlsZC5weSwgdGhlbiBzM2NoZWNrc19yMy5weSBwMTAgd2l0aCB0aGUgYm91bmQgY29uZmln' \
'IGFuZCBpdHMgZGlnZXN0LgojIFJlc3VtZTogYSBQMTBfY2hlY2sudHh0IGVuZGluZyBpbiAiUkVT' \
'VUxUIFAxMCBQQVNTIiBpcyBrZXB0IChleGl0IDApOyBsb2dzL3AxMCBwcmVzZW50IHdpdGhvdXQg' \
'YSBjaGVjayByZWNlaXB0IGlzIGEKIyBzdG9wIChleGl0IDY6IHRoZSByZWFkZXIgcmVmdXNlcyBh' \
'biBleGlzdGluZyByZWNlaXB0IGZvbGRlciBhbmQgbm90aGluZyBpcyBkZWxldGVkKS4KIyBFeGl0' \
'IGNvZGVzIChleGl0Lmpzb24pOiAwIFAxMCBQQVNTOyA2IGxvZ3MvcDEwIGV4aXN0cyB3aXRob3V0' \
'IGEgY2hlY2sgcmVzdWx0OyA3IHRoZSBkcml2ZXIgZW5kZWQgd2l0aG91dAojICJSRVNVTFQgUDEw' \
'IFBBU1MiIChyZWFkZXIgb3IgY2hlY2sgZmFpbGVkOyB0aGUgZHJpdmVyJ3MgcmMgYW5kIHRoZSBy' \
'ZWNlaXB0cycgbGFzdCBsaW5lcyBhcmUgaW4gc3Rkb3V0LnR4dCk7IDEwIGdhdGUgZXJyb3IuCiMg' \
'Tm8gaGVyZS1kb2N1bWVudHMuICBDUFUgb25seSAoQ1VEQV9WSVNJQkxFX0RFVklDRVM9JycgaW4g' \
'dGhlIGRyaXZlcikuICBBIHJlc291cmNlIGxpbmUgZXZlcnkgMzAwIHMgd2hpbGUgdGhlIGpvYiBy' \
'dW5zLgojIHVzYWdlIChieSB0aGUgbGF1bmNoIHNjcmlwdCk6IHNldHNpZCBub2h1cCBiYXNoIHAx' \
'MF9qb2JfMTQyLnNoIEpPQl9ESVIgPiBKT0JfRElSL3N0ZG91dC50eHQgMj4mMSAmCmV4cG9ydCBM' \
'Q19BTEw9QwpKPSR7MTo/am9iIGRpcn0KVz0vdG1wMy90aHN4d193Zi93b21kX3YxClBZPS9ob21l' \
'L3Roc3h3L2NsNDY0L3ZlbnYzMTAvYmluL3B5dGhvbgpDPSRXL2NvZGUKUD0kVy9sb2dzL3AxMApQ' \
'Qz0kVy9sb2dzL3AxMF9jaGlsZApsb2coKSB7IGVjaG8gIiQoZGF0ZSAnKyVGICVUICV6JykgJCoi' \
'OyB9CmZpbmlzaCgpIHsKICBwcmludGYgJ3siZXhpdF9jb2RlIjolcywic3RhZ2UiOiIlcyIsImVu' \
'ZGVkX2F0IjoiJXMifVxuJyAiJDEiICIkMiIgIiQoZGF0ZSAtSXNlY29uZHMpIiA+ICIkSi9leGl0' \
'Lmpzb24iCiAgbG9nICJFWElUICQxICQyIjsgZXhpdCAiJDEiCn0KbGFzdGxpbmUoKSB7IFsgLWUg' \
'IiQxIiBdICYmIGdyZXAgLXYgJ15bWzpzcGFjZTpdXSokJyAiJDEiIHwgdGFpbCAtbiAxOyByZXR1' \
'cm4gMDsgfQpzYW1wbGVyKCkgewogIHdoaWxlIFsgLWQgIi9wcm9jLyQxIiBdOyBkbwogICAgZWNo' \
'byAiJChkYXRlIC1Jc2Vjb25kcykgZGZfdG1wM19hdmFpbD0kKGRmIC1CMSAtLW91dHB1dD1hdmFp' \
'bCAvdG1wMyB8IHRhaWwgLW4gMSB8IHRyIC1kICcgJykgbWVtYXZhaWxfa2I9JChhd2sgJy9NZW1B' \
'dmFpbGFibGUve3ByaW50ICQyfScgL3Byb2MvbWVtaW5mbykgbG9hZD0kKGN1dCAtZCcgJyAtZjEt' \
'MyAvcHJvYy9sb2FkYXZnKSByZWFkZXJfcnNzPVskKGZvciBwIGluICQocGdyZXAgLWYgJ3MzX3Jl' \
'YWRfYWxsX3dmX3IyLnB5fHMzY2hlY2tzX3IzLnB5IHAxMCcpOyBkbyBbIC1lIC9wcm9jLyRwL3N0' \
'YXR1cyBdICYmIGVjaG8gIiRwICQoZ3JlcCBWbVJTUyAvcHJvYy8kcC9zdGF0dXMgfCB0ciAtcyAn' \
'IFx0JyAnICcpIjsgZG9uZSB8IHRyICdcbicgJzsnKV0gcDEwX2ZpbGVzPSQobHMgJFAgMj4mMSB8' \
'IHdjIC1sKSIKICAgIHNsZWVwIDMwMAogIGRvbmUgPj4gIiRKL3Jlc291cmNlX2xvZy50eHQiCn0K' \
'bG9nICJTVEFSVCBqb2IgJEogcGlkPSQkIgpwcmludGYgJ3sicGlkIjolcywic3RhcnRlZF9hdCI6' \
'IiVzIn1cbicgIiQkIiAiJChkYXRlIC1Jc2Vjb25kcykiID4gIiRKL3N0YXJ0Lmpzb24iCnNhbXBs' \
'ZXIgJCQgJgooIGNkICRDICYmIHNoYTI1NnN1bSBzM19yZWFkX2FsbF9yMi5zaCBzM19yZWFkX2Fs' \
'bF93Zl9yMi5weSBzM2NoZWNrc19yMy5weSBzM19jb25maWdfd2YucHkgczNfcGF0aHNfd2YucHkg' \
'czNfZ3VhcmQucHkgczNfcnVuX2NoaWxkLnB5IFRSQUlOX1NIQVJEU192MS50eHQgY29udHJvbGxl' \
'cl8xNDIuanNvbiBzM19jb250cm9sbGVyX3dmX3I0YS5weTsgc2hhMjU2c3VtICIkSi9zM19yZWFk' \
'X2FsbF9yMy5zaCIgL3RtcDMvdGhzeHdfd2YvZm9ybWFsX3YzXzIvY29uZmlncy9mb3JtYWwtczIw' \
'MjYxMDA4LXYxLmpzb24gL2hvbWUvdGhzeHcvd2ZfdHJhaW4vZW50cnkvKi5weSApID4gIiRKL2Nv' \
'ZGVfc2hhMjU2LnR4dCIgMj4mMQpsb2cgImNvZGUgZGlnZXN0czogJCh3YyAtbCA8ICIkSi9jb2Rl' \
'X3NoYTI1Ni50eHQiKSBsaW5lcyAtPiAkSi9jb2RlX3NoYTI1Ni50eHQiCmxhc3Q9JChsYXN0bGlu' \
'ZSAiJFBDL1AxMF9jaGVjay50eHQiKQpbICIkbGFzdCIgPSAiUkVTVUxUIFAxMCBQQVNTIiBdICYm' \
'IHsgbG9nICJQMTAga2VwdDogJFBDL1AxMF9jaGVjay50eHQgWyRsYXN0XSI7IGZpbmlzaCAwIGtl' \
'cHQ7IH0KWyAtZSAiJFAiIF0gJiYgeyBsb2cgIlNUT1AgJFAgZXhpc3RzLCBjaGVjayByZXN1bHQg' \
'WyRsYXN0XSI7IGZpbmlzaCA2IHAxMC1leGlzdHM7IH0Kd2hpbGUgOjsgZG8KICAoIGNkICRDICYm' \
'ICRQWSAtQiBzM19jb250cm9sbGVyX3dmX3I0YS5weSBjb250cm9sbGVyXzE0Mi5qc29uIC0tZ2F0' \
'ZS1zaGFyZHMtb25jZSApID4+ICIkSi9nYXRlX2xvZy50eHQiIDI+JjE7IEc9JD8KICBjYXNlICRH' \
'IGluCiAgICAwKSBsb2cgIkdBVEUgY2xlYXIgYmVmb3JlIFAxMCI7IGJyZWFrIDs7CiAgICA4KSBs' \
'b2cgIkdBVEVfSE9MRCBiZWZvcmUgUDEwIChDTDgwNyBjcHUtc2hhcmQgcnVubmluZyk7IHdhaXRp' \
'bmcgNjAwIHMiOyBzbGVlcCA2MDAgOzsKICAgICopIGxvZyAiR0FURV9FUlJPUiBiZWZvcmUgUDEw' \
'IHJjPSRHIjsgZmluaXNoIDEwIGdhdGUtZXJyb3IgOzsKICBlc2FjCmRvbmUKbG9nICJQMTAgZHJp' \
'dmVyIHN0YXJ0IgpiYXNoICIkSi9zM19yZWFkX2FsbF9yMy5zaCIgPj4gIiRKL2RyaXZlci5vdXQi' \
'IDI+JjE7IHJjPSQ/CmxvZyAiUDEwIGRyaXZlciByYz0kcmMgZHJpdmVyX2xhc3Q9WyQobGFzdGxp' \
'bmUgIiRKL2RyaXZlci5vdXQiIHwgY3V0IC1jMS0zMDApXSIKbG9nICJjaGlsZF9yZWFkZXI9WyQo' \
'dHIgLWQgJ1xuICcgPCAiJFBDL2NoaWxkX3JlYWRlci5qc29uIiAyPiYxIHwgY3V0IC1jMS00MDAp' \
'XSIKbG9nICJyZWFkZXJfc3RvcD1bJChsYXN0bGluZSAiJFAvcDEwX3JlYWRlcl9zdG9wLnR4dCIg' \
'fCBjdXQgLWMxLTMwMCldIgpsYXN0PSQobGFzdGxpbmUgIiRQQy9QMTBfY2hlY2sudHh0IikKbG9n' \
'ICJQMTAgY2hlY2sgbGFzdD1bJGxhc3RdIgpbICIkbGFzdCIgPSAiUkVTVUxUIFAxMCBQQVNTIiBd' \
'ICYmIGZpbmlzaCAwIGRvbmUgfHwgZmluaXNoIDcgcDEwLW5vdC1wYXNzCg==' | base64 -d > $J/job.sh
printf '%s  %s\n' fdd8f62e471bf8a3876b3e903d8a96b3a1cb2a1e9ed3c7dc9b21ed856c98d314 $J/job.sh | sha256sum -c - || { echo 'STOP digest of $J/job.sh'; exit 5; }
printf '%s\n' \
'bnZpZGlhLXNtaSAtTAojIENMOTkyLVMzIHBoYXNlIEIgc3RlcCA4LCBQMTAgKDE0Mik6IHRoZSAx' \
'MDAgbHpmIHJvb3RzIHRocm91Z2ggdGhlIGZvcm1hbCBlbnRyeSdzIGZ1bmN0aW9ucyAoczNfcmVh' \
'ZF9hbGxfd2YucHkpLCB0aGVuCiMgczNjaGVja3NfcjIucHkgcDEwIG9uIGl0cyByZWNlaXB0LiAg' \
'UnVucyBvbmx5IGFmdGVyIHRoZSByZXZpZXdlcidzIHJ1bGluZyBvbiBSRVBPUlRfQ0w5OTJfUzNf' \
'UEhBU0VfQl9QUkVQXzAxIHNlY3Rpb24gMi4KIyByMiAoY29weSBvZiBzM19yZWFkX2FsbC5zaCBl' \
'OWYyZTM4MC4uLjsgcmV2aWV3IDhlYzQ3NzMwIHNlY3Rpb24gNCk6IHMzX3JlYWRfYWxsX3dmX3Iy' \
'LnB5IGFuZCBzM2NoZWNrc19yMy5weSBwMTAgd2l0aCB0aGUKIyBib3VuZCBjb25maWcsIHNvIFAx' \
'MCBmYWlscyBvbiBhIHJvb3QgZGlnZXN0IHRoYXQgZGlmZmVycyBmcm9tIERPTkVfTFpGLmpzb24s' \
'IGEgcmVhZGVyIHN0YXR1cyBub3QgUEFTUywgb3IgYSB3cm9uZyBzZWVkLgojIHIzIChjb3B5IG9m' \
'IHMzX3JlYWRfYWxsX3IyLnNoIDA3MDM5YTBjLi4uOyBleGVjdXRvciByZXBhaXIgMjAyNi0xMi0w' \
'OCwgb3duIHRvb2wgZGVmZWN0KTogcjIgd3JvdGUgIi0tY29uZmlnL3RtcDMvLi4uIgojIHdpdGgg' \
'bm8gc3BhY2UsIHdoaWNoIGFyZ3BhcnNlIHJlZnVzZXMsIHNvIGl0cyBjaGVjayBsaW5lIGNvdWxk' \
'IG5ldmVyIHJ1bi4gIFRoZSBvbmx5IGNoYW5nZSBpcyB0aGF0IHNwYWNlIGFuZCB0aGlzCiMgY29t' \
'bWVudDsgdGhlIHJlYWRlciBsaW5lLCB0aGUgY2hlY2sncyBhcmd1bWVudHMgYW5kIHRoZSBjb25m' \
'aWcgZGlnZXN0IGFyZSByMidzLgpzZXQgLWV1Clc9L3RtcDMvdGhzeHdfd2Yvd29tZF92MTsgQz0k' \
'Vy9jb2RlOyBQWT0vaG9tZS90aHN4dy9jbDQ2NC92ZW52MzEwL2Jpbi9weXRob24KZXhwb3J0IENV' \
'REFfVklTSUJMRV9ERVZJQ0VTPScnIFBZVEhPTkRPTlRXUklURUJZVEVDT0RFPTEgUFlUSE9OSEFT' \
'SFNFRUQ9MApleHBvcnQgT01QX05VTV9USFJFQURTPTEgT1BFTkJMQVNfTlVNX1RIUkVBRFM9MSBN' \
'S0xfTlVNX1RIUkVBRFM9MSBOVU1FWFBSX05VTV9USFJFQURTPTEKZXhwb3J0IFBZVEhPTlBBVEg9' \
'L2hvbWUvdGhzeHcvY2w0NjQvc3JjL01ldGFEcml2ZTovaG9tZS90aHN4dy9jbDQ2NC9zcmMvU2Nl' \
'bmFyaW9OZXQKdGVzdCAhIC1lICRXL2xvZ3MvcDEwIHx8IHsgZWNobyAiU1RPUDogbG9ncy9wMTAg' \
'ZXhpc3RzIjsgZXhpdCA2OyB9Cm1rZGlyIC1wICRXL2xvZ3MvcDEwX2NoaWxkCmNkICRDCm5pY2Ug' \
'LW4gMTkgaW9uaWNlIC1jMiAtbjcgJFBZIC1CIHMzX3J1bl9jaGlsZC5weSAkVy9sb2dzL3AxMF9j' \
'aGlsZC9jaGlsZF9yZWFkZXIuanNvbiAtLSAkUFkgLUIgczNfcmVhZF9hbGxfd2ZfcjIucHkKbmlj' \
'ZSAtbiAxOSBpb25pY2UgLWMyIC1uNyAkUFkgLUIgczNjaGVja3NfcjMucHkgcDEwIC0tcm9vdHMg' \
'JFcvbG9ncy9wMTAvbHpmX3Jvb3RzLnR4dCAtLXNoYXJkLWxpc3QgJEMvVFJBSU5fU0hBUkRTX3Yx' \
'LnR4dCBcCiAgLS1yZWNlaXB0ICRXL2xvZ3MvcDEwL3AxMF9yZWNlaXB0Lmpzb24gLS13cml0dGVu' \
'LWNvdW50cyAkVy9sb2dzL3AxMC93cml0dGVuX2NvdW50cy5qc29uIC0tcmF3LXByZWZpeCAkVy9j' \
'YWNoZV9yYXcvIFwKICAtLWNvbmZpZyAvdG1wMy90aHN4d193Zi9mb3JtYWxfdjNfMi9jb25maWdz' \
'L2Zvcm1hbC1zMjAyNjEwMDgtdjEuanNvbiAtLWNvbmZpZy1zaGEgYzZjOGU2NWFlYTBjMWE3ZDhk' \
'YTE1YTNlZmFmYmQxZjllNTA2ZjdhYjI2NjAyZjc3Y2Y3MWQyMzEwMjQ5ODg5YiA+ICRXL2xvZ3Mv' \
'cDEwX2NoaWxkL1AxMF9jaGVjay50eHQgMj4mMQp0YWlsIC0zICRXL2xvZ3MvcDEwX2NoaWxkL1Ax' \
'MF9jaGVjay50eHQK' | base64 -d > $J/s3_read_all_r3.sh
printf '%s  %s\n' deec3702687e3cd2443a1a9bc6b9f9411118e4fcff355a6a2cbdfef36ba6b1ef $J/s3_read_all_r3.sh | sha256sum -c - || { echo 'STOP digest of $J/s3_read_all_r3.sh'; exit 5; }
cd $J
setsid nohup env  bash $J/job.sh $J > $J/stdout.txt 2>&1 < /dev/null &
echo $! > $J/pid.txt
printf '{"name":"p10_r1","pid":%s,"launched_at":"%s","job_sha256":"fdd8f62e471bf8a3876b3e903d8a96b3a1cb2a1e9ed3c7dc9b21ed856c98d314","env":"","inputs":"s3_read_all_r3.sh:deec3702687e3cd2443a1a9bc6b9f9411118e4fcff355a6a2cbdfef36ba6b1ef"}\n' "$(cat $J/pid.txt)" "$(date -Iseconds)" > $J/launch.json
sleep 5
echo "LAUNCHED pid=$(cat $J/pid.txt)"
cat $J/launch.json
ps -o pid=,stat=,etimes=,args= -p "$(cat $J/pid.txt)" || echo "PID_GONE"
echo "== stdout.txt (first 20 lines)"; head -n 20 $J/stdout.txt
echo "CLOCK_END $(date '+%F %T %z')"
