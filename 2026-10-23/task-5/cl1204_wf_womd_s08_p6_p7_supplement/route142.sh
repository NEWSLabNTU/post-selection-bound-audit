set -u
date -Is
hostname
findmnt -nr -t nfs,nfs4,cifs -o TARGET | grep -E '^/(tmp3|mnt|home|data|share)' || :
ssh -T -o BatchMode=yes -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o ConnectTimeout=6 -o ForwardAgent=no -o PasswordAuthentication=no -o ClearAllForwardings=yes thsxw@10.4.42.241 hostname </dev/null
echo "EXISTING_ROUTE_RC $?"
