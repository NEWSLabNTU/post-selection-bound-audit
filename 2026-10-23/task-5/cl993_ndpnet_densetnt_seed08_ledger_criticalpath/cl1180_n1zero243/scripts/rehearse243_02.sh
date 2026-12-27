nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1185 section 1 step 3 on 243: rehearsal of arm and again, version 02, with stand-in programs; CPU, no card, writes only under tests/t05
set -eu
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; T=$J/tests/t05; K=$T/job; O=$J/tests/t02/standin/yield_later; test -e $T && { echo REFUSED_exists; exit 1; }; mkdir -p $K/s0 $K/trial; cp -r $O/code $O/shards $O/free $O/repeat.log $O/r.json $K/
sed "s#$O#$K#g" $O/smi > $K/smi; chmod 755 $K/smi; grep -o '"other_starter": *"[^"]*"' $O/config.json; sed "s#$O#$K#g" $O/config.json | sed 's/"other_starter": *"[^"]*"/"other_starter": "CL1185_waits_for_no_other_starter"/' > $K/code/config_N1_02.json; grep -o '"other_starter": *"[^"]*"' $K/code/config_N1_02.json; echo "starter of the Wayformer subset alive now: $(pgrep -f 'start60\.py' | tr '\n' ' ')"
echo '{"window_s": 1.5, "check_s": 1, "speed": {"1": 1.0, "2": 1.6, "3": 1.5}}' > $K/standin.json
for s in 20261006 20261007 20261008; do echo $s > $K/s0/formal_s0_$s.npz; echo "{\"seed\": $s, \"windows\": 5858, \"npz_sha256\": \"$(sha256sum < $K/s0/formal_s0_$s.npz | cut -d' ' -f1)\"}" > $K/s0/formal_s0_$s.json; done
(cd $K; sha256sum code/*.py shards/* > SUMS); D=$(sha256sum < $K/SUMS | cut -d' ' -f1); E=$(sha256sum < $K/code/config_N1_02.json | cut -d' ' -f1); cp $J/trial/trial.log $J/trial/card_two.json $K/trial/
base64 -d > $T/arm243_n1_02.sh <<'B64'
bnZpZGlhLXNtaSAtLXF1ZXJ5LWdwdT1pbmRleCx1dWlkLG1lbW9yeS51c2VkLG1lbW9yeS5mcmVl
LHV0aWxpemF0aW9uLmdwdSAtLWZvcm1hdD1jc3Ysbm9oZWFkZXIKIyBDTDExODAgb24gMjQzOiBo
YW5ncyB1cCB0aGUgTkRQTmV0IHplcm8tYW1wbGl0dWRlIE4xIGpvYiAoZW50cnkgcjUsIHNlZWRz
IDA2IDA3IDA4LCA0OCBzaGFyZHMgZWFjaCwgMiw5OTYsNDYwIGZvcndhcmRzIHBlciBzZWVkKSBp
biB0bXV4IGNsMTE4MF9yZWguIEl0IHN0YXJ0cyBieSBpdHNlbGYgd2hlbiB0aGUgY29uZGl0aW9u
cyBvZiBDTDExODAgc2VjdGlvbiA0IGhvbGQuIE5vIGxhYmVscywgemVybyBhbXBsaXR1ZGUsIG5v
dGhpbmcgZGVsZXRlZCwgbm9ib2R5IHN0b3BwZWQuCnNldCAtZXUKSj0vbW50L2Rpc2sxL3Roc3h3
L2NsMTE4MF9uZHBuZXRfbjF6ZXJvMjQzL3Rlc3RzL3QwNS9qb2I7IFM9QFNACnRlc3QgIiQoc2hh
MjU2c3VtIDwgJEovU1VNUyB8IGN1dCAtZCcgJyAtZjEpIiA9ICIkUyIgfHwgeyBlY2hvICJSRUZV
U0VEOiBTVU1TIGlzIG5vdCB0aGUgYXBwcm92ZWQgb25lIjsgZXhpdCAxOyB9OyAoY2QgJEo7IHNo
YTI1NnN1bSAtYyAtLXF1aWV0IFNVTVMpIHx8IHsgZWNobyAiUkVGVVNFRDogYSBwcm9ncmFtIGRp
ZmZlcnMiOyBleGl0IDE7IH07IGVjaG8gU1VNU19PSwplY2hvICJAQ0AgICRKL2NvZGUvY29uZmln
X04xXzAyLmpzb24iIHwgc2hhMjU2c3VtIC1jIC0tcXVpZXQgfHwgeyBlY2hvICJSRUZVU0VEOiBj
b25maWdfTjFfMDIuanNvbiBpcyBub3QgdGhlIGFwcHJvdmVkIG9uZSI7IGV4aXQgMTsgfQppZiB0
bXV4IGhhcy1zZXNzaW9uIC10ICI9Y2wxMTgwX3JlaCIgMj4vZGV2L251bGw7IHRoZW4gZWNobyAi
UkVGVVNFRDogc2Vzc2lvbiBleGlzdHMiOyBleGl0IDE7IGZpOyB0ZXN0IC1lICRKL2pvYl9OMS5s
b2cgJiYgeyBlY2hvICJSRUZVU0VEOiBhcm1lZCBiZWZvcmUsIHVzZSBhZ2FpbjI0MyI7IGV4aXQg
MTsgfQpmb3IgcyBpbiAyMDI2MTAwNiAyMDI2MTAwNyAyMDI2MTAwODsgZG8gcHl0aG9uMyAtQiAt
ICRKL3MwL2Zvcm1hbF9zMF8kcyA8PCdQWScKaW1wb3J0IGhhc2hsaWIsIGpzb24sIHN5cwpkID0g
anNvbi5sb2FkKG9wZW4oc3lzLmFyZ3ZbMV0gKyAnLmpzb24nKSk7IGFzc2VydCBoYXNobGliLnNo
YTI1NihvcGVuKHN5cy5hcmd2WzFdICsgJy5ucHonLCAncmInKS5yZWFkKCkpLmhleGRpZ2VzdCgp
ID09IGRbJ25wel9zaGEyNTYnXSBhbmQgZFsnd2luZG93cyddID09IDU4NTg7IHByaW50KCdTMF9G
SUxFX09LJywgZFsnc2VlZCddLCBkWyducHpfc2hhMjU2J10pClBZCmRvbmUKZ3JlcCAtcSAnIFRS
SUFMX0VORCByYz0wJyAkSi90cmlhbC90cmlhbC5sb2cgfHwgeyBlY2hvICJSRUZVU0VEOiB0aGUg
dHdvLXdpbmRvdyBjYXJkIHRyaWFsIGhhcyBub3QgcGFzc2VkIjsgZXhpdCAxOyB9CnB5dGhvbjMg
LUIgLSAkSi90cmlhbC9jYXJkX3R3by5qc29uIDw8J1BZJwppbXBvcnQganNvbiwgc3lzCmQgPSBq
c29uLmxvYWQob3BlbihzeXMuYXJndlsxXSkpOyBnID0gZFsnZ2F0ZSddOyBwcmludCgnVFJJQUxf
UkVBRElORyByb3dzJywgZFsncm93cyddLCAnZXhwZWN0ZWQnLCBkWydleHBlY3RlZF9yb3dzJ10s
ICdleGl0JywgZFsnZXhpdCddLCBqc29uLmR1bXBzKGcpLCBqc29uLmR1bXBzKGRbJ25lZ2F0aXZl
cyddKSkKYXNzZXJ0IGRbJ2V4aXQnXSA9PSAwIGFuZCBkWydyb3dzJ10gPT0gZFsnZXhwZWN0ZWRf
cm93cyddID09IDU4OSBhbmQgZ1snb3Zlcl8xZTNfcm93cyddID09IDAgYW5kIGdbJ3RvcF9kaWZm
ZXJzX3Jvd3MnXSA9PSAwIGFuZCBsZW4oZFsnbmVnYXRpdmVzJ10pID09IDcgYW5kIHNldChkWydu
ZWdhdGl2ZXMnXS52YWx1ZXMoKSkgPT0geydmYWlscyBhcyByZXF1aXJlZCd9LCAnUkVGVVNFRDog
dGhlIHR3by13aW5kb3cgY2FyZCB0cmlhbCBoYXMgYSByZWFkaW5nIG92ZXIgdGhlIGxpbWl0JwpQ
WQpBPS9tbnQvZGlzazEvdGhzeHcvbmRwbmV0X2RlbnNldG50X2V2YWxwcmVwXzIwMjYxMjAzOyAk
QS92ZW52L2Jpbi9weXRob24gLUIgJEovY29kZS9ydW5uZXIucHkgJEovY29kZS9jb25maWdfTjFf
MDIuanNvbiBjaGVjawp0bXV4IG5ldy1zZXNzaW9uIC1kIC1zIGNsMTE4MF9yZWggIiRBL3ZlbnYv
YmluL3B5dGhvbiAtQiAkSi9jb2RlL3J1bm5lci5weSAkSi9jb2RlL2NvbmZpZ19OMV8wMi5qc29u
ID4+ICRKL2pvYl9OMS5sb2cgMj4mMSI7IHNsZWVwIDE1OyB0bXV4IGxzOyBjYXQgJEovam9iX04x
LmxvZzsgbnZpZGlhLXNtaSAtLXF1ZXJ5LWNvbXB1dGUtYXBwcz1waWQsdXNlZF9tZW1vcnkgLS1m
b3JtYXQ9Y3N2LG5vaGVhZGVyCg==
B64
base64 -d > $T/again243_n1_02.sh <<'B64'
bnZpZGlhLXNtaSAtLXF1ZXJ5LWdwdT1pbmRleCxtZW1vcnkudXNlZCxtZW1vcnkuZnJlZSx1dGls
aXphdGlvbi5ncHUgLS1mb3JtYXQ9Y3N2LG5vaGVhZGVyCiMgQ0wxMTgwIG9uIDI0Mzogc3RhcnRz
IHRoZSBzYW1lIGFwcHJvdmVkIGpvYiBhZ2FpbiBhZnRlciBpdCBlbmRlZCAoWUlFTEQgb3IgYSBz
dG9wIHRoYXQgd2FzIGxvb2tlZCBpbnRvKS4gU2hhcmRzIGluIGRvbmUvIGFyZSBza2lwcGVkLiBU
aGUgWUlFTEQgZmlsZSBpcyByZW5hbWVkLCBub3QgZGVsZXRlZC4Kc2V0IC1ldQpKPS9tbnQvZGlz
azEvdGhzeHcvY2wxMTgwX25kcG5ldF9uMXplcm8yNDMvdGVzdHMvdDA1L2pvYjsgKGNkICRKOyBz
aGEyNTZzdW0gLWMgLS1xdWlldCBTVU1TKSB8fCB7IGVjaG8gIlJFRlVTRUQ6IGEgcHJvZ3JhbSBk
aWZmZXJzIjsgZXhpdCAxOyB9CmVjaG8gIkBDQCAgJEovY29kZS9jb25maWdfTjFfMDIuanNvbiIg
fCBzaGEyNTZzdW0gLWMgLS1xdWlldCB8fCB7IGVjaG8gIlJFRlVTRUQ6IGNvbmZpZ19OMV8wMi5q
c29uIGlzIG5vdCB0aGUgYXBwcm92ZWQgb25lIjsgZXhpdCAxOyB9CmlmIHRtdXggaGFzLXNlc3Np
b24gLXQgIj1jbDExODBfcmVoIiAyPi9kZXYvbnVsbDsgdGhlbiBlY2hvICJSRUZVU0VEOiBzZXNz
aW9uIGV4aXN0cyI7IGV4aXQgMTsgZmk7IHRhaWwgLTEgJEovam9iX04xLmxvZyB8IGdyZXAgLXEg
JyBKT0JfRU5EIHJjPScgfHwgeyBlY2hvICJSRUZVU0VEOiBubyBlbmQgbGluZSBvZiB0aGUgbGFz
dCBzZXNzaW9uIjsgZXhpdCAxOyB9CnRlc3QgLWUgJEovWUlFTEQgJiYgbXYgLW4gJEovWUlFTEQg
JEovWUlFTERfZW5kZWRfJChkYXRlICslWSVtJWRUJUglTSVTKQp0bXV4IG5ldy1zZXNzaW9uIC1k
IC1zIGNsMTE4MF9yZWggIi9tbnQvZGlzazEvdGhzeHcvbmRwbmV0X2RlbnNldG50X2V2YWxwcmVw
XzIwMjYxMjAzL3ZlbnYvYmluL3B5dGhvbiAtQiAkSi9jb2RlL3J1bm5lci5weSAkSi9jb2RlL2Nv
bmZpZ19OMV8wMi5qc29uID4+ICRKL2pvYl9OMS5sb2cgMj4mMSI7IHNsZWVwIDE1OyB0bXV4IGxz
OyB0YWlsIC01ICRKL2pvYl9OMS5sb2cgfCBjdXQgLWMxLTQwMAo=
B64
base64 -d > $T/yield243_n1_01.sh <<'B64'
bnZpZGlhLXNtaSAtLXF1ZXJ5LWdwdT1pbmRleCxtZW1vcnkudXNlZCxtZW1vcnkuZnJlZSx1dGls
aXphdGlvbi5ncHUgLS1mb3JtYXQ9Y3N2LG5vaGVhZGVyCiMgQ0wxMTgwIG9uIDI0MzogZ2l2ZXMg
dGhlIGNhcmQgYmFjay4gVGhlIHNoYXJkcyBhdCB3b3JrIGFyZSBmaW5pc2hlZCBhbmQgY2hlY2tl
ZCAodXAgdG8gYWJvdXQgMS41IGgpLCB0aGVuIHRoZSBqb2IgZW5kcyB3aXRoIDkxLiBTdG9wcyBu
byBwcm9jZXNzLgpzZXQgLWV1Cko9L21udC9kaXNrMS90aHN4dy9jbDExODBfbmRwbmV0X24xemVy
bzI0My90ZXN0cy90MDUvam9iOyB0ZXN0IC1lICRKL2pvYl9OMS5sb2cgfHwgeyBlY2hvICJSRUZV
U0VEOiBub3QgYXJtZWQiOyBleGl0IDE7IH07IGRhdGUgLUlzID4gJEovWUlFTEQ7IGVjaG8gIllJ
RUxEICQoY2F0ICRKL1lJRUxEKSI7IHRhaWwgLTMgJEovam9iX04xLmxvZyB8IGN1dCAtYzEtMzAw
Cg==
B64
base64 -d > $T/progress243_n1_01.sh <<'B64'
bnZpZGlhLXNtaSAtLXF1ZXJ5LWdwdT1pbmRleCxtZW1vcnkudXNlZCxtZW1vcnkuZnJlZSx1dGls
aXphdGlvbi5ncHUgLS1mb3JtYXQ9Y3N2LG5vaGVhZGVyCiMgQ0wxMTgwIG9uIDI0MywgcmVhZCBv
bmx5OiB3aGVyZSB0aGUgemVybyBOMSBqb2IgaXMuIFByaW50cyBjb3VudHMgYW5kIHJlYWRpbmdz
IG9mIGdhdGUgUiwgbm8gcHJlZGljdGlvbnMuCko9L21udC9kaXNrMS90aHN4dy9jbDExODBfbmRw
bmV0X24xemVybzI0My90ZXN0cy90MDUvam9iOyBQPSR7UDotTjF9OyBlY2hvICJOT1cgJChkYXRl
IC1JcykiOyBkZiAtQjEgLS1vdXRwdXQ9YXZhaWwgL21udC9kaXNrMSB8IHRhaWwgLTE7IGxzICRK
L1lJRUxEIDI+L2Rldi9udWxsCmZvciBzIGluIDIwMjYxMDA2IDIwMjYxMDA3IDIwMjYxMDA4OyBk
byBlY2hvICJTRUVEICRzIGRvbmUgJChscyAkSi9kb25lIDI+L2Rldi9udWxsIHwgZ3JlcCAtYyAk
e1B9XyRzKSBvZiA0OCI7IGRvbmU7IGNhdCAkSi9SQVRFU18kUC5qc29uIDI+L2Rldi9udWxsOyBl
Y2hvCmdyZXAgIiBHQVRFX1JfSElUIFx8IFJBVEUgXHwgU0VFRF9ET05FIFx8IENBUkRfTUVNT1JZ
XHwgSk9CXyIgJEovam9iXyRQLmxvZyB8IHRhaWwgLTEyIHwgY3V0IC1jMS00MDA7IHRhaWwgLTQg
JEovam9iXyRQLmxvZyB8IGN1dCAtYzEtNDAwOyBudmlkaWEtc21pIC0tcXVlcnktY29tcHV0ZS1h
cHBzPXBpZCx1c2VkX21lbW9yeSAtLWZvcm1hdD1jc3Ysbm9oZWFkZXI7IHRtdXggbHMK
B64
for f in $T/*.sh; do sed -i "s/@S@/$D/; s/@C@/$E/" $f; done
set +e; r() { echo "== $1 ($2)"; bash $T/$1.sh; echo "EXIT $?"; }; alive() { tmux has-session -t "=cl1180_reh" 2>/dev/null && echo SESSION_THERE || echo NO_SESSION; }
cp $K/code/config_N1_02.json $T/config_good; echo ' ' >> $K/code/config_N1_02.json; r arm243_n1_02 "configuration changed by one space: must refuse"; alive; cp $T/config_good $K/code/config_N1_02.json
sed 's/"over_1e3_rows": 0/"over_1e3_rows": 1/' $J/trial/card_two.json > $K/trial/card_two.json; cmp -s $J/trial/card_two.json $K/trial/card_two.json && echo NOT_CHANGED; r arm243_n1_02 "one row over 1e-3 m in the trial reading: must refuse"; alive; cp $J/trial/card_two.json $K/trial/card_two.json
r arm243_n1_02 "must start"; alive; r progress243_n1_01 "must print"; r yield243_n1_01 "must end the job"; for i in $(seq 60); do tail -1 $K/job_N1.log | grep -q ' JOB_END ' && break; sleep 1; done; sleep 1; tail -1 $K/job_N1.log
echo ' ' >> $K/code/config_N1_02.json; r again243_n1_02 "configuration changed: must refuse"; alive; cp $T/config_good $K/code/config_N1_02.json; r again243_n1_02 "must go on"; for i in $(seq 100); do tail -1 $K/job_N1.log | grep -q ' JOB_END ' && break; sleep 1; done; tail -1 $K/job_N1.log; echo "done $(ls $K/done | wc -l) of 12 starts $(grep -c ' SHARD_START ' $K/job_N1.log)"; tmux ls
