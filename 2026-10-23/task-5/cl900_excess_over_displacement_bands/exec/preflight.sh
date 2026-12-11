nvidia-smi
free -g
date -Iseconds
set -eu
code=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
feat=/home/thsxw/cl131/policy_pipeline_v1_0/features
sha256sum "$code/cl162/core.py" "$code/cl162/report.py" "$code/inputs/stat_inference.py"
ls -ld "$feat" /home/thsxw/cl131/cl887_flip_overlap

printf 'cl900_exists='; if test -e /home/thsxw/cl131/cl887_flip_overlap/cl900; then printf 'yes\n'; else printf 'no\n'; fi
