set -u
umask 077
# CL999A P3 supplement: the plan's P3 pass case says the driver refuses to run when its standard streams are not
# /dev/null; acceptance_checks.py p3 did not exercise that. Violation run: stdout to a file, fresh private dir under
# checks/. Expected: exit 3, apply_error.txt names the stream refusal, private dir holds only apply_error.txt and
# PUBLIC.json (exit 3, merged 0, no counts), stdout file empty, no open of the config, inputs or read roots.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
avail=$(df -Pk /home | tail -1 | awk '{print $4}'); test "$avail" -gt 10485760 || exit 1
cd /home/thsxw/cl999_glue_rehearsal/r1 || exit 1
test -f RC || exit 1
test ! -e checks/p3_stream || exit 1
mkdir checks/p3_stream checks/p3_stream/private
export OMP_NUM_THREADS=4 CUDA_VISIBLE_DEVICES=""
sha=$(cat input/config.sha256)
strace -f -qq -yy -e trace=open,openat,openat2 -o checks/p3_stream/trace   nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/cl999_glue_rehearsal/r1/code/apply_heldout.py /home/thsxw/cl999_glue_rehearsal/r1/input/config.json "$sha" /home/thsxw/cl999_glue_rehearsal/r1/checks/p3_stream/private   </dev/null >checks/p3_stream/stdout.txt 2>/dev/null
rc=$?
echo "rc: $rc"
echo "private: $(LC_ALL=C ls checks/p3_stream/private | tr '\n' ' ')"
echo "PUBLIC: $(cat checks/p3_stream/private/PUBLIC.json)"
echo "error last line: $(tail -1 checks/p3_stream/private/apply_error.txt)"
echo "stdout bytes: $(wc -c < checks/p3_stream/stdout.txt)"
n_inputs=$(grep -c -E '"(/home/thsxw/cl999_glue_rehearsal/r1/input/|/home/thsxw/cl131/)' checks/p3_stream/trace || true)
echo "opens of config, inputs or cl131 read roots: $n_inputs"
ok=1
test "$rc" -eq 3 || ok=0
test "$(LC_ALL=C ls checks/p3_stream/private | tr '\n' ' ')" = "PUBLIC.json apply_error.txt " || ok=0
test "$(cat checks/p3_stream/private/PUBLIC.json)" = '{"decision_coverage":null,"exit_status":3,"merged_bit":0}' || ok=0
grep -q 'the driver requires private standard streams' checks/p3_stream/private/apply_error.txt || ok=0
test "$(wc -c < checks/p3_stream/stdout.txt)" -eq 0 || ok=0
test "$n_inputs" -eq 0 || ok=0
if test $ok -eq 1; then echo "CHECK p3_stream PASS"; else echo "CHECK p3_stream FAIL"; fi
