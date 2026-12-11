set -u
# Case driver of the NDPNet 08 waiter rehearsal: local WSL as root, stand-in tree at the real 118 paths.
# Usage: bash run_cases.sh <new output dir> [case ...]   (default: every case)
# Each case rebuilds the tree, deploys with the same generator and the same waiter and runner bytes as the release
# (config: stand-in digests, poll 1 s), plays the stand-in DenseTNT supervisor / worker / nvidia-smi, and keeps what
# check_cases.py reads. The deploy runs like the 118 transport: env ... bash --noprofile --norc -s < deploy script,
# here with CUDA_VISIBLE_DEVICES set to the GPU0 UUID so that an inherited binding would show.
HERE=$(cd "$(dirname "$0")" && pwd)
PREP=$(dirname "$HERE")
FX=$HERE/fixture_r2
SD=$HERE/standin
OUTD=$1
shift
mkdir "$OUTD" || exit 1
CASES=${*:-c01 c02 c03 c04 c05 c06 c07 c08 c09 c10 c10b c11 c12 c13 c14 c15 c16 c17 c18}
R=/home/thsxw/ndpnet_womd_prep_20261202
C=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final
S=/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007
L=$R/seed08_launcher
G0=GPU-24d17003-cd42-7adc-fa80-2da689e6f151
WAITER=$PREP/launcher/ndp08_waiter.py
RUNNER=$PREP/launcher/run_seed08.sh
CFG=$HERE/rehearsal_config.json
MKDEP=$PREP/tools/make_deploy_ndp08.py
export PATH=/opt/standin/bin:$PATH
EXTRA_ENV=

act() { echo "$(date +%Y-%m-%dT%H:%M:%S.%N%:z) $*" >> "$CD/driver.log"; }
has_event() { grep -q "\"event\": \"$1\"" "$L/state/waiter.log" 2>/dev/null; }
wait_event() {
    local i=0
    while ! has_event "$1"; do
        i=$((i + 1))
        if test $i -gt $(($2 * 5)); then act "TIMEOUT waiting for event $1"; return 1; fi
        sleep 0.2
    done
    act "SAW event $1"
}
wait_train() {
    local i=0
    while ! grep -qE '^(SEED_COMPLETE|FAILED_SEED)' "$R/formal_08/supervisor.log" 2>/dev/null; do
        i=$((i + 1))
        if test $i -gt $(($1 * 5)); then act "TIMEOUT waiting for the runner"; return 1; fi
        sleep 0.2
    done
    act "runner ended"
}
protect() { find "$R/formal_06_07" "$D" -type f -printf '%p %s %T@\n' | sort > "$1"; find "$R/formal_06_07" "$D" -type f -print0 | sort -z | xargs -0 sha256sum >> "$1"; }
setup() {
    SP=$(bash "$HERE/setup_tree.sh" "$FX" "$SD" | awk '/^SETUP_DONE/{print $3}')
    act "setup done, stand-in DenseTNT supervisor pid $SP"
    FAKES=
}
start_fakes() {
    python3 /opt/standin/train_seed.py "$S" "$C" 20261007 "$R/formal_06_07/20261007" --batch-size 8 --accumulate 4 --workers 2 --accelerator gpu >/dev/null 2>&1 &
    FAKES="$FAKES $!"
    bash /opt/standin/run_serial.sh "$R/formal_06_07" "$C" 20261006 20261007 >/dev/null 2>&1 &
    FAKES="$FAKES $!"
    act "fake NDPNet 07 trainer and runner started:$FAKES"
}
gen_deploy() { python3 -B "$MKDEP" "$WAITER" "$RUNNER" "$1" "$2" >> "$CD/make_deploy.out" 2>&1; act "deploy script $2 from config $1"; }
deploy() {
    act "deploy start $1"
    env CUDA_VISIBLE_DEVICES=$G0 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 $EXTRA_ENV \
        bash --noprofile --norc -s < "$1" > "$CD/deploy.out" 2>&1
    echo "DEPLOY_EXIT $?" >> "$CD/deploy.out"
    act "deploy end"
}
receipt() { python3 -B "$SD/write_receipt.py" "$1" "$D/formal_20261007/last.pt" "$D/formal_20261007.complete.json"; act "receipt $1 written"; }
supervisor_ends() { kill "$SP"; act "stand-in DenseTNT supervisor $SP ended"; }
gpu1_busy() { touch /opt/standin/gpu1_busy; act "GPU1 shows the DenseTNT worker"; }
gpu1_free() { rm -f /opt/standin/gpu1_busy; act "GPU1 free (worker ended)"; }
waiter_pid() { grep -o '"pid": [0-9]*' "$L/state/waiter.json" 2>/dev/null | grep -o '[0-9]*$'; }
collect() {
    cp "$L/state/waiter.log" "$L/state/waiter.out" "$L/state/waiter.json" "$L/state/started.json" "$CD/" 2>/dev/null
    if test -d "$L"; then echo present > "$CD/launcher_dir.txt"; (cd "$L" && sha256sum ndp08_waiter.py run_seed08.sh ndp08_config.json) >> "$CD/launcher_dir.txt"; else echo absent > "$CD/launcher_dir.txt"; fi
    if test -d "$R/formal_08"; then
        (cd "$R/formal_08" && find . -printf '%p %s\n' | sort) > "$CD/formal_08_listing.txt"
        for f in supervisor.log 20261008.log identity.log supervisor.pid; do cp "$R/formal_08/$f" "$CD/formal_08_$f" 2>/dev/null; done
    else
        echo ABSENT > "$CD/formal_08_listing.txt"
    fi
    protect "$CD/protected_after.txt"
    for p in $FAKES; do if kill -0 "$p" 2>/dev/null; then echo "$p alive"; else echo "$p gone"; fi; done > "$CD/fakes_after.txt"
    act "collected"
}
normal_wait_then_receipt() { gpu1_busy; deploy "$CD/deploy.sh"; wait_event WAITING_RECEIPT 30; sleep 3; gpu1_free; receipt good; supervisor_ends; }
begin() { CD=$OUTD/$1; mkdir "$CD"; act "case $1: $2"; setup; }

