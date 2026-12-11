#!/usr/bin/env bash
set -eu
here=$(cd -- "$(dirname -- "$0")" && pwd -P)
/bin/bash --noprofile --norc -n "$here/shadow/start_241.sh"
/bin/bash --noprofile --norc -n "$here/staged/shadow_sequence.sh"
printf '%s\n' 'SHARED_SHELL_SYNTAX files=2 launch_executed=0'
