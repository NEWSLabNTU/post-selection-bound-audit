nvidia-smi
cd /home/thsxw/wf_train; V=/home/thsxw/cl464/venv310/bin/python
mkdir -p /tmp3/thsxw_wf/gates
$V -B tools/make_frozen.py /home/thsxw/wf_train/entry /home/thsxw/wf_train/frozen g0001 train-s02-batch-0001-wayformer-full-a2 | cut -c1-600
$V -c "import json;json.dump(list(range(15772)),open('/home/thsxw/wf_train/frozen/gate_indices_0001_all.json','w'))"
