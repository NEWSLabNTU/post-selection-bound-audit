# CL447 supplement 12 item 5: after the removal, the 243 reference product on 142 (outside the removed path) re-hashed
nvidia-smi -L
cd /tmp3/thsxw_wf/data/train-s02-batch-0001-wayformer-full-a2 || exit 3
date -Iseconds
timeout 280 nice -n 19 sha256sum -c <<'SUMS'
a60b7ccaada4d215ab2f9a601dc6485ae55d8d7f1b186ac3adc79daca00fa267  0.h5
c19fa662cefd2d767f234c490a85bcac413a222a2cf2f0438816a12a48de6e4c  file_list.pkl
4dc53cf927712dbf8099f597259c761ed0fb39d24a0c53f39e8b51201b9be008  provenance.jsonl
e3b2dcab0dea817eb8d4fceda9ba93076ab173a65dac03feb0f2c0db3cd163a1  full_sample.json
33374d6d80b8e4d59a6d26a0b16877f5f8001e55f946b90ed4942444c166f237  identities.json
SUMS
echo "check rc=$?"
test -e /tmp3/thsxw_wf/cl447_b142 && echo PRESENT || echo ABSENT
ps -u "$(id -u)" -o pid,etime,args | grep "formal_daemo[n]\|repack_daemo[n]" | cut -c1-160
date -Iseconds
