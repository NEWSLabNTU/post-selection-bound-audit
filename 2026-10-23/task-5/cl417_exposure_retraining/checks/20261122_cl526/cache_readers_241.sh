# Supplement 09 section 3.3: what reads cache_v2 through the link today.
# Scope: the named link and its target directory (stat and access times only), and this account's process table
# (cwd, exe, open descriptors, mapped files, command lines).  No file content is read, nothing else is walked, nothing is written.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader || { echo "QUERY_ERROR nvidia-smi"; exit 20; }
export LC_ALL=C
L=/mnt/evo/thsxw/womd_train/cache_v2
T=/home/thsxw/cl417_evo_relocated/womd_train/cache_v2
echo "QUERY_START|$(date -Iseconds)"
echo "LINK|$(stat -c '%F|%y|%x' "$L")|$(readlink "$L")"
echo "TARGET|$(stat -c '%F|%y|%x|%a' "$T")"
for p in "$L" "$T"; do echo "MOUNT|$p|$(findmnt -n -o TARGET,OPTIONS --target "$p" | tr -s ' ')"; done
seen=0
unreadable=0
nfd=0
nmap=0
hits=0
for d in /proc/[0-9]*; do
  [ "$(stat -c %U "$d" 2>/dev/null)" = thsxw ] || continue
  seen=$((seen+1))
  p=${d#/proc/}
  if [ ! -r "$d/fd" ]; then unreadable=$((unreadable+1)); echo "UNREADABLE|$p|$(ps -o comm= -p "$p")"; continue; fi
  while IFS= read -r line; do
    [ -n "$line" ] || continue
    kind=${line%%|*}
    case $kind in fd) nfd=$((nfd+1));; map) nmap=$((nmap+1));; esac
    case $line in
      *"$L"*|*"$T"*) hits=$((hits+1)); echo "HIT|$p|$(ps -o comm= -p "$p")|$line";;
    esac
  done <<EOF_LIST
$(readlink "$d/cwd" 2>/dev/null | sed 's/^/cwd|/')
$(readlink "$d/exe" 2>/dev/null | sed 's/^/exe|/')
$(ls -l "$d/fd" 2>/dev/null | sed -n 's/^.* -> /fd|/p')
$(ls -l "$d/map_files" 2>/dev/null | sed -n 's/^.* -> /map|/p' | sort -u)
EOF_LIST
done
echo "PROCESSES|seen=$seen|unreadable=$unreadable|descriptors=$nfd|distinct_mapped=$nmap|hits=$hits"
echo "CMDLINE_HITS|$(ps -u thsxw -ww -o cmd= | grep -c 'womd_train/cache_v2')"
cut=$(date -d '2026-11-21T13:20:00+08:00' +%s)
echo "ATIME_SINCE|2026-11-21T13:20:00+08:00"
find "$T" -type f -printf '%A@\n' | nice -n 19 awk -v c="$cut" '{n++; if ($1>=c) m++; if ($1>max) max=$1} END {printf "ATIMES|files=%d|since=%d|newest=%d\n", n, m, max}'
find "$T" -type f -printf '%AY-%Am-%Ad %AH:00\n' | sort | uniq -c | sed 's/^ */ATIME_HOUR|/'
echo "GPU1_APP_OWNERS"
u=$(nvidia-smi --id=1 --query-gpu=uuid --format=csv,noheader)
nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader | grep -F "$u" | while IFS=, read -r g p; do p=$(echo $p); echo "GPU1_APP|$p|$(stat -c %U /proc/$p 2>/dev/null)"; done
echo "QUERY_END|$(date -Iseconds)"
