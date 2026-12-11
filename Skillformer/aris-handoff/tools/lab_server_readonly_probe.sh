#!/usr/bin/env bash
printf '%s\n' 'BLOCKED: retired executed probe; future remote access requires an explicitly approved, bounded replacement.' >&2
exit 78

set -u

project_root="/mnt/disk1/thsxw/unitraj_av2_v1"
archive_root="/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/zips"
extracted_root="/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2"

printf 'SECTION identity\n'
printf 'user='; id -un
printf 'host='; hostname
printf 'kernel='; uname -srm
printf 'time='; date -Iseconds

printf 'SECTION resources\n'
printf 'cpu_count='; nproc
awk '/MemTotal:/{print "memory_kib=" $2}' /proc/meminfo
if command -v nvidia-smi >/dev/null 2>&1; then
  nvidia-smi --query-gpu=index,name,memory.total,memory.used,utilization.gpu,driver_version --format=csv,noheader,nounits
  printf 'GPU_COMPUTE_APPS_BEGIN\n'
  nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_gpu_memory --format=csv,noheader,nounits 2>&1 || true
  printf 'GPU_COMPUTE_APPS_END\n'
else
  printf 'nvidia_smi=missing\n'
fi

printf 'SECTION paths\n'
for target in "$project_root" "$archive_root" "$extracted_root"; do
  printf 'PATH_BEGIN %s\n' "$target"
  if [ -e "$target" ]; then
    printf 'exists=yes\n'
    printf 'realpath='; realpath "$target"
    stat -c 'type=%F mode=%a owner=%U group=%G size_bytes=%s mtime=%y' "$target"
    [ -r "$target" ] && printf 'readable=yes\n' || printf 'readable=no\n'
    [ -w "$target" ] && printf 'writable_permission=yes\n' || printf 'writable_permission=no\n'
    findmnt -T "$target" -n -o SOURCE,FSTYPE,OPTIONS 2>&1 || true
    df -B1 --output=source,fstype,size,used,avail,pcent,target "$target" 2>&1 || true
  else
    printf 'exists=no\n'
  fi
  printf 'PATH_END %s\n' "$target"
done

printf 'SECTION archives\n'
if [ -d "$archive_root" ]; then
  printf 'archive_file_count='; find "$archive_root" -maxdepth 1 -type f -printf '.' | wc -c
  printf 'ARCHIVE_LIST_BEGIN\n'
  find "$archive_root" -maxdepth 1 -type f -printf '%f\t%s\t%TY-%Tm-%TdT%TH:%TM:%TS\n' | sort
  printf 'ARCHIVE_LIST_END\n'
fi

printf 'SECTION extracted\n'
if [ -d "$extracted_root" ]; then
  printf 'db_file_count='; find "$extracted_root" -type f -name '*.db' -printf '.' | wc -c
  printf 'db_directory_count='; find "$extracted_root" -type f -name '*.db' -printf '%h\n' | sort -u | wc -l
  printf 'filename_recording_count_unverified='; \
    find "$extracted_root" -type f -name '*.db' -printf '%P\n' | \
    awk -F/ '{name=$NF; sub(/_[0-9]+_[0-9]+\.db$/, "", name); print name}' | \
    sort -u | wc -l
  printf 'DB_ROLE_COUNTS_BEGIN\n'
  find "$extracted_root/data/cache" -mindepth 2 -maxdepth 2 -type f -name '*.db' -printf '%P\n' | \
    awk -F/ '{db[$1]++; name=$NF; sub(/_[0-9]+_[0-9]+\.db$/, "", name); key=$1 SUBSEP name; rec[key]=1; roles[$1]=1} END {for (key in rec) {split(key,a,SUBSEP); rc[a[1]]++} for (role in roles) print role "\t" db[role] "\t" rc[role]}' | sort
  printf 'DB_ROLE_COUNTS_END\n'
  printf 'CROSS_ROLE_RECORDINGS_BEGIN\n'
  find "$extracted_root/data/cache" -mindepth 2 -maxdepth 2 -type f -name '*.db' -printf '%P\n' | \
    awk -F/ '{role=$1; name=$NF; sub(/_[0-9]+_[0-9]+\.db$/, "", name); key=name SUBSEP role; if (!seen[key]++) {count[name]++; roles[name]=(roles[name] ? roles[name] "," role : role)}} END {for (name in count) if (count[name] > 1) print name "\t" roles[name]}' | sort | head -200
  printf 'CROSS_ROLE_RECORDINGS_END\n'
  printf 'EXTRACTED_TOP_DIRS_BEGIN\n'
  find "$extracted_root" -mindepth 1 -maxdepth 4 -type d -printf '%P\n' | sort | head -200
  printf 'EXTRACTED_TOP_DIRS_END\n'
  printf 'DB_SAMPLE_BEGIN\n'
  find "$extracted_root" -type f -name '*.db' -printf '%P\n' | sort | head -30
  printf 'DB_SAMPLE_END\n'
  printf 'EXTRACTED_NON_DB_FILES_BEGIN\n'
  find "$extracted_root" -maxdepth 6 -type f ! -name '*.db' -printf '%P\t%s\n' | sort | head -200
  printf 'EXTRACTED_NON_DB_FILES_END\n'
fi

printf 'SECTION forbidden_markers\n'
printf 'FORBIDDEN_PATHS_BEGIN\n'
find "$project_root" -maxdepth 6 \
  \( -iname '*confirmation*' -o -iname '*sealed20*' \) \
  -printf '%y\t%p\n' 2>/dev/null | sort | head -200
printf 'FORBIDDEN_PATHS_END\n'
printf 'SPLIT_METADATA_FILES_BEGIN\n'
find "$project_root" -maxdepth 7 -type f \
  \( -iname '*split*' -o -iname '*manifest*' -o -iname '*whitelist*' -o -iname '*exclude*' -o -iname '*sealed*' -o -iname '*confirmation*' \) \
  -printf '%p\t%s\n' 2>/dev/null | sort | head -300
printf 'SPLIT_METADATA_FILES_END\n'

printf 'SECTION tools\n'
for tool in python3 conda git screen; do
  if command -v "$tool" >/dev/null 2>&1; then
    printf '%s=%s\n' "$tool" "$(command -v "$tool")"
  else
    printf '%s=missing\n' "$tool"
  fi
done
python3 --version 2>&1 || true

printf 'PROBE_COMPLETE\n'
