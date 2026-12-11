set -euo pipefail
nvidia-smi -L
date -Ins
shopt -s nullglob dotglob
if [[ $(findmnt -nro TARGET -T /mnt/toshiba) != /mnt/toshiba ]]; then exit 30; fi
printf 'SUPP04_TOSHIBA_MOUNT\n'
ls -ld -- /mnt/toshiba
printf 'SUPP04_TOSHIBA_TOP_LEVEL_BEGIN\n'
for path in /mnt/toshiba/*; do
    if [[ -d "$path" ]]; then ls -ld -- "$path"; fi
done
printf 'SUPP04_TOSHIBA_TOP_LEVEL_END\n'
for path in /mnt/toshiba/*; do
    if [[ -d "$path" && ! -L "$path" && -w "$path" && -x "$path" ]] &&
       [[ $(findmnt -nro TARGET -T "$path") == /mnt/toshiba ]]; then
        printf 'SUPP04_TOSHIBA_WRITABLE_PARENT %s\n' "$path"
    fi
done
date -Ins
