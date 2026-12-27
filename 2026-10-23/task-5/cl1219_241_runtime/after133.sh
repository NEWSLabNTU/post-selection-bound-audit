#!/bin/bash
date -Is
cd /var/tmp/thsxw_mtr08_move_133_20261214 || exit 2
tail -n 16 move.log|cut -c1-212
tmux ls | grep -F 'mtr08_move133' || true
