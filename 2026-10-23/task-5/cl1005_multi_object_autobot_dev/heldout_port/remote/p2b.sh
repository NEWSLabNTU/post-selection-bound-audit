# step B1, the part after the reference program (the channel had closed after 60 minutes and the rest did not run)
R=/home/thsxw/cl131/cl1005_multiobj/heldout; M=ee35dc8b9f447e756df1fc309418223a33f2ac15c722ce7d887c9f82ca31c2c5; umask 077
df -B1 --output=target,avail /home /mnt/evo
cd $R/v2 && . ./env.sh && cd $R/reh_code; N="nice -n 19 python -I -B"; S=$R/standin
$N $R/v2/make_config.py label $R/cfg/label_standin.json standin $R/prelabel/a1 $M $S/registered_standin.json $S/extra.json || exit 5
$N make_reh.py $R/cfg/label_standin.json $S/registered_altered.json $R/cfg $S/standin.h5 || exit 5
$N $R/v2/make_config.py label $R/cfg/label_real.json real $R/prelabel/a1 $M $R/reh_code/registered_real.json || exit 5
nice -n 19 python -B preflight_real.py $R/v2 $R/cfg/label_real.json $(sha256sum $R/cfg/label_real.json | cut -c1-64); echo "preflight rc=$?"
sha256sum $S/standin.h5 $S/ruling.md $S/approval.md $S/Q4.json $S/registered_*.json $S/reference.log $R/cfg/*.json; date -Iseconds
