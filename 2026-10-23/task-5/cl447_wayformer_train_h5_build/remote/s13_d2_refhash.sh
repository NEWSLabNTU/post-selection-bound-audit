# CL447 supplement 13A item 1: the reference copy on 142 against the PASS receipt, before it is relayed
nvidia-smi -L
cd /tmp3/thsxw_wf/data/train-s02-batch-0001-wayformer-full-a2 || exit 3
date -Iseconds
timeout 280 nice -n 19 sha256sum -c <<'SUMS'
a60b7ccaada4d215ab2f9a601dc6485ae55d8d7f1b186ac3adc79daca00fa267  0.h5
c19fa662cefd2d767f234c490a85bcac413a222a2cf2f0438816a12a48de6e4c  file_list.pkl
4dc53cf927712dbf8099f597259c761ed0fb39d24a0c53f39e8b51201b9be008  provenance.jsonl
SUMS
echo "refhash rc=$?"
sha256sum full_sample.json identities.json
date -Iseconds
