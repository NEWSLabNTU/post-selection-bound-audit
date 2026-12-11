date -Iseconds
H=/home/thsxw/cl417_exposure; E=/mnt/evo/thsxw/cl417_exposure/h5_trainorder
for a in mx my; do
  N=$H/${a}_r2
  if [ -e "$N" ]; then echo "STOP: $N exists"; exit 3; fi
  mkdir -p "$N/inputs/data/h5_trainorder" "$N/inputs/frozen"
  cp -p "$H/$a/inputs/frozen/frozen_h_manifest.jsonl" "$N/inputs/frozen/"
  for d in "$H/$a/inputs/data/h5_trainorder"/*/; do r=$(basename "$d"); mkdir "$N/inputs/data/h5_trainorder/$r"; cp -p "$d/file_list.pkl" "$N/inputs/data/h5_trainorder/$r/"; ln -s "$E/$r/0.h5" "$N/inputs/data/h5_trainorder/$r/0.h5"; done
  echo "$a seal_ok=$(cd $N/inputs && sha256sum -c $H/ctl/SEAL_${a}_inputs.sha256 | grep -c ': OK$') links=$(find $N/inputs -type l | wc -l) to_evo=$(find $N/inputs -type l -lname "$E/*" | wc -l) dangling_now=$(find $N/inputs -xtype l | wc -l)"
  chmod -R a-w "$N/inputs"; echo "$a writable_left=$(find $N/inputs -perm /222 -not -type l | wc -l)"
done
echo "mx_r2 marker for the old roots: none written yet (the old run is still training)"
