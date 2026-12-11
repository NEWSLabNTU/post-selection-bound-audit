#!/usr/bin/env bash
set -Eeuo pipefail
cd /root/autodl-tmp
diagnostic_python=/root/autodl-tmp/envs/confirmation/bin/python
if [ ! -x "$diagnostic_python" ]; then
  diagnostic_python=/root/autodl-tmp/envs/skillformer/bin/python
fi
test -x "$diagnostic_python"
"$diagnostic_python" -u selector_latency_profile_v1/profile.py \
  --output /root/autodl-tmp/selector_latency_profile_workspace_v1
"$diagnostic_python" -u -m selector_latency_profile_v1.cross_geometry \
  --output /root/autodl-tmp/selector_latency_profile_workspace_v1/cross_geometry
printf '\nBoth targeted diagnostics completed; original selector results preserved.\n'
