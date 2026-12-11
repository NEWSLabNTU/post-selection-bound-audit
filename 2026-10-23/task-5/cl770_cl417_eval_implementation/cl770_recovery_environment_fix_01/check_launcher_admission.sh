#!/usr/bin/env bash
# Local-only syntax and lexical admission check. Do not invoke the candidate launcher.
set -euo pipefail
launcher=$1
bash -n "$launcher"
admission=$(awk '/^project_env=/{print; getline; print; exit}' "$launcher")
[[ $admission == project_env=* && $admission == *'$env_root == "$project_env" ||'* ]]

check_admission() {
    local value=$1 expected=$2 actual=0
    env_root="$value" bash -c "$admission" || actual=$?
    printf '%s observed=%s expected=%s\n' "$value" "$actual" "$expected"
    [[ $actual == "$expected" ]]
}

project_env=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
check_admission "$project_env" 0
check_admission "${project_env}_other" 1
check_admission "${project_env%/*}" 1
check_admission "$project_env/lib" 1
check_admission /mnt/evo 1
check_admission /usr/bin 0
check_admission /opt/example 0
check_admission /home/example 0
