# step B2: launcher files, unit cases of gate and report, release sheets of the rehearsal cases.  No start.
R=/home/thsxw/cl131/cl1005_multiobj/heldout; S=$R/standin; umask 077
df -B1 --output=target,avail /home /mnt/evo
[ -e $R/launch/ho_start_common.sh ] && { echo "STOP: launcher files are there"; exit 3; }
mkdir $R/pkg___VER__ && cd $R/pkg___VER__ && echo '__B64__' | base64 -d > deploy.tar
[ "$(sha256sum deploy.tar | cut -c1-64)" = __TARSHA__ ] || { echo "STOP: tar digest"; exit 4; }
tar -xf deploy.tar && cp ho_*.sh ho_*.py call_*.sh make_release.py $R/launch/ && cd $R/launch && sha256sum *
bash $R/pkg___VER__/t_gate.sh $R/reh/t_gate; bash $R/pkg___VER__/t_notstarted.sh x 2>&1
M=$(sha256sum $R/prelabel/__RUN__/MANIFEST.json | cut -c1-64); H5=$(sha256sum $S/standin.h5 | cut -c1-64); RU=$(sha256sum $S/ruling.md | cut -c1-64)
for k in a b c d e; do
  C=$R/cfg/reh_$k.json
  echo "RELEASE $k $(/usr/bin/python3 -I -S -B make_release.py $S/ruling.md $RU standin $C $(sha256sum $C | cut -c1-64) $R/reh/$k/root $M $H5 $R/reh/rel/$k.md | tail -1) $(date '+%Y-%m-%d_%H:%M:%S_%z')"
done
