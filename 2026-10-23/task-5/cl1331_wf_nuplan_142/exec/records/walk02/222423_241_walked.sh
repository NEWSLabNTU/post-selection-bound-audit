nvidia-smi -L >/dev/null
cd /home/thsxw/wf_nuplan_7b_walk_02/service && sha256sum *.py wfsvc/*.py 2>/dev/null
echo LISTED
