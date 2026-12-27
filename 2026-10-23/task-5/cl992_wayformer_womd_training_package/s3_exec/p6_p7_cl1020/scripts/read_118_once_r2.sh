# read-only, one connection (owner 12-13 11:18 and 11:20): card use, free disk, is there a Wayformer environment, does 142 answer. Writes nothing, copies nothing, starts no program on a card.
nvidia-smi
date '+%F %T %z'; hostname
U=$(id -un); H=${TEST_HOME:-$(getent passwd "$U" | cut -d: -f6)}
echo DISK; timeout 20 df -h -x tmpfs -x devtmpfs -x squashfs -x overlay
ROOTS=$(ls -d "$H" /mnt/*/"$U" /data*/"$U" /tmp*/"$U" 2>/dev/null | sort -u); echo ROOTS $ROOTS
echo ENVS
L=$( { cat "$H/.conda/environments.txt" 2>/dev/null; for r in $ROOTS; do ls -d "$r"/*/envs/* "$r"/*/*/envs/* "$r"/*/pyvenv.cfg "$r"/*/*/pyvenv.cfg 2>/dev/null; done; } | sed 's#/pyvenv.cfg$##' | sort -u)
for e in $L; do
  s=$(ls -d "$e"/lib/python3*/site-packages 2>/dev/null | head -n 1); [ -n "$s" ] || continue
  echo "ENV $e | $(ls "$s" 2>/dev/null | grep -i -E '^(torch|numpy|h5py|unitraj|pytorch_lightning|lightning|hydra_core|omegaconf)-.*(dist-info|egg-info)$' | tr '\n' ' ')"
done
echo NAMES
for r in $ROOTS; do timeout 25 find "$r" -maxdepth 4 \( -iname '*truth*' -o -iname '*sealed*' -o -iname '*confirmation*' -o -iname '*judgement*' -o -name '*_s' -o -name '*[0-9]s' -o -name '*真值*' -o -name '*封存*' -o -name raw -o -name '.git' -o -name 'site-packages' \) -prune -o \( -iname '*wayformer*' -o -iname '*unitraj*' \) -print 2>/dev/null; echo "FIND $r rc $?"; done | head -n 70
echo NET142
timeout 8 bash -c 'exec 3<>/dev/tcp/10.2.15.142/22 && head -n 1 <&3'; echo "142:22 rc $?"
ping -c 3 -W 2 10.2.15.142 | tail -n 2
date '+%F %T %z'
echo READ_OK
exit 0
