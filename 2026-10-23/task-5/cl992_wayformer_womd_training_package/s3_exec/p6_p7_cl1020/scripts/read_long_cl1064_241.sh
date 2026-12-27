# read-only: the console of the rehearsal that ran after its connection was closed
R=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_cl1055_chain_03
date '+%F %T %z'
tmux ls | grep c64_driver_03
cat $R/console.txt; sha256sum $R/console.txt
