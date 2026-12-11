date -Iseconds
H=/home/thsxw/cl417_exposure
SSH="ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30"
for a in mx my; do
  [ -e "$H/$a/inputs" ] && { echo "STOP: $H/$a/inputs exists"; exit 3; }
  rsync -a --no-links -e "$SSH" "thsxw@10.4.42.243:/mnt/disk1/thsxw/cl417_exposure/$a/inputs/" "$H/$a/inputs/" || { echo "STOP: rsync $a"; exit 3; }
  rsync -a -e "$SSH" "thsxw@10.4.42.243:/mnt/disk1/thsxw/cl417_exposure/p1/SEAL_${a}_inputs.sha256" "thsxw@10.4.42.243:/mnt/disk1/thsxw/cl417_exposure/p1/SEAL_${a}_symlinks.txt" "$H/ctl/"
  ( cd "$H/$a/inputs" && sha256sum -c "$H/ctl/SEAL_${a}_inputs.sha256" | grep -c ': OK$' ); echo "$a links_present=$(find $H/$a/inputs -type l | wc -l) files=$(find $H/$a/inputs -type f | wc -l)"
done
sha256sum $H/ctl/SEAL_*
tail -4 $H/ctl/pull.log; df -B1 /mnt/evo | tail -1
