set -eu
# 133, CL1191 section 3: the way of the reserving program once with a token it refuses before it writes (nothing is taken), then starts the real move_133.py in tmux. No card, no labels, deletes nothing
umask 077; cd /var/tmp/thsxw_mtr08_move_133_20261214; echo "ARM $(date -Iseconds)"; [ ! -e move.log ]; [ "$(sha256sum < move_133.py | cut -d' ' -f1)" = 4a524a88263795c92aa7d7dcedac5c6abdb872a6f0420f0b5fc05dc0244e40bb ]; [ "$(sha256sum < CONF_133.json | cut -d' ' -f1)" = 87febf4fc7af0dff00b89da2c2ef4992c24eaa324b59c8c535873dbfddbb999d ]
Z=/mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg
ssh -i /home/thsxw/.ssh/id_pull139 -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -o StrictHostKeyChecking=yes -o UserKnownHostsFile=/var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/known_hosts_139 thsxw@10.4.42.139 "/usr/bin/python3 -I -B - $Z 5f19ae063fa04c5ad8fbd72425ace316926a8bf1cdfae47032f75b3bc544f633 take dry-run 0" < reserve_rows.py || true
tmux new-session -d -s mtr08_move133 -c "$PWD" '/usr/bin/python3 -I -B move_133.py CONF_133.json 2>&1 | tee move.log'
sleep 100; cat move.log; tmux ls; echo "ARM_END $(date -Iseconds)"
