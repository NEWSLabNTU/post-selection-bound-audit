nvidia-smi --query-gpu=index,uuid,name,driver_version,memory.free,memory.used,utilization.gpu --format=csv,noheader || exit 2
set -eu
umask 077
# K7 cause run of seed 07, one send.  Every check below comes before the first write: NOT_ISSUED means nothing was created or started.
E=/home/thsxw/mtr_eval_118_20261212
P=$E/prod_r1
D=$P/diag_64k7_s07_a01
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
NEED=14336
stop() { echo "NOT_ISSUED $1"; exit 3; }
date -Is
[ "$(hostname)" = newslab-118-server ] || stop host
[ "$(id -un)" = thsxw ] || stop user
[ ! -e $D ] || stop 'target folder exists'
sha256sum -c --quiet <<EOF_SITE || stop 'site file differs'
8708d533e96067e028e30fe2c176446ac9878d09c3d0078254dbfb9b132461f9  $P/diag_64k7/diag_float64_r3.py
d6fc56b9b739b155071afef90df80fbfad6c2cd8949a71fc78f0a5f92b7ec537  $P/diag_64k7/diag_map_selection_r2.py
85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f  $P/diag_64k7/judge_float64_r2.py
6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e  $P/tools/ledger_4090_r2.py
9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79  $P/tools/ledger_4090_s07_pc.py
8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d  $P/tools/compare_ledgers.py
99c75e7e382741b6718cd7fd47abf2de53be105ea0b0dcb2030b1d6a68dcaeda  $P/jobs/checks_gpu1_s07/gpu1_originals_s07.json
48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2  $P/payload/EVAL_07_118_GPU1.json
8814d9ceda863e6bce8ae9757c29e671e9d9df0dd879a4382967982e95c82fe7  $E/payload/WEIGHTS_07_E40.json
b45874cd1a51206ffdc769c25e7d46f7427597ebc25401da403c6c41581edffb  $E/payload/A1_DERIVED_FROM_06_SEED07.json
643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192  $E/tools/formal_model_118.py
d4eb76487a8fca85ce8ceb31e0c18843b1a916f11ac163c25b42c41d230c1492  $E/tree/label_free_entry/throughput/entry_tp.py
6580fd95caaf7f216aa2072adae5050527f32f97f0fe9aa6505487ef7aab094d  $E/tree/label_free_entry/throughput/mtr_adapter_tp.py
9860bcbbf344d173a0f8ec3d7e8bb9f3455620720c728d28c31901a69514084b  /home/thsxw/cl820/cl823/src/unitraj/models/mtr/MTR.py
EOF_SITE
ROW=$(nvidia-smi -i $CARD --query-gpu=index,uuid,name,driver_version,memory.free --format=csv,noheader,nounits) || stop 'card reading'
[ "${ROW%, *}" = "1, $CARD, NVIDIA GeForce RTX 4090, 615.71.09" ] || stop 'card identity'
FREE=${ROW##*, }
case $FREE in ''|*[!0-9]*) stop 'card memory reading' ;; esac
[ "$FREE" -ge $NEED ] || stop "card memory $FREE MiB, needed $NEED"
[ "$(df --output=avail -k $P | tail -n 1)" -ge 41943040 ] || stop 'local disk below 40 GiB'
mkdir $D
cd $D
cp $P/diag_64k7/diag_float64_r3.py $P/diag_64k7/diag_map_selection_r2.py $P/diag_64k7/judge_float64_r2.py .
