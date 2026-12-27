nvidia-smi -L >/dev/null
timeout 25 ssh -v -o BatchMode=yes -o ConnectTimeout=15 thsxw@140.112.28.100 true </dev/null 2>&1 | grep -i -E 'authentications that can continue|denied|Authenticated|closed|reset|Host key|Offering' | cut -c1-160
ls /home/thsxw/.ssh | cat
