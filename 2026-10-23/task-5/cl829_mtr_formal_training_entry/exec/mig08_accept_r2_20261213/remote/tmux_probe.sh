nvidia-smi -L
# why does a tmux server on 142 vanish: start one harmless sleep in an own socket and look at it (CPU only)
D=/tmp3/thsxw_mtr_formal/mtr08_chain_r2/tmux_probe
mkdir $D; cd $D
date -Is
loginctl show-user $(id -un) -p Linger -p State 2>&1; grep -i "^KillUserProcesses" /etc/systemd/logind.conf; ulimit -a | head -20
tmux -vv -L probe142 new-session -d -s p "date -Is > $D/start; sleep 40; date -Is > $D/end"; echo "NEW_RC $?"
for k in 1 2 3; do sleep 1; tmux -L probe142 ls 2>&1; done
cat $D/start $D/end 2>&1
tail -n 8 tmux-server-*.log 2>/dev/null; ls tmux-*.log 2>/dev/null; pwd
date -Is
