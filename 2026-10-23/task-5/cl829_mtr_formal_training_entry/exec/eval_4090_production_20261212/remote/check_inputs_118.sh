nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
# read only: the inputs as 118 sees them on the lab drive
T=/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212
date -Is
ls $T; ls $T/windows | wc -l
sha256sum $T/WINDOWS.jsonl $T/RESULT.json $T/FILES_SHA256.txt
(cd $T && sha256sum -c --quiet FILES_SHA256.txt && echo INPUTS_OK_ON_118 $(wc -l < FILES_SHA256.txt))
date -Is
