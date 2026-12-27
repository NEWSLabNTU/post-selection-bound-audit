#!/bin/bash
date -Is
tmux ls | grep -F 'mtr08_move133'
cd /var/tmp/thsxw_mtr08_move_133_20261214 || exit 3
tail -n 23 move.log |cut -c1-255
cd /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_move_20261214 || exit 4
stat -c '%n %s %y' READ_241.txt ROWS_S08.json
grep -E '^(DONE06|RUN08|NOW08|READ_END)' READ_241.txt |tail -n 15 |cut -c1-153
