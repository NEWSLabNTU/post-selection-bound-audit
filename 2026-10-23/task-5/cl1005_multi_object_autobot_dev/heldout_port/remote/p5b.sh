# release sheet of case e3 (the original config of case e: the counter counts requests, one per window)
R=/home/thsxw/cl131/cl1005_multiobj/heldout; S=$R/standin; umask 077; C=$R/cfg/reh_e.json; D=$(sha256sum $C | cut -c1-64); ls $R/tmp | head; echo "CONFIG e3 $D $C"
echo "RELEASE e3 $(/usr/bin/python3 -I -S -B $R/launch/make_release.py $S/ruling.md $(sha256sum $S/ruling.md | cut -c1-64) standin $C $D $R/reh/e3/root ee35dc8b9f447e756df1fc309418223a33f2ac15c722ce7d887c9f82ca31c2c5 $(sha256sum $S/standin.h5 | cut -c1-64) $S/rel/e3.md | tail -1) $(date '+%Y-%m-%d_%H:%M:%S_%z')"
