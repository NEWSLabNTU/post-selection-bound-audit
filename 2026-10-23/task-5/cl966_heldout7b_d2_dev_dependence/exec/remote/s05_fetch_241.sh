# CL966 segment A: fetch the rehearsal outputs (base64 tar on stdout; SHA list on stderr).  Read-only.
# Excludes the synthetic label arrays (synth_table/*.npy, large); includes synth_table/HEADER.json.
date '+%F %T %z' >&2
cd /home/thsxw/cl131/cl966_d2/rehearsal_a || exit 3
cat driver.rc >&2
LIST=$(find . -type f ! -path './synth_table/*.npy' | sort)
sha256sum $LIST >&2
du -sh synth_table >&2
tar --sort=name -cf - $LIST | base64 -w0
echo
date '+%F %T %z' >&2
