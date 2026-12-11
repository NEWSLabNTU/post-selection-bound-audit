nvidia-smi
set -eu
date -Iseconds
echo 'PART /tmp3'
df -B1 --output=source,size,used,avail,pcent,target /tmp3
echo SURVEY_END
