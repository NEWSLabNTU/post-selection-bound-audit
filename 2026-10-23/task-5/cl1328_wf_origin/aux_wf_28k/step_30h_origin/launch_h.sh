#!/bin/bash
nvidia-smi --query-gpu=index --format=csv,noheader >/dev/null 2>&1 || exit 75
set -euo pipefail
umask 077
ulimit -c 0
cd /home/thsxw/WF_W06_30H
[[ "$#" == 2 && "$1" =~ ^(06|07|08)$ && "$2" =~ ^[0-9a-f]{64}$ ]] || exit 76
[[ "$(pwd -P)" == "$PWD" && "$(id -u)" == 1000090 && "$(hostname)" == newslab-server-241 ]]
for d in . once orders keeper; do
  [[ -d "$d" && ! -L "$d" && "$(stat -c %u:%a "$d")" == 1000090:700 ]]
done
for f in seed_h.sh w06.pyz "orders/$1.json" "keeper/$1.json"; do
  [[ -f "$f" && ! -L "$f" && "$(stat -c %u:%h "$f")" == 1000090:1 ]]
done
[[ ! -e "once/W06-$1.outer" && ! -L "once/W06-$1.outer" && ! -e "once/W06-$1" && ! -L "once/W06-$1" ]]
printf '%s  %s\n' 'd5fbaf34d6d85386d66a896fdf6b9edab2de8e7633504f4a12749fdfb712eeba' seed_h.sh '022476fed599dd8ef0a4036ad61fd211f7fd3486ccb6a84ae4a47d6854ff05a9' w06.pyz "$2" "orders/$1.json" | sha256sum --status --strict -c -
exec tmux new-session -d -s "WF-W06-$1" "exec /bin/bash /home/thsxw/WF_W06_30H/seed_h.sh $1 $2"
