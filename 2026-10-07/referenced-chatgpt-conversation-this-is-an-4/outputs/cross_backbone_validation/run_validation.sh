#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
validation_python=/root/autodl-tmp/envs/confirmation/bin/python
validation_config=${1:-config.server.json}
"$validation_python" -u run_stage.py full --config "$validation_config"
