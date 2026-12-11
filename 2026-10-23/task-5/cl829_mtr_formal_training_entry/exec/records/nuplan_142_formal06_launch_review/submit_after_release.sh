set -eu
cd /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006
printf '%s  %s\n' e34df1454b63a52161270e445bb37c2878b95de028cd0846276353af975442f0 launch_06_review.py | sha256sum -c -
exec /usr/bin/python3 -I -S -B /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/launch_06_review.py submit
