# step B3 repaired: release sheets inside the stand-in root; a new crash marker for case e.  No start.
R=/home/thsxw/cl131/cl1005_multiobj/heldout; S=$R/standin; umask 077; date -Iseconds
[ -e $R/cfg/reh_e2.json ] && { echo STOP; exit 3; }
sed 's#tmp/crash_once_e"#tmp/crash_once_e2"#; s#"crash_after": 2000#"crash_after": 400000#' $R/cfg/reh_e.json > $R/cfg/reh_e2.json; diff $R/cfg/reh_e.json $R/cfg/reh_e2.json
M=ee35dc8b9f447e756df1fc309418223a33f2ac15c722ce7d887c9f82ca31c2c5; H5=$(sha256sum $S/standin.h5 | cut -c1-64); RU=$(sha256sum $S/ruling.md | cut -c1-64)
for k in a b c d e; do
  C=$R/cfg/reh_$k.json; [ $k = e ] && C=$R/cfg/reh_e2.json; D=$(sha256sum $C | cut -c1-64); echo "CONFIG ${k}2 $D $C"
  echo "RELEASE ${k}2 $(/usr/bin/python3 -I -S -B $R/launch/make_release.py $S/ruling.md $RU standin $C $D $R/reh/${k}2/root $M $H5 $S/rel/${k}2.md | tail -1) $(date '+%Y-%m-%d_%H:%M:%S_%z')"
done
cut -c1-300 $R/a_launch/x 2>/dev/null; for k in a b c; do tail -1 $R/reh/${k}_launch/2*/EVIDENCE_CHECK.txt; done; tail -1 $R/reh/run_all_2.log
