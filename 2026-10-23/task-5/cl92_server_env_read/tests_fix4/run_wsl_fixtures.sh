#!/bin/bash
# Runs the CL v0.92 fixtures in WSL.  Nothing connects anywhere; temporary directories live under WSL /tmp and are removed.
export PYTHONDONTWRITEBYTECODE=1
export PYTHONIOENCODING=utf-8
cd /tmp || exit 9
python3 -B "/mnt/d/Codex/2026-10-23/task-5/cl92_server_env_read/tests_fix4/$1" -v
echo "exit=$?"
