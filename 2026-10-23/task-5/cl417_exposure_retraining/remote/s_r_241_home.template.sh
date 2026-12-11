date -Iseconds
H=/home/thsxw/cl417_exposure
@@FILE pull_home_241.py /home/thsxw/cl417_exposure/ctl/pull_home_241.py
cd "$H/ctl"
nohup setsid nice -n 19 ionice -c2 -n7 python3 -B -I "$H/ctl/pull_home_241.py" "$H/ctl" "$(cat $H/ctl/pull_roots_arg.json)" > "$H/ctl/pull_home.out" 2> "$H/ctl/pull_home.err" < /dev/null &
echo "pull_home_pid=$!"
SSH="ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30"
for a in mx my; do
  [ -e "$H/$a/inputs" ] && { echo "STOP: $H/$a/inputs exists"; exit 3; }
  rsync -a --no-links -e "$SSH" "thsxw@10.4.42.243:/mnt/disk1/thsxw/cl417_exposure/$a/inputs/" "$H/$a/inputs/" || { echo "STOP: rsync $a"; exit 3; }
  rsync -a -e "$SSH" "thsxw@10.4.42.243:/mnt/disk1/thsxw/cl417_exposure/p1/SEAL_${a}_inputs.sha256" "thsxw@10.4.42.243:/mnt/disk1/thsxw/cl417_exposure/p1/SEAL_${a}_symlinks.txt" "$H/ctl/"
  echo "$a seal_ok=$(cd "$H/$a/inputs" && sha256sum -c "$H/ctl/SEAL_${a}_inputs.sha256" | grep -c ': OK$') links=$(find $H/$a/inputs -type l | wc -l) files=$(find $H/$a/inputs -type f | wc -l)"
done
sha256sum $H/ctl/SEAL_*
tail -2 $H/ctl/pull.log | cut -c1-200; df -B1 /mnt/evo /home | tail -2
