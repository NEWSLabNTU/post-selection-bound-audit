#!/usr/bin/env bash
set -uo pipefail
cd /mnt/d/Codex/Skillformer/aris-handoff/tools
exec /usr/bin/env -i \
  HOME=/home/thsxw \
  USER=thsxw \
  LOGNAME=thsxw \
  LANG=C.UTF-8 \
  LC_ALL=C.UTF-8 \
  PATH=/home/thsxw/skillformer_envs/sf_server_cu128/bin:/usr/bin:/bin \
  CUDA_VISIBLE_DEVICES= \
  /home/thsxw/skillformer_envs/sf_server_cu128/bin/python -E -s -B -m unittest -v \
  test_stat_parent_shards_v3.py \
  test_verify_server_parent_map_v4.py \
  test_formal_parent_pipeline_v2.py
