#!/usr/bin/env bash
# Foreground launcher for a separately approved, generated-only target session.
set -euo pipefail
umask 077

if [[ $# != 5 ]]; then
    printf '%s\n' 'usage: run_generated_target.sh CASE_ROOT ENV_ROOT PYTHON MODE VALUE' >&2
    exit 64
fi
root=$1
env_root=$2
python=$3
mode=$4
value=$5
[[ ${HOSTNAME%%.*} == newslab-server-241 ]]
[[ $root =~ ^/tmp/cl770_production_recovery_acceptance_01/[A-Za-z0-9_-]{1,32}-(healthy|fault)$ ]]
[[ $(realpath -e -- "$root") == "$root" ]]
project_env=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
[[ $env_root == "$project_env" || $env_root =~ ^/(usr|opt|home)/[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*$ ]]
[[ $(realpath -e -- "$env_root") == "$env_root" ]]
[[ $python == "$env_root/"* && $(realpath -e -- "$python") == "$python" && -x $python ]]
if [[ $env_root == "$project_env" ]]; then
    [[ $python == "$project_env/bin/python3.10" ]]
    read -r project_python_sha _ < <(sha256sum -- "$python")
    [[ $project_python_sha == 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8 ]]
fi
[[ $(realpath -e -- "$root/package") == "$root/package" ]]
[[ $(stat -c '%a:%u' "$root") == "700:$(id -u)" ]]

scope=(--clearenv --setenv PATH /usr/bin:/bin --setenv CUDA_VISIBLE_DEVICES ''
       --setenv OPENBLAS_NUM_THREADS 1 --setenv OMP_NUM_THREADS 1 --setenv MKL_NUM_THREADS 1
       --unshare-pid --unshare-net --unshare-ipc --die-with-parent --new-session
       --ro-bind /usr /usr --proc /proc --dev /dev --tmpfs /tmp
       --bind "$root" "$root" --ro-bind "$root/package" "$root/package" --chdir "$root")
for alias in bin lib lib64; do
    if [[ -L /$alias && $(readlink -- "/$alias") == "usr/$alias" ]]; then
        scope+=(--symlink "usr/$alias" "/$alias")
    fi
done
if [[ $env_root != /usr/* ]]; then scope+=(--ro-bind "$env_root" "$env_root"); fi

generator=("$python" -I -B -X utf8 "$root/package/generate_recovery_fixture.py" --root "$root")
case "$mode" in
    generate)
        [[ $value == generated-only ]]
        exec timeout --signal=TERM --kill-after=5s 180s bwrap "${scope[@]}" "${generator[@]}" --mode generate
        ;;
    initialize)
        [[ $value =~ ^[a-f0-9]{64}$ ]]
        scope+=(--ro-bind "$root/inputs" "$root/inputs")
        exec timeout --signal=TERM --kill-after=5s 120s bwrap "${scope[@]}" "${generator[@]}" \
            --mode initialize --approval-sha "$value"
        ;;
    bind)
        [[ $value =~ ^[a-z0-9_]{1,50}$ ]]
        scope+=(--ro-bind "$root/inputs" "$root/inputs")
        exec timeout --signal=TERM --kill-after=5s 60s bwrap "${scope[@]}" "${generator[@]}" --mode operation --step "$value"
        ;;
    run)
        [[ $value =~ ^([a-z0-9_]{1,50}):([a-f0-9]{64}):([a-f0-9]{64})$ ]]
        step=${BASH_REMATCH[1]}
        site_sha=${BASH_REMATCH[2]}
        operation_sha=${BASH_REMATCH[3]}
        scope+=(--ro-bind "$root/control" "$root/control" --ro-bind "$root/inputs" "$root/inputs")
        case "$step" in
            f3_x|f3_y) ;;
            score_y|healthy_score|seed_failure)
                scope+=(--tmpfs "$root/inputs/M_X-scenes" --tmpfs "$root/inputs/M_Y-scenes")
                ;;
            recover|bad_*|healthy_decision|healthy_terminal|decision_after_recovery|terminal_after_recovery)
                scope+=(--tmpfs "$root/inputs/M_X-scenes" --tmpfs "$root/inputs/M_Y-scenes"
                        --tmpfs "$root/inputs/truth" --tmpfs "$root/inputs/historical")
                ;;
            *) exit 64 ;;
        esac
        case "$step" in
            decision_after_recovery|terminal_after_recovery)
                healthy=${root%-fault}-healthy
                [[ $(realpath -e -- "$healthy") == "$healthy" ]]
                scope+=(--ro-bind "$healthy/observations" "$healthy/observations"
                        --ro-bind "$healthy/work/operations" "$healthy/work/operations"
                        --ro-bind "$healthy/staging/comparison_recipe.json" "$healthy/staging/comparison_recipe.json")
                ;;
        esac
        # The approved step's digest is printed before launch and remains in parent.json.
        [[ ! -L $root/control/site.json && ! -L $root/control/$step.json ]]
        read -r actual_site _ < <(sha256sum -- "$root/control/site.json")
        read -r actual_operation _ < <(sha256sum -- "$root/control/$step.json")
        [[ $site_sha == "$actual_site" && $operation_sha == "$actual_operation" ]]
        printf 'site_sha256=%s operation_sha256=%s step=%s\n' "$site_sha" "$operation_sha" "$step"
        exec timeout --signal=TERM --kill-after=5s 240s bwrap "${scope[@]}" \
            "$python" -I -B -X utf8 "$root/package/target_recovery_cases.py" --root "$root" \
            --case "$step" --site-sha "$site_sha" --operation-sha "$operation_sha"
        ;;
    *) exit 64 ;;
esac
