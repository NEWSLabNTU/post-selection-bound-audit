set -eu
# 241, CL1191 section 3: starts the real share_241.py in tmux. No card, no labels, deletes nothing
umask 077; cd /home/thsxw/mtr_formal_241/cl1138_gpu1/s08_share; echo "ARM $(date -Iseconds)"; [ ! -e share.log ]; [ ! -e ../s08/ROWS_S08.json ]; [ "$(sha256sum < share_241.py | cut -d' ' -f1)" = e3fecadc2a37a5981bb012b1b5ab7adaee664652aea594726609cea425d2e4d1 ]; [ "$(sha256sum < CONF_241.json | cut -d' ' -f1)" = 44e51e10e366ec981d449a3ca4365ae87ad23ee8e365d5568d066c05ce655d81 ]
tail -n 3 dry.log; ls -l dry
tmux new-session -d -s mtr08_share -c "$PWD" '/usr/bin/python3 -I -B share_241.py CONF_241.json 2>&1 | tee share.log'
sleep 12; cat share.log; tail -n 1 ../s08/wait.log | cut -c1-200; tail -n 2 ../run_s06_gpu1b/queue.log | cut -c1-600; tmux ls | grep mtr; echo "ARM_END $(date -Iseconds)"
