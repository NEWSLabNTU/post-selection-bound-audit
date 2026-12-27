nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148, read-only: the cython source lines that use do_eval (cython keeps the source as comments in the .c file). Writes nothing.
F=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03/utils_cython.c
grep -n "do_eval" "$F" | head -20
L=$(grep -n "args.do_eval\|\.do_eval" "$F" | head -1 | cut -d: -f1); sed -n "$((L-14)),$((L+10))p" "$F"
echo "== all source lines with the mark of cython, de-duplicated, of get_agents and get_roads"
grep -o '^ \* .*# <<<<<<<<<<<<<<.*$' "$F" | sed 's/# <<<.*//' | awk '!s[$0]++' | sed -n '1,400p'
lscpu | grep -i "^CPU(s)\|Model name"; taskset -cp $$
