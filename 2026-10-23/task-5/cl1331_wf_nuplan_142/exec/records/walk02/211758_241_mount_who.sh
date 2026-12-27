nvidia-smi -L >/dev/null
ps -u thsxw -o pid,ppid,etimes,args | grep -i sshfs | grep -v grep | cut -c1-260; crontab -l 2>/dev/null | grep -i -E 'sshfs|labdrive'; systemctl --user list-units --all 2>/dev/null | grep -i -E 'sshfs|labdrive'; systemctl --user list-timers 2>/dev/null | head -5; true
