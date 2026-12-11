#!/usr/bin/env bash
set -euo pipefail
export PATH=/usr/bin:/bin
export SSH_ASKPASS_REQUIRE=never

root=$(cygpath -u "$2")
default_identity=$(cygpath -u "$3")
identity_118=$(cygpath -u "$4")
pins="$root/records/route_agent_known_hosts"
if [[ $1 == launch ]]; then
    printf 'LOCAL_SSH_VERSION '
    ssh -V
    exec ssh-agent -t 1800 bash --noprofile --norc "$0" agent-child "$2" "$3" "$4"
fi
[[ $1 == agent-child && -n ${SSH_AUTH_SOCK:-} ]]
ssh-add -t 1800 -H "$pins" \
    -h '10.2.15.118' \
    -h '10.2.15.118>thsxw@10.2.15.142' \
    -h '10.2.15.118>thsxw@10.4.42.243' \
    -h '10.2.15.118>thsxw@10.4.42.241' \
    "$default_identity" </dev/null
printf 'SESSION_AGENT_PUBLIC_IDENTITY\n'
ssh-add -l

{
    printf '%s\n' 'set -euo pipefail' 'umask 077' 'set -C' '[[ -d "$HOME/cl776_survey" && -O "$HOME/cl776_survey" && ! -L "$HOME/cl776_survey" ]]'
    printf '%s\n' '[[ -n ${SSH_AUTH_SOCK:-} ]]' 'cat > "$HOME/cl776_survey/cl776_route_known_hosts" <<'\''CL776_PINS'\'''
    cat "$pins"
    printf '%s\n' 'CL776_PINS' 'sha256sum "$HOME/cl776_survey/cl776_route_known_hosts"'
    printf '%s\n' 'python3 -I -B - <<'\''CL776_PY'\'''
    cat "$root/bench_118_routes.py"
    printf '\n%s\n' 'CL776_PY'
} | ssh -F none -A -T -o BatchMode=yes -o StrictHostKeyChecking=yes \
    -o "UserKnownHostsFile=$pins" -o GlobalKnownHostsFile=none -o HostKeyAlgorithms=ssh-ed25519 \
    -o UpdateHostKeys=no -o PreferredAuthentications=publickey -o IdentitiesOnly=yes -i "$identity_118" \
    -o ClearAllForwardings=yes -o Compression=no -o ConnectTimeout=8 thsxw@10.2.15.118 bash -s
