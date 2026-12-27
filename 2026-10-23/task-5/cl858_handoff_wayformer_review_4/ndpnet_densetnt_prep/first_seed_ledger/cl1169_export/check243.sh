nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
nice -n 19 date -Is
echo 'Expected: same account and NAS as CL1169 C08, batch SFTP pwd succeeds with no prompt, exit 0'
nice -n 19 findmnt -rn -M /home/thsxw/labdrive_home -o SOURCE,TARGET,FSTYPE
set +e
printf 'pwd\n' | nice -n 19 sftp -b - -oBatchMode=yes -oStrictHostKeyChecking=yes -oUpdateHostKeys=no -oConnectTimeout=15 -oNumberOfPasswordPrompts=0 -oClearAllForwardings=yes thsxw@140.112.28.100
rc=$?
echo "SFTP_BATCH_EXIT $rc"
nice -n 19 date -Is
exit "$rc"
