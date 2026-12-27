set -eu
umask 077
slot=/home/thsxw/cl1203_wf_gpu1
session=cl1203_wf_gpu1
[[ "$(hostname)" == arm-a100 && "$(id -un)" == thsxw ]]
[[ ! -e "$slot" && ! -L "$slot" ]]
if tmux has-session -t "=$session" 2>/dev/null; then exit 2; fi
mkdir "$slot"
cd "$slot"
cat > gpu1_wait.sh <<'SCRIPT'
#!/bin/bash
# 142 only. This is the resource side of the hand-off. No data paths, payload or job loader.
set -eu
export LC_ALL=C
umask 077
slot=/home/thsxw/cl1203_wf_gpu1
session=cl1203_wf_gpu1
gpu=GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe
old=778564
log() { printf '%s %s\n' "$(date -Is)" "$*"; }
state() {
    local info usage
    info=$(nvidia-smi -i 1 --query-gpu=index,uuid,memory.free --format=csv,noheader,nounits) || { echo QUERY_ERROR; return; }
    [[ "$info" == "1, $gpu, "* ]] || { echo GPU_ID_ERROR; return; }
    usage=$(nvidia-smi -i 1 --query-compute-apps=gpu_uuid,pid --format=csv,noheader,nounits) || { echo QUERY_ERROR; return; }
    if [[ -d /proc/$old ]]; then echo WAIT_TRAIN
    elif [[ -n "$usage" ]]; then echo WAIT_OCCUPIED
    else echo FREE; fi
}
[[ "$(hostname)" == arm-a100 && "$(id -un)" == thsxw ]]
case "${1:-}" in
  probe)
    [[ ! -e "$slot" && ! -L "$slot" ]]
    command -v tmux
    log "PROBE $(state)"
    ;;
  watch)
    cd "$slot"
    log "START pid=$$ gpu=$gpu prior=$old sha=$(sha256sum gpu1_wait.sh | cut -d' ' -f1)"
    previous= count=0
    while :; do
        s=$(state)
        if [[ "$s" != "$previous" ]] || (( count % 60 == 0 )); then log "$s"; fi
        if [[ "$s" == GPU_ID_ERROR ]]; then exit 2; fi
        if [[ "$s" == FREE ]]; then
            log "GPU1_FREE observation_only" > GPU1_FREE
            tmux wait-for -S cl1203_gpu1_free
            log "END resource signal only"
            exit 0
        fi
        previous=$s
        count=$((count+1))
        sleep 30
    done
    ;;
  *) exit 64 ;;
esac
SCRIPT
echo 'c5e8de0a7eadb3658728bcc506af3ada81770f7bbb1dbb82f26e321486c6f3e4  gpu1_wait.sh' | sha256sum -c -
tmux new-session -d -s "$session" -c "$slot" "exec /bin/bash ./gpu1_wait.sh watch > watch.log 2>&1"
sleep 3
tmux list-panes -t "=$session" -F '#S #{pane_pid} #{pane_dead} #{pane_current_command}'
head -n 3 watch.log
