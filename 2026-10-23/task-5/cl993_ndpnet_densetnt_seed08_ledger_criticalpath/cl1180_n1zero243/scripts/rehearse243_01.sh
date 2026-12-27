nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1180 rehearsal on 243 of arm, yield, again and progress with stand-in programs; CPU, no card, writes only under tests/t04
set -eu
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; T=$J/tests/t04; K=$T/job; O=$J/tests/t02/standin/yield_later; test -e $T && { echo REFUSED_exists; exit 1; }; mkdir -p $K/s0 $K/trial; cp -r $O/code $O/shards $O/free $O/repeat.log $O/r.json $K/
sed "s#$O#$K#g" $O/smi > $K/smi; chmod 755 $K/smi; sed "s#$O#$K#g" $O/config.json > $K/code/config_N1.json; echo '{"window_s": 1.5, "check_s": 1, "speed": {"1": 1.0, "2": 1.6, "3": 1.5}}' > $K/standin.json
for s in 20261006 20261007 20261008; do echo $s > $K/s0/formal_s0_$s.npz; echo "{\"seed\": $s, \"windows\": 5858, \"npz_sha256\": \"$(sha256sum < $K/s0/formal_s0_$s.npz | cut -d' ' -f1)\"}" > $K/s0/formal_s0_$s.json; done
(cd $K; sha256sum code/*.py code/config_N1.json shards/* > SUMS); D=$(sha256sum < $K/SUMS | cut -d' ' -f1)
base64 -d > $T/arm243_n1_01.sh <<'B64'
bnZpZGlhLXNtaSAtLXF1ZXJ5LWdwdT1pbmRleCx1dWlkLG1lbW9yeS51c2VkLG1lbW9yeS5mcmVl
LHV0aWxpemF0aW9uLmdwdSAtLWZvcm1hdD1jc3Ysbm9oZWFkZXIKIyBDTDExODAgb24gMjQzOiBo
YW5ncyB1cCB0aGUgTkRQTmV0IHplcm8tYW1wbGl0dWRlIE4xIGpvYiAoZW50cnkgcjUsIHNlZWRz
IDA2IDA3IDA4LCA0OCBzaGFyZHMgZWFjaCwgMiw5OTYsNDYwIGZvcndhcmRzIHBlciBzZWVkKSBp
biB0bXV4IGNsMTE4MF9yZWguIEl0IHN0YXJ0cyBieSBpdHNlbGYgd2hlbiB0aGUgY29uZGl0aW9u
cyBvZiBDTDExODAgc2VjdGlvbiA0IGhvbGQuIE5vIGxhYmVscywgemVybyBhbXBsaXR1ZGUsIG5v
dGhpbmcgZGVsZXRlZCwgbm9ib2R5IHN0b3BwZWQuCnNldCAtZXUKSj0vbW50L2Rpc2sxL3Roc3h3
L2NsMTE4MF9uZHBuZXRfbjF6ZXJvMjQzL3Rlc3RzL3QwNC9qb2I7IFM9QFNACnRlc3QgIiQoc2hh
MjU2c3VtIDwgJEovU1VNUyB8IGN1dCAtZCcgJyAtZjEpIiA9ICIkUyIgfHwgeyBlY2hvICJSRUZV
U0VEOiBTVU1TIGlzIG5vdCB0aGUgYXBwcm92ZWQgb25lIjsgZXhpdCAxOyB9OyAoY2QgJEo7IHNo
YTI1NnN1bSAtYyAtLXF1aWV0IFNVTVMpIHx8IHsgZWNobyAiUkVGVVNFRDogYSBwcm9ncmFtIGRp
ZmZlcnMiOyBleGl0IDE7IH07IGVjaG8gU1VNU19PSwppZiB0bXV4IGhhcy1zZXNzaW9uIC10ICI9
Y2wxMTgwX3JlaCIgMj4vZGV2L251bGw7IHRoZW4gZWNobyAiUkVGVVNFRDogc2Vzc2lvbiBleGlz
dHMiOyBleGl0IDE7IGZpOyB0ZXN0IC1lICRKL2pvYl9OMS5sb2cgJiYgeyBlY2hvICJSRUZVU0VE
OiBhcm1lZCBiZWZvcmUsIHVzZSBhZ2FpbjI0MyI7IGV4aXQgMTsgfQpmb3IgcyBpbiAyMDI2MTAw
NiAyMDI2MTAwNyAyMDI2MTAwODsgZG8gcHl0aG9uMyAtQiAtICRKL3MwL2Zvcm1hbF9zMF8kcyA8
PCdQWScKaW1wb3J0IGhhc2hsaWIsIGpzb24sIHN5cwpkID0ganNvbi5sb2FkKG9wZW4oc3lzLmFy
Z3ZbMV0gKyAnLmpzb24nKSk7IGFzc2VydCBoYXNobGliLnNoYTI1NihvcGVuKHN5cy5hcmd2WzFd
ICsgJy5ucHonLCAncmInKS5yZWFkKCkpLmhleGRpZ2VzdCgpID09IGRbJ25wel9zaGEyNTYnXSBh
bmQgZFsnd2luZG93cyddID09IDU4NTg7IHByaW50KCdTMF9GSUxFX09LJywgZFsnc2VlZCddLCBk
WyducHpfc2hhMjU2J10pClBZCmRvbmUKZ3JlcCAtcSAnIFRSSUFMX0VORCByYz0wJyAkSi90cmlh
bC90cmlhbC5sb2cgfHwgeyBlY2hvICJSRUZVU0VEOiB0aGUgdHdvLXdpbmRvdyBjYXJkIHRyaWFs
IGhhcyBub3QgcGFzc2VkIjsgZXhpdCAxOyB9CkE9L21udC9kaXNrMS90aHN4dy9uZHBuZXRfZGVu
c2V0bnRfZXZhbHByZXBfMjAyNjEyMDM7ICRBL3ZlbnYvYmluL3B5dGhvbiAtQiAkSi9jb2RlL3J1
bm5lci5weSAkSi9jb2RlL2NvbmZpZ19OMS5qc29uIGNoZWNrCnRtdXggbmV3LXNlc3Npb24gLWQg
LXMgY2wxMTgwX3JlaCAiJEEvdmVudi9iaW4vcHl0aG9uIC1CICRKL2NvZGUvcnVubmVyLnB5ICRK
L2NvZGUvY29uZmlnX04xLmpzb24gPj4gJEovam9iX04xLmxvZyAyPiYxIjsgc2xlZXAgMTU7IHRt
dXggbHM7IGNhdCAkSi9qb2JfTjEubG9nOyBudmlkaWEtc21pIC0tcXVlcnktY29tcHV0ZS1hcHBz
PXBpZCx1c2VkX21lbW9yeSAtLWZvcm1hdD1jc3Ysbm9oZWFkZXIK
B64
base64 -d > $T/yield243_n1_01.sh <<'B64'
bnZpZGlhLXNtaSAtLXF1ZXJ5LWdwdT1pbmRleCxtZW1vcnkudXNlZCxtZW1vcnkuZnJlZSx1dGls
aXphdGlvbi5ncHUgLS1mb3JtYXQ9Y3N2LG5vaGVhZGVyCiMgQ0wxMTgwIG9uIDI0MzogZ2l2ZXMg
dGhlIGNhcmQgYmFjay4gVGhlIHNoYXJkcyBhdCB3b3JrIGFyZSBmaW5pc2hlZCBhbmQgY2hlY2tl
ZCAodXAgdG8gYWJvdXQgMS41IGgpLCB0aGVuIHRoZSBqb2IgZW5kcyB3aXRoIDkxLiBTdG9wcyBu
byBwcm9jZXNzLgpzZXQgLWV1Cko9L21udC9kaXNrMS90aHN4dy9jbDExODBfbmRwbmV0X24xemVy
bzI0My90ZXN0cy90MDQvam9iOyB0ZXN0IC1lICRKL2pvYl9OMS5sb2cgfHwgeyBlY2hvICJSRUZV
U0VEOiBub3QgYXJtZWQiOyBleGl0IDE7IH07IGRhdGUgLUlzID4gJEovWUlFTEQ7IGVjaG8gIllJ
RUxEICQoY2F0ICRKL1lJRUxEKSI7IHRhaWwgLTMgJEovam9iX04xLmxvZyB8IGN1dCAtYzEtMzAw
Cg==
B64
base64 -d > $T/again243_n1_01.sh <<'B64'
bnZpZGlhLXNtaSAtLXF1ZXJ5LWdwdT1pbmRleCxtZW1vcnkudXNlZCxtZW1vcnkuZnJlZSx1dGls
aXphdGlvbi5ncHUgLS1mb3JtYXQ9Y3N2LG5vaGVhZGVyCiMgQ0wxMTgwIG9uIDI0Mzogc3RhcnRz
IHRoZSBzYW1lIGFwcHJvdmVkIGpvYiBhZ2FpbiBhZnRlciBpdCBlbmRlZCAoWUlFTEQgb3IgYSBz
dG9wIHRoYXQgd2FzIGxvb2tlZCBpbnRvKS4gU2hhcmRzIGluIGRvbmUvIGFyZSBza2lwcGVkLiBU
aGUgWUlFTEQgZmlsZSBpcyByZW5hbWVkLCBub3QgZGVsZXRlZC4Kc2V0IC1ldQpKPS9tbnQvZGlz
azEvdGhzeHcvY2wxMTgwX25kcG5ldF9uMXplcm8yNDMvdGVzdHMvdDA0L2pvYjsgKGNkICRKOyBz
aGEyNTZzdW0gLWMgLS1xdWlldCBTVU1TKSB8fCB7IGVjaG8gIlJFRlVTRUQ6IGEgcHJvZ3JhbSBk
aWZmZXJzIjsgZXhpdCAxOyB9CmlmIHRtdXggaGFzLXNlc3Npb24gLXQgIj1jbDExODBfcmVoIiAy
Pi9kZXYvbnVsbDsgdGhlbiBlY2hvICJSRUZVU0VEOiBzZXNzaW9uIGV4aXN0cyI7IGV4aXQgMTsg
Zmk7IHRhaWwgLTEgJEovam9iX04xLmxvZyB8IGdyZXAgLXEgJyBKT0JfRU5EIHJjPScgfHwgeyBl
Y2hvICJSRUZVU0VEOiBubyBlbmQgbGluZSBvZiB0aGUgbGFzdCBzZXNzaW9uIjsgZXhpdCAxOyB9
CnRlc3QgLWUgJEovWUlFTEQgJiYgbXYgLW4gJEovWUlFTEQgJEovWUlFTERfZW5kZWRfJChkYXRl
ICslWSVtJWRUJUglTSVTKQp0bXV4IG5ldy1zZXNzaW9uIC1kIC1zIGNsMTE4MF9yZWggIi9tbnQv
ZGlzazEvdGhzeHcvbmRwbmV0X2RlbnNldG50X2V2YWxwcmVwXzIwMjYxMjAzL3ZlbnYvYmluL3B5
dGhvbiAtQiAkSi9jb2RlL3J1bm5lci5weSAkSi9jb2RlL2NvbmZpZ19OMS5qc29uID4+ICRKL2pv
Yl9OMS5sb2cgMj4mMSI7IHNsZWVwIDE1OyB0bXV4IGxzOyB0YWlsIC01ICRKL2pvYl9OMS5sb2cg
fCBjdXQgLWMxLTQwMAo=
B64
base64 -d > $T/progress243_n1_01.sh <<'B64'
bnZpZGlhLXNtaSAtLXF1ZXJ5LWdwdT1pbmRleCxtZW1vcnkudXNlZCxtZW1vcnkuZnJlZSx1dGls
aXphdGlvbi5ncHUgLS1mb3JtYXQ9Y3N2LG5vaGVhZGVyCiMgQ0wxMTgwIG9uIDI0MywgcmVhZCBv
bmx5OiB3aGVyZSB0aGUgemVybyBOMSBqb2IgaXMuIFByaW50cyBjb3VudHMgYW5kIHJlYWRpbmdz
IG9mIGdhdGUgUiwgbm8gcHJlZGljdGlvbnMuCko9L21udC9kaXNrMS90aHN4dy9jbDExODBfbmRw
bmV0X24xemVybzI0My90ZXN0cy90MDQvam9iOyBQPSR7UDotTjF9OyBlY2hvICJOT1cgJChkYXRl
IC1JcykiOyBkZiAtQjEgLS1vdXRwdXQ9YXZhaWwgL21udC9kaXNrMSB8IHRhaWwgLTE7IGxzICRK
L1lJRUxEIDI+L2Rldi9udWxsCmZvciBzIGluIDIwMjYxMDA2IDIwMjYxMDA3IDIwMjYxMDA4OyBk
byBlY2hvICJTRUVEICRzIGRvbmUgJChscyAkSi9kb25lIDI+L2Rldi9udWxsIHwgZ3JlcCAtYyAk
e1B9XyRzKSBvZiA0OCI7IGRvbmU7IGNhdCAkSi9SQVRFU18kUC5qc29uIDI+L2Rldi9udWxsOyBl
Y2hvCmdyZXAgIiBHQVRFX1JfSElUIFx8IFJBVEUgXHwgU0VFRF9ET05FIFx8IENBUkRfTUVNT1JZ
XHwgSk9CXyIgJEovam9iXyRQLmxvZyB8IHRhaWwgLTEyIHwgY3V0IC1jMS00MDA7IHRhaWwgLTQg
JEovam9iXyRQLmxvZyB8IGN1dCAtYzEtNDAwOyBudmlkaWEtc21pIC0tcXVlcnktY29tcHV0ZS1h
cHBzPXBpZCx1c2VkX21lbW9yeSAtLWZvcm1hdD1jc3Ysbm9oZWFkZXI7IHRtdXggbHMK
B64
for f in $T/*.sh; do sed -i "s/@S@/$D/" $f; done
set +e; r() { echo "== $1 ($2)"; bash $T/$1.sh; echo "EXIT $?"; }
r arm243_n1_01 "no trial result: must refuse"; echo "x TRIAL_END rc=0" > $K/trial/trial.log; cp $K/SUMS $T/SUMS_good; echo "0  x" >> $K/SUMS; r arm243_n1_01 "other SUMS: must refuse"; cp $T/SUMS_good $K/SUMS
r arm243_n1_01 "must start"; r arm243_n1_01 "second time: must refuse"; r progress243_n1_01 "must print"; r yield243_n1_01 "must end the job"; for i in $(seq 40); do tail -1 $K/job_N1.log | grep -q ' JOB_END ' && break; sleep 1; done; sleep 1; tail -1 $K/job_N1.log
r again243_n1_01 "must go on"; for i in $(seq 90); do tail -1 $K/job_N1.log | grep -q ' JOB_END ' && break; sleep 1; done; tail -1 $K/job_N1.log; echo "done $(ls $K/done | wc -l) of 12 starts $(grep -c ' SHARD_START ' $K/job_N1.log)"; ls $K | grep YIELD; tmux ls
