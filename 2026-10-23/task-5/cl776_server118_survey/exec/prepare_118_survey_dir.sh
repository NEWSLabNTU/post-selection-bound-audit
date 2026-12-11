#!/usr/bin/env bash
set -euo pipefail
printf 'OBSERVED_AT=%s\n' "$(date -Is)"
mkdir -m 700 -- "$HOME/cl776_survey"
stat -c 'SURVEY_DIR %n mode=%a owner=%U' -- "$HOME/cl776_survey"
