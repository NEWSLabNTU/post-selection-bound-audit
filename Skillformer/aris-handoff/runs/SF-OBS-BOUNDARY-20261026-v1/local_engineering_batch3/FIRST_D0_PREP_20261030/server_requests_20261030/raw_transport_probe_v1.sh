#!/bin/bash
# Harmless local WSL transport probe. It reads no files and writes no outputs.
set -eu
case "${PROBE_EXIT_CODE:-}" in
  0|7) ;;
  *) exit 64 ;;
esac
printf 'RAW_TRANSPORT_PROBE=%s\n' "$PROBE_EXIT_CODE"
exit "$PROBE_EXIT_CODE"