for case in $CASES; do
    EXTRA_ENV=
    case $case in
    c01) begin c01 "success in the real order (worker ends, receipt, supervisor exits) with NDPNet 07 stand-ins running"
         start_fakes; gen_deploy "$CFG" "$CD/deploy.sh"; protect "$CD/protected_before.txt"
         normal_wait_then_receipt; wait_event EXIT 60; wait_train 60; collect;;
    c02) begin c02 "order_20261008.jsonl differs from the bound digest"
         echo '{"row": 1000}' >> "$C/order_20261008.jsonl"; act "order file changed"
         gen_deploy "$CFG" "$CD/deploy.sh"; protect "$CD/protected_before.txt"; deploy "$CD/deploy.sh"; wait_event EXIT 30; collect;;
    c03) begin c03 "one store touched while the waiter waits (ctime after the 06/07 hashing)"
         gen_deploy "$CFG" "$CD/deploy.sh"; protect "$CD/protected_before.txt"; gpu1_busy; deploy "$CD/deploy.sh"; wait_event WAITING_RECEIPT 30
         touch "$S/$(ls "$S" | head -1)"; act "store $(ls "$S" | head -1) touched"
         gpu1_free; receipt good; supervisor_ends; wait_event EXIT 60; collect;;
    c04) begin c04 "train_womd.py differs from the bound digest"
         echo '# changed' >> "$R/ndpnet/formal/train_womd.py"; act "entry changed"
         gen_deploy "$CFG" "$CD/deploy.sh"; protect "$CD/protected_before.txt"; deploy "$CD/deploy.sh"; wait_event EXIT 30; collect;;
    c05) begin c05 "config names the GPU0 UUID"
         python3 -B "$HERE/mutate_config.py" "$CFG" "$CD/config.json" "{\"gpu\": \"$G0\"}"
         gen_deploy "$CD/config.json" "$CD/deploy.sh"; protect "$CD/protected_before.txt"; deploy "$CD/deploy.sh"; wait_event EXIT 30; collect;;
    c06) begin c06 "DenseTNT supervisor ends without a receipt"
         gen_deploy "$CFG" "$CD/deploy.sh"; protect "$CD/protected_before.txt"; gpu1_busy; deploy "$CD/deploy.sh"; wait_event WAITING_RECEIPT 30
         sleep 2; gpu1_free; supervisor_ends; wait_event EXIT 30; collect;;
    c07) begin c07 "receipt with adam_max_step 727319"
         gen_deploy "$CFG" "$CD/deploy.sh"; protect "$CD/protected_before.txt"; gpu1_busy; deploy "$CD/deploy.sh"; wait_event WAITING_RECEIPT 30
         sleep 2; gpu1_free; receipt bad_adam; supervisor_ends; wait_event EXIT 30; collect;;
    c08) begin c08 "output root formal_08 already exists"
         mkdir "$R/formal_08"; act "formal_08 created"
         gen_deploy "$CFG" "$CD/deploy.sh"; protect "$CD/protected_before.txt"; deploy "$CD/deploy.sh"; sleep 2; collect;;
    c09) begin c09 "a train_seed.py process with seed 20261008 is running"
         start_fakes
         python3 /opt/standin/train_seed.py "$S" "$C" 20261008 "$R/formal_08/20261008" --batch-size 8 >/dev/null 2>&1 &
         FAKES="$FAKES $!"; act "fake 08 trainer $!"
         gen_deploy "$CFG" "$CD/deploy.sh"; protect "$CD/protected_before.txt"; deploy "$CD/deploy.sh"; wait_event EXIT 30; collect;;
    c10|c10b)
         if test "$case" = c10; then begin c10 "SSH loss: the deploying session is killed (HUP then KILL to its process group) while the waiter waits"
         else begin c10b "must-fail of c10: deploy without setsid, same loss"; fi
         gen_deploy "$CFG" "$CD/deploy.sh"
         if test "$case" = c10b; then sed 's/^setsid nohup /nohup /' "$CD/deploy.sh" > "$CD/deploy_nosetsid.sh"; DS=$CD/deploy_nosetsid.sh; else DS=$CD/deploy.sh; fi
         protect "$CD/protected_before.txt"; gpu1_busy
         setsid bash -c 'echo $$ > "$1/deploy_pgid"; exec env CUDA_VISIBLE_DEVICES='"$G0"' OMP_NUM_THREADS=1 bash --noprofile --norc -s < "$2" > "$1/deploy.out" 2>&1' _ "$CD" "$DS" &
         i=0; while ! grep -q WAITER_LAUNCHED "$CD/deploy.out" 2>/dev/null && test $i -lt 100; do i=$((i + 1)); sleep 0.1; done
         sleep 0.5; PG=$(cat "$CD/deploy_pgid")
         kill -HUP -- "-$PG" 2>/dev/null; sleep 0.3; kill -KILL -- "-$PG" 2>/dev/null; act "DEPLOY_KILLED process group $PG"
         sleep 2; WP=$(waiter_pid)
         if test -n "$WP" && kill -0 "$WP" 2>/dev/null; then act "WAITER_ALIVE_AFTER_KILL yes $WP"; else act "WAITER_ALIVE_AFTER_KILL no $WP"; fi
         gpu1_free; receipt good; supervisor_ends
         if test "$case" = c10; then wait_event EXIT 60; wait_train 60; else sleep 5; fi
         collect;;
    c11) begin c11 "receipt appears while GPU1 still shows a compute process"
         gen_deploy "$CFG" "$CD/deploy.sh"; protect "$CD/protected_before.txt"; gpu1_busy; deploy "$CD/deploy.sh"; wait_event WAITING_RECEIPT 30
         receipt good; supervisor_ends; wait_event GPU1_BUSY 30; sleep 5
         if has_event STARTED; then act "NOT_STARTED_WHILE_BUSY no"; else act "NOT_STARTED_WHILE_BUSY yes"; fi
         gpu1_free; wait_event EXIT 60; wait_train 60; collect;;
    c12) begin c12 "receipt already written and supervisor already ended before the deploy (the likely real order)"
         receipt good; supervisor_ends
         gen_deploy "$CFG" "$CD/deploy.sh"; protect "$CD/protected_before.txt"; deploy "$CD/deploy.sh"; wait_event EXIT 60; wait_train 60; collect;;
    c13) begin c13 "receipt file exists empty for 7 s before its content (read caught mid-write)"
         gen_deploy "$CFG" "$CD/deploy.sh"; protect "$CD/protected_before.txt"; gpu1_busy; deploy "$CD/deploy.sh"; wait_event WAITING_RECEIPT 30
         gpu1_free; act "receipt write begins (empty for 7 s)"; receipt empty_then_good; supervisor_ends
         wait_event EXIT 90; wait_train 60; collect;;
    c14|c15|c16)
         if test "$case" = c14; then begin c14 "optional bounded pre-step runs before the start"; P=/opt/standin/pre_ok.sh; T=30
         elif test "$case" = c15; then begin c15 "pre-step digest differs from the config"; P=/opt/standin/pre_ok.sh; T=30
         else begin c16 "pre-step overruns its bound (3 s)"; P=/opt/standin/pre_slow.sh; T=3; fi
         H=$(sha256sum "$P" | cut -d' ' -f1)
         if test "$case" = c15; then H=0000000000000000000000000000000000000000000000000000000000000000; fi
         python3 -B "$HERE/mutate_config.py" "$CFG" "$CD/config.json" "{\"pre_step\": {\"path\": \"$P\", \"sha256\": \"$H\", \"timeout_seconds\": $T}}"
         gen_deploy "$CD/config.json" "$CD/deploy.sh"; protect "$CD/protected_before.txt"
         normal_wait_then_receipt; wait_event EXIT 60
         if test "$case" != c15; then wait_train 60; fi
         collect;;
    c17) begin c17 "training ends with a non-zero exit (completion rule not met)"
         EXTRA_ENV=STANDIN_TRAIN_EXIT=1
         gen_deploy "$CFG" "$CD/deploy.sh"; protect "$CD/protected_before.txt"; normal_wait_then_receipt; wait_event EXIT 60; wait_train 60; collect;;
    c18) begin c18 "deploy script whose digest line for the waiter differs from its payload"
         gen_deploy "$CFG" "$CD/deploy_good.sh"
         python3 -B "$HERE/alter_sums.py" "$CD/deploy_good.sh" "$CD/deploy.sh"
         protect "$CD/protected_before.txt"; deploy "$CD/deploy.sh"; sleep 2; collect;;
    *) echo "unknown case $case"; exit 1;;
    esac
    echo "CASE_DONE $case"
done
bash "$HERE/setup_tree.sh" "$FX" "$SD" > /dev/null
pkill -KILL -f /home/thsxw/ 2>/dev/null; pkill -KILL -f /opt/standin/ 2>/dev/null; pkill -KILL -f 'sleep 7777' 2>/dev/null
echo "ALL_DONE $OUTD"
