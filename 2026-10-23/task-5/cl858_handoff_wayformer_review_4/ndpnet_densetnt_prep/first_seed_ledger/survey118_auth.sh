date -Is
ssh -v -o BatchMode=yes -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o ConnectTimeout=8 -i /home/thsxw/.ssh/id_ed25519_labnas thsxw@140.112.28.100 'stat -c "%n %U %G %a" /home/ndpnet_densetnt_evalprep_20261203' 2>&1 | grep -E 'Authenticated to|Permission denied|Host key verification|/home/ndpnet'
stat -c '%n %U %G %a' /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/native_v1/windows.jsonl
