date -Iseconds
st() { d="$1"; n=$(find "$d" -type f 2>/dev/null | wc -l); s=$(du -sxb "$d" 2>/dev/null | cut -f1); m=$(find "$d" -type f -printf '%T@\n' 2>/dev/null | sort -n | tail -1); a=$(find "$d" -type f -printf '%A@\n' 2>/dev/null | sort -n | tail -1); echo "$d|$s|$n|$(date -d @${m%.*} '+%F %T' 2>/dev/null)|$(date -d @${a%.*} '+%F %T' 2>/dev/null)|$(stat -c %U "$d")"; }
for d in /mnt/evo/thsxw/cl116_transfer /mnt/evo/thsxw/cl117_dev /mnt/evo/thsxw/cl119_readbench /mnt/evo/thsxw/cl121_trainspeed /mnt/evo/thsxw/cl125_transfer /mnt/evo/thsxw/skillformer_obs_boundary_v1_data /mnt/evo/thsxw/skillformer_obs_boundary_v1_data/a4_roles_d0_20261106_v1 /mnt/evo/thsxw/skillformer_obs_boundary_v1_data/a4_roles_v0_20261106_v1 /mnt/evo/thsxw/tools /mnt/evo/thsxw/unitraj_av2_v1 /mnt/evo/thsxw/unitraj_av2_v1/code /mnt/evo/thsxw/unitraj_av2_v1/data /mnt/evo/thsxw/unitraj_av2_v1/env /mnt/evo/thsxw/unitraj_av2_v1/isolation /mnt/evo/thsxw/unitraj_av2_v1/repos /mnt/evo/thsxw/womd_eval /mnt/evo/thsxw/womd_probe /mnt/evo/thsxw/womd_train; do st "$d"; done
echo "=== entry names only for small non-WOMD, non-dev dirs"
for d in cl116_transfer cl119_readbench cl121_trainspeed cl125_transfer tools; do echo "-- $d: $(ls /mnt/evo/thsxw/$d | head -12 | tr '\n' ' ')"; done
echo "-- unitraj_av2_v1/data: $(ls /mnt/evo/thsxw/unitraj_av2_v1/data | tr '\n' ' ')"
echo "=== open by thsxw processes now (prefix, count)"
for p in $(pgrep -u thsxw); do for f in /proc/$p/cwd /proc/$p/exe /proc/$p/fd/*; do t=$(readlink "$f" 2>/dev/null); case "$t" in /mnt/evo/thsxw/*) echo "$t";; esac; done; done | awk -F/ '{print "/"$2"/"$3"/"$4"/"$5"/"$6}' | sort | uniq -c
echo "=== bwrap bind sources under /mnt/evo (CL308)"
for p in $(pgrep -u thsxw bwrap); do tr '\0' '\n' < /proc/$p/cmdline | grep '^/mnt/evo' ; done | sort -u
df -B1 /mnt/evo | tail -1; tail -3 /home/thsxw/cl417_exposure/ctl/pull.log
