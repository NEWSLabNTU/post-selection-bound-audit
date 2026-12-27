nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'
H=/home/thsxw/mtr_womd_label_free_3; T=/home/thsxw/cl1341_mtr_ledgers_from139_20261223/admin
one() { echo "FILE $1 $(sha256sum < "$2" | cut -c1-64) $(stat -c %s "$2")"; base64 -w 0 "$2"; echo; }
for s in 20261006 20261007 20261008; do
  one PRELABEL_$s.json $H/root/admin/PRELABEL_$s.json
  for k in START EXIT; do one ${k}_prelabel_${s}_01.json $H/root/admin/${k}_prelabel_${s}_01.json; done
done
for f in RELEASE.json chain.txt govern.log; do one $f $H/$f; done
for f in $T/ACCEPTED_0*.json; do one $(basename $f) $f; done
one receive_r4.log /home/thsxw/cl1341_transfer_code/receive_r4.log
one govern_r3.log /home/thsxw/cl1341_transfer_code/govern_r3.log
echo "LIST"; ls -la --time-style=full-iso $H $H/root $H/root/admin | cut -c30-200
