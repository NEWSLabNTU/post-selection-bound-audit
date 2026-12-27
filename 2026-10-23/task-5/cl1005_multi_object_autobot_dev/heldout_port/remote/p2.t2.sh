# step B1: label-side code (v2), synthetic labels, configs, reference by the registered code.  No start of the label process.
nvidia-smi --query-gpu=index,memory.free,memory.used --format=csv,noheader
df -B1 --output=target,avail /home /mnt/evo
R=/home/thsxw/cl131/cl1005_multiobj/heldout; W=/home/thsxw/cl999_ho7b_decision; M=ee35dc8b9f447e756df1fc309418223a33f2ac15c722ce7d887c9f82ca31c2c5
for d in v2 reh_code standin reh launch; do [ -e $R/$d ] && { echo "STOP: $d exists"; exit 3; }; done
[ "$(sha256sum $R/prelabel/__RUN__/MANIFEST.json | cut -c1-64)" = $M ] || { echo "STOP: seal"; exit 3; }
umask 077; mkdir $R/v2 $R/reh_code $R/reh $R/launch $R/pkg___VER__ $R/release && cd $R/pkg___VER__ && echo '__B64__' | base64 -d > deploy.tar
[ "$(sha256sum deploy.tar | cut -c1-64)" = __TARSHA__ ] || { echo "STOP: tar digest"; exit 4; }
tar -xf deploy.tar
cp cl1005_core.py join_labels.py ho_common.py ho_core.py ho_child.py ho_pool.py ho_label.py ho_reader.py make_config.py ho_sandbox.sh env.sh ho_tables.json $R/v2/ && chmod 700 $R/v2/ho_sandbox.sh
cp make_standin.py reference.py join_registered.py join_stats.py join_supp.py check_run.py make_reh.py preflight_real.py registered_real.json $R/reh_code/
cp APPROVAL_RECORD_7B_SIGNED.md $R/release/
cd $R/v2 && sha256sum * && . ./env.sh && cd $R/reh_code && sha256sum *
N="nice -n 19 python -I -B"; S=$R/standin
echo $M | $N make_standin.py $R/v2 $R/cfg/prelabel___RUN__.json $S || exit 5
echo '{}' > $R/tmp/empty.json
$N $R/v2/make_config.py label $R/cfg/label_ref.json standin $R/prelabel/__RUN__ $M $R/reh_code/registered_real.json $S/extra.json || exit 5
$N reference.py $R/v2 $R/cfg/label_ref.json $S $S > $S/reference.log 2>&1; echo "reference rc=$?"; tail -8 $S/reference.log
$N $R/v2/make_config.py label $R/cfg/label_standin.json standin $R/prelabel/__RUN__ $M $S/registered_standin.json $S/extra.json || exit 5
$N make_reh.py $R/cfg/label_standin.json $S/registered_altered.json $R/cfg $S/standin.h5 || exit 5
$N $R/v2/make_config.py label $R/cfg/label_real.json real $R/prelabel/__RUN__ $M $R/reh_code/registered_real.json || exit 5
nice -n 19 python -B preflight_real.py $R/v2 $R/cfg/label_real.json $(sha256sum $R/cfg/label_real.json | cut -c1-64); echo "preflight rc=$?"
sha256sum $S/standin.h5 $S/ruling.md $S/approval.md $R/cfg/*.json; date -Iseconds
