ps -u thsxw -o pid,ppid,etimes,args | grep -i sshfs | grep -v grep | cut -c1-260; true
