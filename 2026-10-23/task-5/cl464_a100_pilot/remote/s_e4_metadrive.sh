nvidia-smi -L >/dev/null
export PYTHONDONTWRITEBYTECODE=1
V=/home/thsxw/cl464/venv310/bin
grep -n "seaborn" /home/thsxw/cl464/src/MetaDrive/metadrive/base_class/base_object.py | head -3
grep -nE "version|install_requires" /home/thsxw/cl464/src/MetaDrive/setup.py | head -8
ls -d /home/thsxw/cl464/src/MetaDrive/*.egg-info /home/thsxw/cl464/src/ScenarioNet/*.egg-info 2>&1
$V/python -m pip uninstall -y metadrive-simulator 2>&1 | tail -1
$V/python -m pip install --no-cache-dir --no-deps --no-build-isolation -e /home/thsxw/cl464/src/MetaDrive 2>&1 | tail -2
$V/python -m pip show metadrive-simulator scenarionet 2>/dev/null | grep -E '^(Name|Version|Location|Editable)'
cd /tmp && $V/python -B -c 'import metadrive, scenarionet; print(metadrive.__file__, scenarionet.__file__)'
cd /home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch && $V/python -B -c 'import unitraj.models, unitraj.datasets; from unitraj.models.wayformer.wayformer import Wayformer; print("imports ok")' 2>&1 | tail -3
$V/python -m pip check 2>&1 | head
cd /home/thsxw/cl464/src && find UniTraj_dea7c744_worker_patch -type f -print0 | sort -z | xargs -0 sha256sum > /home/thsxw/cl464/logs/src_sha_after_install.txt && find ScenarioNet MetaDrive -type f -print0 | sort -z | xargs -0 sha256sum >> /home/thsxw/cl464/logs/src_sha_after_install.txt; wc -l /home/thsxw/cl464/logs/src_sha_after_install.txt
