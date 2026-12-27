# read-only, one connection (owner 12-13 11:18): card use, free disk, is there a Wayformer environment, does 142 answer. Writes nothing, copies nothing, starts no program on a card.
nvidia-smi
date '+%F %T %z'; hostname; nproc; free -g | head -n 2
echo DISK; df -h -x tmpfs -x devtmpfs -x squashfs -x overlay 2>/dev/null
echo QUOTA; timeout 10 quota -s 2>&1 | head -n 5
echo CONDA; cat ~/.conda/environments.txt 2>/dev/null
L=$( { cat ~/.conda/environments.txt 2>/dev/null; ls -d ~/*/envs/* /data*/$USER/*/envs/* /mnt/*/$USER/*/envs/* 2>/dev/null; } | sort -u)
for e in $L; do
  s=$(ls -d $e/lib/python3*/site-packages 2>/dev/null | head -n 1); [ -n "$s" ] || continue
  echo "ENV $e | $(ls $s 2>/dev/null | grep -i -E '^(torch|numpy|h5py|unitraj|pytorch_lightning|lightning|hydra_core|omegaconf)-.*(dist-info|egg-info)$' | tr '\n' ' ')"
done
echo NAMES
for r in ~ /mnt/*/$USER /data*/$USER; do [ -d "$r" ] && timeout 40 find "$r" -maxdepth 4 \( -iname '*truth*' -o -iname '*sealed*' -o -iname '*confirmation*' -o -iname '*judgement*' -o -name '*_s' -o -name '*[0-9]s' -o -name '*真值*' -o -name '*封存*' -o -name '.git' -o -name 'site-packages' \) -prune -o \( -iname '*wayformer*' -o -iname '*unitraj*' \) -print 2>/dev/null; done | sort -u | head -n 60
echo NET
for h in 10.2.15.142 10.4.42.241; do timeout 8 bash -c "exec 3<>/dev/tcp/$h/22 && head -c 40 <&3" 2>&1 | tr -d '\r' | head -n 1; echo "$h:22 rc ${PIPESTATUS[0]}"; done
for h in 10.2.15.142 10.4.42.241; do ping -c 3 -W 2 $h 2>&1 | tail -n 2; done
date '+%F %T %z'
