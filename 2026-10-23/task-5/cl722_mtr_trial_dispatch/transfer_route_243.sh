nvidia-smi
set -eu
date -Ins
ip route get 10.2.15.142
if test -r "$HOME/.ssh/known_hosts"; then
    if ssh-keygen -F 10.2.15.142 -f "$HOME/.ssh/known_hosts" >/dev/null; then
        printf 'PEER_TRUST 142 present\n'
    else
        printf 'PEER_TRUST 142 absent\n'
    fi
else
    printf 'PEER_TRUST 142 no-known-hosts-file\n'
fi
if test -n "${SSH_AUTH_SOCK:-}" && test -S "$SSH_AUTH_SOCK"; then
    printf 'CLIENT_AGENT present\n'
else
    printf 'CLIENT_AGENT absent\n'
fi
ssh -G -o BatchMode=yes thsxw@10.2.15.142 2>/dev/null |
    awk '$1 == "identityfile" {print $2}' |
    while IFS= read -r file; do
        candidate=${file/#\~/$HOME}
        if test -f "$candidate" && test -r "$candidate"; then
            printf 'CLIENT_IDENTITY_FILE available\n'
        fi
    done
date -Ins
