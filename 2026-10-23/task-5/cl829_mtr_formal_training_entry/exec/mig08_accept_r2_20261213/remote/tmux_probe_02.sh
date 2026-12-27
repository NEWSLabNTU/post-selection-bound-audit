nvidia-smi -L
# same harmless sleep twice: (a) all three streams redirected, as in my failed start; (b) input left on the tmux terminal
D=/tmp3/thsxw_mtr_formal/mtr08_chain_r2/tmux_probe
cd $D
echo "first probe finished after SSH had closed:"; cat end
tmux -L probe142a new-session -d -s a "exec /usr/bin/python3 -I -S -c 'import time; time.sleep(1); open(\"a_alive\",\"w\").write(\"x\"); time.sleep(30)' > a.out 2> a.err < /dev/null"
tmux -L probe142b new-session -d -s b "exec /usr/bin/python3 -I -S -c 'import time; time.sleep(1); open(\"b_alive\",\"w\").write(\"x\"); time.sleep(30)' > b.out 2> b.err"
sleep 4
for k in a b; do echo "$k: $(tmux -L probe142$k ls 2>&1)"; ls ${k}_alive 2>&1; done
date -Is
