set -u
echo "== nvidia-smi"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo "== clock $(date -Is) host $(hostname)"
echo "== DELIVERY 20261007"
sha256sum -c - <<'LIST' 2>&1 | sed 's/^/CHECK 20261007 /'
864ec4109828ae53da58130a604087954ed805d8391f7bea252afbd78f35c9aa  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/certificate_r7_a01/access_check.json
298dad2702c416e21e0659233a6a8a1bc35c922eaaf047b7e186095481352ba7  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/certificate_r7_a01/audit.gpu.json
3651b05712010db16d36ce5584836c7f234314271022e28a437ca0bf3261e164  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/certificate_r7_a01/ledger/COMPLETE.json
898c808dc155fa934824c2c44607d5a94e3a0c74b4c235643697cafbec4ed140  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/certificate_r7_a01/parallel.gpu.json
23fd41a57d2ef83640674f2197796e0671f1b2a4af759aa8ffe7c4b525765149  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/certificate_r7_a01/ledger/HEADER.json
31ff7d906425459b86066d69eba3ea4073b2f65aad1014603c9d5260076edaf3  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/certificate_r7_a01/ledger/INDEX.json
3544a5262c72d8746e90b675ead41d9e69d2e1ddfa295be840e2f3c07240f60e  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/certificate_r7_a01/CERTIFICATE_RESULT.json
ec48a0489d95bc615ba902199d2219339eac15ed6b6ea98392b27ee77634b462  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/certificate_r7_a01/compare/RECEIPT.json
90860d2e85ae1a317880c1d6974818588a5154d4e456f22a148057b68118249e  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/certificate_r7_a01/compare/DIFFERENCES.jsonl
4646ee7e858e437c130b164d7b1d47dbd6a0258c1e104452a1ef4cd8c09600ea  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/final_checkpoint.json
13c6ba56e86840bdefd7dfec939af501d7ff7d8edc3ed02202925e39b2221d32  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal/COMPLETE.json
4b95273efa6089742bc65860b5f1e5012033ca2542d5904f12313d69e4a30938  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal.gpu.json
cb7754bba1cf8f3278c03325d96041d6cd7d06951864b46f24a773e73dee75f2  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal/HEADER.json
e1ff1f4510f132a03680f6be09d0fa871a5b8409fe65965e43e478497bf14a59  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal/INDEX.json
97f64e1c81d4a51324d79cbf19beb81ced8a31ca886a6f85e55d3db6fa314dd2  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/model_check.json
267289005f79fd0ef24c62a840e6748534af7e6a660a97a96e64adaf79eb42ef  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/certificate_r7_a01/SERIAL_AUDIT.json
LIST
du -sb /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/certificate_r7_a01/ledger | sed "s/^/SIZE 20261007 /"
echo "FILES 20261007 formal $(find /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal -type f | wc -l) certificate $(find /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/certificate_r7_a01/ledger -type f | wc -l)"
echo "HEADER 20261007 formal"; cat /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal/HEADER.json; echo
echo "FINAL 20261007"; cat /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/final_checkpoint.json; echo
echo "== gate receipts 20261007"; ls -la /tmp3/thsxw_wf/cl807/s07_gates_r1/records | grep -E "production_(RANK|B10)" || echo "NONE 20261007"
if test -f /tmp3/thsxw_wf/cl807/s07_gates_r1/records/production_RANK.json; then sha256sum /tmp3/thsxw_wf/cl807/s07_gates_r1/records/production_RANK.json; cat /tmp3/thsxw_wf/cl807/s07_gates_r1/records/production_RANK.json; echo; else echo "ABSENT /tmp3/thsxw_wf/cl807/s07_gates_r1/records/production_RANK.json"; fi
if test -f /tmp3/thsxw_wf/cl807/s07_gates_r1/records/production_B10.json; then sha256sum /tmp3/thsxw_wf/cl807/s07_gates_r1/records/production_B10.json; cat /tmp3/thsxw_wf/cl807/s07_gates_r1/records/production_B10.json; echo; else echo "ABSENT /tmp3/thsxw_wf/cl807/s07_gates_r1/records/production_B10.json"; fi
echo "== DELIVERY 20261008"
sha256sum -c - <<'LIST' 2>&1 | sed 's/^/CHECK 20261008 /'
ef0e694064eda5d5aeefb93fffb90e1dff6b582065737166475948612467b694  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/access_check.json
b61af892a5dbb6de3a01b8c0a6873d130bf49fc528622734367cf01eb9c0eda6  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/audit.gpu.json
6a1734027af9045b1ead0e2e87e26f24ef4dab1b851b9d1fc643f86ee0dd2e20  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/ledger/COMPLETE.json
55b2ff596bc07ab7cda90605257172b078ceecc5265f80c75614bd4f2f87adc2  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/parallel.gpu.json
5d15fd467eed0f51cacafa85be6386446fcc94c5f4a886e89f0300d140e24117  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/ledger/HEADER.json
ebf1b7eff4b334ca3bdd3f13393e95713f7bc2eea38bc2e8d5fe4e1e2434c4da  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/ledger/INDEX.json
ac990463ca9d9dbb57966e3758134e946cd3c8f6490b44e01f00bb296671bcae  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/CERTIFICATE_RESULT.json
000eee38f3ac801ed740c7be57392086d0bb653a77da2dc4740c1a59a99b1e35  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/compare/RECEIPT.json
9aba683352e8f3e53fbba547e396f0078d8bdb3c139a71c8a54441eb8c6eba56  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/compare/DIFFERENCES.jsonl
b8c79ed2d21a1425929c0c0077c82bd79c44c70e1232f718bde2f798e5276edc  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/final_checkpoint.json
a310cfca0fd40334d5e170233d9758d42219842c4180089be310b09748537bb8  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/formal/COMPLETE.json
f16bd4e1ad7003a31d3ebf2be116fcd27485418d31e6cb4b0f19b0e56b8e6538  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/formal.gpu.json
1be7a84deff43cd1240aff553b448d025aaf30ebd476bee349a81a07233fa6ba  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/formal/HEADER.json
23f2999d931aea3be7bf47bd66779e51d908a7cc11ec2df4e437e9023b04a798  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/formal/INDEX.json
836128f6a8beec21a451f7bc329723404a18e780ab8def389f992a68b9a65a41  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/model_check.json
db8a39f015b9fda190455efb2e7d2e9467cd8e512fc67ca08b3f6cc5ae4cb88a  /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/SERIAL_AUDIT.json
LIST
du -sb /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/formal /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/ledger | sed "s/^/SIZE 20261008 /"
echo "FILES 20261008 formal $(find /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/formal -type f | wc -l) certificate $(find /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/ledger -type f | wc -l)"
echo "HEADER 20261008 formal"; cat /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/formal/HEADER.json; echo
echo "FINAL 20261008"; cat /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/final_checkpoint.json; echo
echo "== gate receipts 20261008"; ls -la /tmp3/thsxw_wf/cl807/s08_gates_r1/records | grep -E "production_(RANK|B10)" || echo "NONE 20261008"
if test -f /tmp3/thsxw_wf/cl807/s08_gates_r1/records/production_RANK.json; then sha256sum /tmp3/thsxw_wf/cl807/s08_gates_r1/records/production_RANK.json; cat /tmp3/thsxw_wf/cl807/s08_gates_r1/records/production_RANK.json; echo; else echo "ABSENT /tmp3/thsxw_wf/cl807/s08_gates_r1/records/production_RANK.json"; fi
if test -f /tmp3/thsxw_wf/cl807/s08_gates_r1/records/production_B10.json; then sha256sum /tmp3/thsxw_wf/cl807/s08_gates_r1/records/production_B10.json; cat /tmp3/thsxw_wf/cl807/s08_gates_r1/records/production_B10.json; echo; else echo "ABSENT /tmp3/thsxw_wf/cl807/s08_gates_r1/records/production_B10.json"; fi
echo "== end $(date -Is)"
