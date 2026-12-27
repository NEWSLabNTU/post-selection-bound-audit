nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1144, second read: inodes (the first read used a wrong df option), and names and sizes of my training packs on the second disk and on the NAS.
# Attributes only: no pack or store file is opened. Writes nothing.
set -u
D=/mnt/renegade; L=/home/thsxw/labdrive_home
echo "NOW $(date -Is)"
for p in / "$D" "$L"; do echo "INODES $p $(timeout 30 df --output=itotal,iused,iavail "$p" | tail -1)"; done
echo "FREE / $(df -B1 --output=avail / | tail -1) renegade $(df -B1 --output=avail "$D" | tail -1)"
lst() { timeout 120 find "$1" -type f -printf '%s %P\n' 2>/dev/null | sort -k2; }
for n in ndpnet_densetnt_dense_packs_20261202; do
  a=$(lst "$D/$n"); b=$(lst "$L/$n")
  echo "LIST renegade $n files $(echo "$a" | grep -c .) bytes $(echo "$a" | awk '{s+=$1} END {printf "%.0f", s}') namesize_sha $(echo "$a" | sha256sum | cut -c1-16)"
  echo "LIST nas $n files $(echo "$b" | grep -c .) bytes $(echo "$b" | awk '{s+=$1} END {printf "%.0f", s}') namesize_sha $(echo "$b" | sha256sum | cut -c1-16)"
  echo "$a" | head -4 | sed 's/^/A /'; echo "$b" | head -4 | sed 's/^/B /'
done
a=$(lst "$D/thsxw/ndpnet_womd_prep_20261202/store"); echo "LIST renegade store files $(echo "$a" | grep -c .) bytes $(echo "$a" | awk '{s+=$1} END {printf "%.0f", s}')"; echo "$a" | head -3 | sed 's/^/A /'
b=$(lst "$L/ndpnet_womd_prep_20261202"); echo "LIST nas ndpnet_womd_prep files $(echo "$b" | grep -c .) bytes $(echo "$b" | awk '{s+=$1} END {printf "%.0f", s}')"; echo "$b" | head -3 | sed 's/^/B /'
for s in s06_20261209 s07_20261210 s08_20261211; do timeout 30 ls -l --time-style=long-iso "$L/ndpnet_densetnt_evalprep_20261203/private_ndpnet_$s" | tail -n +2 | sed "s/^/NASW $s /"; done
for p in buffered_v1 native_v1 recovery_v1; do echo "EVAL $p files $(find "$D/thsxw/ndpnet_densetnt_evalprep_20261203/$p" -type f | wc -l)"; done
ls -la --time-style=long-iso "$D"/thsxw/ndpnet_densetnt_evalprep_20261203/*/ | cut -c1-140 | head -40
echo "END $(date -Is)"
