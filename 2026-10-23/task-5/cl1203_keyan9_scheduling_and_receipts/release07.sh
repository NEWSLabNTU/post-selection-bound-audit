set -eu
date -Is
cd /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261007
if [ -f RELEASE_S07.json ];then sha256sum RELEASE_S07.json launch_07_a0001.py MTR_NUPLAN_S20261007_CANDIDATE.json;cat RELEASE_S07.json;else echo RELEASE_ABSENT;fi
date -Is
