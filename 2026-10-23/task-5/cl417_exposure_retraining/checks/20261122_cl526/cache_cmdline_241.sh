# Follow-up to cache_readers_241.sh, a new file; that file and its output stay.  Why: its one CMDLINE hit could be its own grep.
# Change: the pattern cannot match itself, and a hit prints its PID and program name.  Nothing else is compared.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader || { echo "QUERY_ERROR nvidia-smi"; exit 20; }
export LC_ALL=C
echo "QUERY_START|$(date -Iseconds)"
list=$(ps -u thsxw -ww -o pid=,comm=,cmd=)
echo "PROCESSES|$(printf '%s\n' "$list" | grep -c .)"
echo "CMDLINE_HITS|$(printf '%s\n' "$list" | grep -c '[w]omd_train/cache_v2')"
printf '%s\n' "$list" | grep '[w]omd_train/cache_v2' | while read -r p c rest; do echo "HIT|$p|$c"; done
echo "QUERY_END|$(date -Iseconds)"
