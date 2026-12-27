nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# Arms seed 08 attempt a0002: the chain starts the training by itself once seed 07 has finished.
set -euo pipefail
umask 077
R=/tmp3/thsxw_mtr_formal
B=$R/mtr08_gpu1_20261219
K=$R/control/cl829-mtr-nuplan-s20261008-gpu1
W=$R/mtr0708_resume/package_r1/tools/auto_resume_142.py
date -Is
test ! -e $B/state_chain
test ! -e $B/state_resume
test ! -e $R/runs/cl829-mtr-nuplan-s20261008-a0002
echo "07679b10eb14b5a2192b63be3b0679bc01acc7554ee737f409b83cf03715b454  $B/chain_mtr08_gpu1.py" | sha256sum -c
echo "8085c78d214045b412cefefe9f8f132582f2768b14ed89714042e35386c463fd  $B/facts/CHAIN_FACTS.json" | sha256sum -c
echo "a41582c1b12d6ab5c00248e27165b0b0d780fa4166446c3b6bfb65adc84cbe23  $B/facts/FACTS_S08_A0002.json" | sha256sum -c
echo "594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a  $W" | sha256sum -c
echo "cd097f25c632d81ed71285c391187fa19ef3a6d68d68e3569cd9aff1278e20ac  $K/MTR_NUPLAN_S20261008_A0002.json" | sha256sum -c
echo "17cea9fecdf5eb3f910b042aa4c0b1edd84abf2001ee643e781f9a33eb178cf3  $K/launch_08_a0002.py" | sha256sum -c
test ! -e $K/RELEASE_S08_A0002.json
printf '%s\n' '{"attempt": "cl829-mtr-nuplan-s20261008-a0002", "config_sha256": "cd097f25c632d81ed71285c391187fa19ef3a6d68d68e3569cd9aff1278e20ac", "facts_sha256": "8085c78d214045b412cefefe9f8f132582f2768b14ed89714042e35386c463fd", "launcher_sha256": "17cea9fecdf5eb3f910b042aa4c0b1edd84abf2001ee643e781f9a33eb178cf3", "program_sha256": "07679b10eb14b5a2192b63be3b0679bc01acc7554ee737f409b83cf03715b454", "release_doc": "complete.md", "release_doc_sha256": "e2eda0ebab11aea494c236ea3e3726c0bd231f94e609414090897964cdaff2d3", "schema": "mtr08-gpu1-release-v1"}' > $K/RELEASE_S08_A0002.json
echo "13752c04ab0494ee29edcf99afeccac6927d1d48123e70c5c342db6356b50ebc  $K/RELEASE_S08_A0002.json" | sha256sum -c
test ! -e $K/RELEASE_RESUME_S08.json
printf '%s\n' '{"facts_sha256": "a41582c1b12d6ab5c00248e27165b0b0d780fa4166446c3b6bfb65adc84cbe23", "program_sha256": "594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a", "release_doc": "complete.md", "release_doc_sha256": "e2eda0ebab11aea494c236ea3e3726c0bd231f94e609414090897964cdaff2d3", "schema": "cl1017-21-mtr-resume-release-v1", "seed": 20261008}' > $K/RELEASE_RESUME_S08.json
echo "d1d4c320e4156d7131aead603c3fd8716bef830f1ae394d57dfe8ac4d85a6d4d  $K/RELEASE_RESUME_S08.json" | sha256sum -c
setsid nohup /usr/bin/python3 -I -S -B $W --facts $B/facts/FACTS_S08_A0002.json --facts-sha256 a41582c1b12d6ab5c00248e27165b0b0d780fa4166446c3b6bfb65adc84cbe23 > $B/watch_stdout.txt 2>&1 < /dev/null &
setsid nohup /usr/bin/python3 -I -S -B $B/chain_mtr08_gpu1.py --facts $B/facts/CHAIN_FACTS.json --facts-sha256 8085c78d214045b412cefefe9f8f132582f2768b14ed89714042e35386c463fd > $B/chain_stdout.txt 2>&1 < /dev/null &
sleep 12
pgrep -af "FACTS_S08_A0002.json|CHAIN_FACTS.json"
cat $B/state_resume/watch.log $B/state_chain/chain.log
cat $B/watch_stdout.txt $B/chain_stdout.txt
date -Is
echo ARMED_A0002
