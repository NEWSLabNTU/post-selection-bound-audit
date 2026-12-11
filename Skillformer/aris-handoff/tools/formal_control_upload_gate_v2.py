"""Fixed wait-and-resample shell gate for future control uploads.

This module is local code generation input; it does not connect to a server.
The rendered shell keeps the four existing hard thresholds unchanged, samples
every 30 seconds, waits no longer than 1,800 seconds, and returns before the
calling upload script's first filesystem write if no sample passes.
"""
from __future__ import annotations


HARD_LOAD1_MAX = 24.0
MEM_AVAILABLE_KIB_MIN = 8 * 1024 * 1024
HARD_IO_SOME_AVG60_MAX = 10.0
HARD_IO_FULL_AVG60_MAX = 5.0
SAMPLE_INTERVAL_SECONDS = 30
MAX_GATE_WAIT_SECONDS = 1800
CONTROL_REMOTE_SCRIPT_MARGIN_SECONDS = 120
CONTROL_REMOTE_SCRIPT_TIMEOUT_SECONDS = MAX_GATE_WAIT_SECONDS + CONTROL_REMOTE_SCRIPT_MARGIN_SECONDS
CONTROL_LOCAL_SSH_MARGIN_SECONDS = 60
CONTROL_LOCAL_SSH_TIMEOUT_SECONDS = (CONTROL_REMOTE_SCRIPT_TIMEOUT_SECONDS
                                     + CONTROL_LOCAL_SSH_MARGIN_SECONDS)


PRESSURE_WAIT = r"""# SKILLFORMER_CONTROL_GATE_WAIT_V2_BEGIN
read_pressure_sample() {
  test -r /proc/loadavg; test -r /proc/meminfo; test -r /proc/pressure/io
  load1=$(awk 'NR==1 {print $1}' /proc/loadavg)
  mem_kib=$(awk '$1=="MemAvailable:" {print $2}' /proc/meminfo)
  io_some=$(awk '$1=="some" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
  io_full=$(awk '$1=="full" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
  test -n "$load1"; test -n "$mem_kib"; test -n "$io_some"; test -n "$io_full"
  [[ "$load1" =~ ^[0-9]+(\.[0-9]+)?$ ]]; [[ "$mem_kib" =~ ^[0-9]+$ ]]
  [[ "$io_some" =~ ^[0-9]+(\.[0-9]+)?$ ]]; [[ "$io_full" =~ ^[0-9]+(\.[0-9]+)?$ ]]
}
hard_gate_passes() {
  awk -v l="$load1" -v m="$mem_kib" -v s="$io_some" -v f="$io_full" \
    'BEGIN {exit !(l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0)}'
}
read_pressure() {
  gate_start_seconds=$SECONDS
  gate_sample_index=0
  while :; do
    gate_elapsed_seconds=$((SECONDS - gate_start_seconds))
    if [ "$gate_elapsed_seconds" -ge 1800 ]; then
      printf 'PREFLIGHT_TIMEOUT samples=%s elapsed_seconds=%s\n' \
        "$gate_sample_index" "$gate_elapsed_seconds" >&2
      return 1
    fi
    read_pressure_sample
    gate_sample_index=$((gate_sample_index + 1))
    gate_elapsed_seconds=$((SECONDS - gate_start_seconds))
    if hard_gate_passes && [ "$gate_elapsed_seconds" -lt 1800 ]; then
      printf 'PREFLIGHT_SAMPLE index=%s elapsed_seconds=%s load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s hard_pass=true\n' \
        "$gate_sample_index" "$gate_elapsed_seconds" "$load1" "$mem_kib" "$io_some" "$io_full"
      printf 'PREFLIGHT_PASS samples=%s elapsed_seconds=%s\n' \
        "$gate_sample_index" "$gate_elapsed_seconds"
      return 0
    fi
    printf 'PREFLIGHT_SAMPLE index=%s elapsed_seconds=%s load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s hard_pass=false\n' \
      "$gate_sample_index" "$gate_elapsed_seconds" "$load1" "$mem_kib" "$io_some" "$io_full"
    if [ "$gate_elapsed_seconds" -ge 1800 ]; then
      printf 'PREFLIGHT_TIMEOUT samples=%s elapsed_seconds=%s\n' \
        "$gate_sample_index" "$gate_elapsed_seconds" >&2
      return 1
    fi
    gate_remaining_seconds=$((1800 - gate_elapsed_seconds))
    gate_sleep_seconds=30
    if [ "$gate_remaining_seconds" -lt "$gate_sleep_seconds" ]; then
      gate_sleep_seconds=$gate_remaining_seconds
    fi
    sleep "$gate_sleep_seconds"
  done
}
# SKILLFORMER_CONTROL_GATE_WAIT_V2_END
"""


def validate_constants():
    if not (HARD_LOAD1_MAX == 24.0
            and MEM_AVAILABLE_KIB_MIN == 8 * 1024 * 1024
            and HARD_IO_SOME_AVG60_MAX == 10.0
            and HARD_IO_FULL_AVG60_MAX == 5.0
            and SAMPLE_INTERVAL_SECONDS == 30
            and MAX_GATE_WAIT_SECONDS == 1800
            and CONTROL_REMOTE_SCRIPT_TIMEOUT_SECONDS == 1920
            and CONTROL_LOCAL_SSH_TIMEOUT_SECONDS == 1980):
        raise RuntimeError("fixed control-upload gate or timeout constants differ")
    return True


validate_constants()

