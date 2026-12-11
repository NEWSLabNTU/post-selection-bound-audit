# CL966 supplement 02: fetch all b_real outputs, b_real.nohup and b_pre (base64 tar on stdout, SHA list on stderr).
date '+%F %T %z' >&2
cd /home/thsxw/cl131/cl966_d2 || exit 3
LIST=$( { find b_real b_pre -type f; echo b_real.nohup; } | sort)
sha256sum $LIST >&2
tar --sort=name -cf - $LIST | base64 -w0
echo
date '+%F %T %z' >&2
