#!/usr/bin/env bash
set -euo pipefail
umask 077
case ${1:-} in
    agent-child)
        python_exe=$2
        mode=$3
        if [[ ! ${SSH_AGENT_PID:-} =~ ^[0-9]+$ || ${SSH_AUTH_SOCK:-} != "$PWD/.cl722-direct-probe-agent.sock" ]]; then
            printf 'EPHEMERAL_AGENT_NOT_AVAILABLE\n' >&2
            exit 20
        fi
        printf 'EPHEMERAL_AGENT_PID %s\n' "$SSH_AGENT_PID"
        cleanup() {
            if /usr/bin/ssh-add -D; then
                printf 'EPHEMERAL_AGENT_KEYS_CLEARED pid=%s\n' "$SSH_AGENT_PID"
            else
                printf 'EPHEMERAL_AGENT_CLEAR_FAILED pid=%s\n' "$SSH_AGENT_PID" >&2
            fi
            if /usr/bin/ssh-agent -k >/dev/null; then
                printf 'EPHEMERAL_AGENT_EXIT_REQUESTED pid=%s\n' "$SSH_AGENT_PID"
            else
                printf 'EPHEMERAL_AGENT_EXIT_REQUEST_FAILED pid=%s\n' "$SSH_AGENT_PID" >&2
            fi
        }
        trap cleanup EXIT
        if [[ $mode == batch ]]; then
            export SSH_ASKPASS_REQUIRE=never
            /usr/bin/ssh-add -t 600 -H ./direct_agent_constraints_20261128.known_hosts \
                -h 'thsxw@10.4.42.243' -h '10.4.42.243>thsxw@10.2.15.142' "$HOME/.ssh/id_ed25519" </dev/null
        elif [[ $mode == interactive ]]; then
            /usr/bin/ssh-add -t 600 -H ./direct_agent_constraints_20261128.known_hosts \
                -h 'thsxw@10.4.42.243' -h '10.4.42.243>thsxw@10.2.15.142' "$HOME/.ssh/id_ed25519"
        else
            exit 21
        fi
        printf 'EPHEMERAL_AGENT_KEY_LOADED\n'
        "$python_exe" -B direct_probe_r2.py
        ;;
    batch|interactive)
        mode=$1
        python_exe=$2
        exec /usr/bin/ssh-agent -a "$PWD/.cl722-direct-probe-agent.sock" -t 600 \
            /usr/bin/bash ./run_direct_probe_ephemeral.sh agent-child "$python_exe" "$mode"
        ;;
    *) exit 22 ;;
esac
