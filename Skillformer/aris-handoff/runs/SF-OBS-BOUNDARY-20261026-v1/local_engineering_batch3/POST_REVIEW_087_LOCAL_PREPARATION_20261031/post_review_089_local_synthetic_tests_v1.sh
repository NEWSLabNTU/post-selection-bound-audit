#!/bin/bash
set -u

out=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_REVIEW_087_LOCAL_PREPARATION_20261031/POST_REVIEW_089_LOCAL_SYNTHETIC_TEST_ATTEMPT1_20261031
python=/home/thsxw/skillformer_envs/sf_server_cu128/bin/python
tools=/mnt/d/Codex/Skillformer/aris-handoff/tools

/usr/bin/mkdir "$out" || exit 90

/usr/bin/env -i \
  PATH=/home/thsxw/skillformer_envs/sf_server_cu128/bin:/usr/bin:/bin \
  HOME=/tmp/skillformer_post089_test_home \
  LANG=C.UTF-8 LC_ALL=C.UTF-8 \
  PYTHONPATH="$tools" PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= \
  "$python" -c 'import json,platform,sys; import numpy,torch; import nuplan; print(json.dumps({"executable":sys.executable,"python":platform.python_version(),"numpy":numpy.__version__,"torch":torch.__version__,"nuplan_file":nuplan.__file__},sort_keys=True))' \
  >"$out/versions.stdout.txt" 2>"$out/versions.stderr.txt"
versions_rc=$?
/usr/bin/printf '%s\n' "$versions_rc" >"$out/versions.exit_code.txt"
if [ "$versions_rc" -ne 0 ]; then
  /usr/bin/printf '%s\n' "$versions_rc" >"$out/exit_code.txt"
  exit "$versions_rc"
fi

/usr/bin/env -i \
  PATH=/home/thsxw/skillformer_envs/sf_server_cu128/bin:/usr/bin:/bin \
  HOME=/tmp/skillformer_post089_test_home \
  LANG=C.UTF-8 LC_ALL=C.UTF-8 \
  PYTHONPATH="$tools" PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= \
  "$python" -m unittest -v \
    test_stat_parent_shards_v2 \
    test_verify_server_parent_map_v3 \
    test_formal_parent_pipeline_v1 \
  >"$out/tests.stdout.txt" 2>"$out/tests.stderr.txt"
test_rc=$?
/usr/bin/printf '%s\n' "$test_rc" >"$out/tests.exit_code.txt"
/usr/bin/printf '%s\n' "$test_rc" >"$out/exit_code.txt"
exit "$test_rc"
