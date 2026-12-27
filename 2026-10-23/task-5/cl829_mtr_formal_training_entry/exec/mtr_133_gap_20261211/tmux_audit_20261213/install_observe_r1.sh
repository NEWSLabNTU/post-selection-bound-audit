set -eu
# Argument: 139 or 133. Expects the two files in a new folder, checks their digests, starts the window "obs" in the existing tmux session.
umask 077; HOST=$1; case "$HOST" in 139) B=/mnt/wd/thsxw; S=cl1017_t139;; 133) B=/var/tmp; S=cl1017_t133;; *) exit 3;; esac
P=$B/thsxw_mtr_womd_observe_20261213; [ ! -e "$P" ]; tmux has-session -t "$S"
mkdir "$P"; cd "$P"; echo "$OBS_B64" | base64 -d > observe_r1.sh; echo "$READ_B64" | base64 -d > reader_r1.sh
echo "$OBS_SHA  observe_r1.sh
$READ_SHA  reader_r1.sh" | sha256sum -c --strict; bash -n observe_r1.sh; bash -n reader_r1.sh
echo "BEFORE $(tmux list-windows -t "$S" -F '#W:#{pane_pid}' | tr '\n' ' ')"
tmux new-window -d -t "$S" -n obs "umask 077; cd $P && bash observe_r1.sh >> observe.log 2>&1"
sleep 75; cat observe.log; echo "AFTER $(tmux list-windows -t "$S" -F '#W:#{pane_pid}' | tr '\n' ' ')"; wc -c LATEST.txt; grep -cE 'READ_SHAREQ_END|READ_CERT_END|RUN_READ_END' LATEST.txt; echo INSTALL_END
