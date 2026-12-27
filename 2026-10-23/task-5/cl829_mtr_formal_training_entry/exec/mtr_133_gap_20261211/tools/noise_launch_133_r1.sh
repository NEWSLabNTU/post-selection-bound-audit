set -eu
# CL1017-07 step 2 launcher on 133: start the 0.1 m noise driver for seed 07 only after step 1 passed.
# Refuses unless zero_n2_01 shows every picked window bitwise equal and both negative controls failing as required,
# no seed-06 certificate process is alive, and the driver is not already running. Writes only under the own directory.
umask 077
D=/var/tmp/thsxw_mtr_womd07_133_20261211
cd "$D"
date -Iseconds
test "$(sha256sum tools/noise_driver_133.sh | cut -d' ' -f1)" = ead51cdc5c89b443d850b6c1f91e26127883019fffdcd1e74bee6f8018aefc17
test "$(sha256sum tools/noise_s07_133.py | cut -d' ' -f1)" = b0cc10eb2908bfb997c6e1b0f33e8981c42837e0947e311190c39e1b98138e5a
c=$(grep '^ZERO_N2_COMPLETE' zero_n2_01.log)
echo "$c" | grep -q '"all_windows_bitwise_equal": true' || { echo "NOISE_REFUSED step 1 did not pass"; exit 3; }
echo "$c" | grep -q '"controls_failed_as_required": true' || { echo "NOISE_REFUSED step 1 controls did not fail"; exit 3; }
echo "$c" | grep -q '"mode": "real"' || { echo "NOISE_REFUSED step 1 was not the real run"; exit 3; }
if pgrep -u thsxw -f "certificate_middle_20261210/[r]un_middle.py|certificate_tail_5109_5858_20261210/[s]egment.py|tools/[n]oise_driver_133.sh" > /dev/null; then
  echo "NOISE_REFUSED a seed-06 certificate process or the driver is alive"; exit 3; fi
test ! -e noise/driver.log
mkdir -p noise
nohup setsid bash tools/noise_driver_133.sh "${1:-0}" "${2:-750}" > noise/driver.log 2>&1 < /dev/null &
echo "NOISE_DRIVER_SUBMITTED $! from ${1:-0} seg ${2:-750}"
sleep 45
grep -vE 'UserWarning|IntTensor' noise/driver.log | tail -n 8 | cut -c1-300
echo CL1017_07_NOISE_LAUNCH_END
