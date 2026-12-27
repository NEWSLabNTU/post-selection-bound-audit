nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
set -euo pipefail
umask 077
P=/tmp3/thsxw_mtr_formal/mtr0708_resume/package_r1
test ! -e /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/RELEASE_RESUME_S08.json
printf '%s\n' '{"facts_sha256": "7c10a5988e520804ddfa3c153b6ceec8ed47107395b6ecf1cb0c7040da645bc6", "program_sha256": "594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a", "release_doc": "RELEASE_CL1017_21_RESUME_0708.md", "release_doc_sha256": "a8afdb2cd09913188a2551205d59c8391f06ce91b5b78b83c1adfdb51622ac3c", "schema": "cl1017-21-mtr-resume-release-v1", "seed": 20261008}' > /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/RELEASE_RESUME_S08.json
echo "73ae85e54c98746b65e53a4f5d1aca0d56ea52f0e3d47d4aeee45b0e6a2165c9  /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/RELEASE_RESUME_S08.json" | sha256sum -c
test ! -e /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261007/RELEASE_RESUME_S07.json
printf '%s\n' '{"facts_sha256": "0f29a4490c9153d7fb439c91b89d22799bf4e31f4a012b461d8a7c9a441c53e4", "program_sha256": "594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a", "release_doc": "RELEASE_CL1017_21_RESUME_0708.md", "release_doc_sha256": "a8afdb2cd09913188a2551205d59c8391f06ce91b5b78b83c1adfdb51622ac3c", "schema": "cl1017-21-mtr-resume-release-v1", "seed": 20261007}' > /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261007/RELEASE_RESUME_S07.json
echo "1f55de22aeccd156b404c9cbbb69f1388c63ed212703f248907296c9eeedee55  /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261007/RELEASE_RESUME_S07.json" | sha256sum -c
setsid /usr/bin/python3 -I -S -B $P/tools/auto_resume_142.py --facts $P/facts/FACTS_S08.json --facts-sha256 7c10a5988e520804ddfa3c153b6ceec8ed47107395b6ecf1cb0c7040da645bc6 > /tmp3/thsxw_mtr_formal/mtr0708_resume/watch_08_stdout.txt 2>&1 < /dev/null &
setsid /usr/bin/python3 -I -S -B $P/tools/auto_resume_142.py --facts $P/facts/FACTS_S07.json --facts-sha256 0f29a4490c9153d7fb439c91b89d22799bf4e31f4a012b461d8a7c9a441c53e4 > /tmp3/thsxw_mtr_formal/mtr0708_resume/watch_07_stdout.txt 2>&1 < /dev/null &
sleep 5
pgrep -af auto_resume_142.py || true
tail -n 3 /tmp3/thsxw_mtr_formal/mtr0708_resume/state_0*/watch.log
date -Is
echo ARMED_RESUME
