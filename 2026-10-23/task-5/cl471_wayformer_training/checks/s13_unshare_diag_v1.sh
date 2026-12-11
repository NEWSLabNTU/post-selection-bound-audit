#!/usr/bin/env bash
# CL536 diagnostic, local WSL only: where does the ignored SIGTERM come from?  Raw values only; judges nothing; signals nothing.
show() { echo "== $1"; shift; "$@"; echo "rc=$?"; }
show "this WSL shell" grep -E '^Sig(Ign|Cgt|Blk)' /proc/self/status
show "under unshare without --fork" unshare --user --map-root-user grep -E '^Sig(Ign|Cgt|Blk)' /proc/self/status
show "under unshare --fork" unshare --user --map-root-user --pid --fork grep -E '^Sig(Ign|Cgt|Blk)' /proc/self/status
show "under unshare --fork --kill-child" unshare --user --map-root-user --pid --fork --kill-child grep -E '^Sig(Ign|Cgt|Blk)' /proc/self/status
unshare --version
mount --version
echo END_UNSHARE_DIAG
