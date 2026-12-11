set -eu
umask 077
# CL999A supplement 04 s4_00: read-only probe (W, the two protected-build files, references.json, approval
# copies, cache and ledger header fields); one write: W/probe_supp04/tools/header_fields_01.py.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
avail=$(df -Pk /home | tail -1 | awk '{print $4}'); test "$avail" -gt 10485760
W=/home/thsxw/cl999_ho7b_decision
R=/home/thsxw/cl999_heldout_build
S=/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry
FIT=/home/thsxw/cl131/cl965_apply_entry/cl449_v5_frozen
FINAL=/home/thsxw/cl131/policy_real_cl231/runs/own/final
echo "== W"; ls -la "$W" | awk 'NR>1{print $1, $3, $5, $9}'
for d in code_r3 probe_supp04 inputs/handoffs; do if test -e "$W/$d"; then echo "EXISTS: $d"; else echo "absent: $d"; fi; done
echo "== W/inputs"; ls -la "$W/inputs" | awk 'NR>1{print $1, $5, $9}'
echo "== W/approval"; ls -la "$W/approval" | awk 'NR>1{print $1, $5, $9}'; (cd "$W/approval" && sha256sum -- *)
echo "== source files (stat, digest)"
for f in "$R/safe/safe_keys.json" "$R/receipt/build_receipt_cl999b.json" "$S/input/references.json"; do stat -c "%a %U %s %n" "$f"; sha256sum -- "$f"; done
echo "== reference asset dir"; ls -la "$FINAL" | awk 'NR>1{print $1, $5, $9}'
mkdir "$W/probe_supp04" "$W/probe_supp04/tools"
base64 -d > '/home/thsxw/cl999_ho7b_decision/probe_supp04/tools/header_fields_01.py' <<'PAYLOAD'
IiIiQ0w5OTlBIHN1cHBsZW1lbnQgMDQsIHJlYWQtb25seSBvbiAyNDE6IHRoZSBsb2FkZXItc3BlYyBmaWVsZHMgb2YgdGhlIENMOTk5RCBjYWNoZSBhbmQgbGVkZ2VyIGhlYWRlcnMuCgpSZWFkcyBvbmx5IFcvY2FjaGUvSEVBREVSLmpzb24gYW5kIFcvbGVkZ2VyX3M8c3lzdGVtPi9IRUFERVIuanNvbiAobmV2ZXIgV0lORE9XUy5qc29ubCwgTEVER0VSLmpzb25sIG9yIGFueSBzaGFyZCkKYW5kIHRoZSBmcm96ZW4gY2wxMzEgcGFja2FnZSAoZm9yIGl0cyBzaGEyNTZfanNvbiBhbmQgdG9vbHNfc2hhMjU2KS4gUHJpbnRzIHNlbGVjdGVkIGZpZWxkcyBvbmx5OiBzcGxpdCwgc3RvcmUsCnZlcnNpb24sIGJhdGNoIHNpemUsIHRvb2wgZGlnZXN0cywgY2FjaGUtaGVhZGVyIGJpbmRpbmdzIGFuZCB0aGUgY2hlY2twb2ludCBpZGVudGl0eSAoZmlsZSBkaWdlc3QgYW5kIGJhc2UgbmFtZSkuCnVzYWdlOiBweXRob24gLUkgLUIgaGVhZGVyX2ZpZWxkc18wMS5weSBXIEZJVAoiIiIKaW1wb3J0IGhhc2hsaWIKaW1wb3J0IGpzb24KaW1wb3J0IG9zCmltcG9ydCBzeXMKClcsIEZJVCA9IHN5cy5hcmd2WzFdLCBzeXMuYXJndlsyXQpzeXMucGF0aC5pbnNlcnQoMCwgb3MucGF0aC5qb2luKEZJVCwgJ2Zyb3plbi9jbDEzMScpKQpmcm9tIGNsMTMxIGltcG9ydCBjb21tb24gICMgbm9xYTogRTQwMiAgKGZyb3plbiB2NSBjb3B5LCByZWFkIG9ubHkpCgoKZGVmIGZpbGVfc2hhKHBhdGgpOgogICAgd2l0aCBvcGVuKHBhdGgsICdyYicpIGFzIGhhbmRsZToKICAgICAgICByZXR1cm4gaGFzaGxpYi5zaGEyNTYoaGFuZGxlLnJlYWQoKSkuaGV4ZGlnZXN0KCkKCgpkZWYgbWFpbigpOgogICAgb3V0ID0geydmcm96ZW5fY2wxMzFfdG9vbHNfc2hhMjU2JzogY29tbW9uLnRvb2xzX3NoYTI1NigpfQogICAgY2FjaGVfaGVhZGVyX3BhdGggPSBvcy5wYXRoLmpvaW4oVywgJ2NhY2hlJywgJ0hFQURFUi5qc29uJykKICAgIGNoZWFkZXIgPSBjb21tb24ubG9hZF9qc29uKGNhY2hlX2hlYWRlcl9wYXRoKQogICAgb3V0WydjYWNoZSddID0geydoZWFkZXJfZmlsZV9zaGEyNTYnOiBmaWxlX3NoYShjYWNoZV9oZWFkZXJfcGF0aCksCiAgICAgICAgICAgICAgICAgICAgJ2hlYWRlcl9jYW5vbmljYWxfc2hhMjU2JzogY29tbW9uLnNoYTI1Nl9qc29uKGNoZWFkZXIpLAogICAgICAgICAgICAgICAgICAgICdzcGxpdCc6IGNoZWFkZXIuZ2V0KCdzcGxpdCcpLCAndG9vbHNfc2hhMjU2JzogY2hlYWRlci5nZXQoJ3Rvb2xzX3NoYTI1NicpLAogICAgICAgICAgICAgICAgICAgICd2ZXJzaW9uJzogY2hlYWRlci5nZXQoJ3ZlcnNpb24nKSwgJ2hlYWRlcl9rZXlzJzogc29ydGVkKGNoZWFkZXIpfQogICAgZm9yIHN5c3RlbSBpbiAoJzIwMjYxMDA2JywgJzIwMjYxMDA3JywgJzIwMjYxMDA4Jyk6CiAgICAgICAgcGF0aCA9IG9zLnBhdGguam9pbihXLCAnbGVkZ2VyX3MnICsgc3lzdGVtLCAnSEVBREVSLmpzb24nKQogICAgICAgIGxoID0gY29tbW9uLmxvYWRfanNvbihwYXRoKQogICAgICAgIG1vZGVsID0gbGguZ2V0KCdtb2RlbCcsIHt9KQogICAgICAgIG91dFsnbGVkZ2VyXycgKyBzeXN0ZW1dID0gewogICAgICAgICAgICAnaGVhZGVyX2ZpbGVfc2hhMjU2JzogZmlsZV9zaGEocGF0aCksICdzcGxpdCc6IGxoLmdldCgnc3BsaXQnKSwgJ3N0b3JlJzogbGguZ2V0KCdzdG9yZScpLAogICAgICAgICAgICAndmVyc2lvbic6IGxoLmdldCgndmVyc2lvbicpLCAnYmF0Y2hfc2l6ZSc6IGxoLmdldCgnYmF0Y2hfc2l6ZScpLCAndG9vbHNfc2hhMjU2JzogbGguZ2V0KCd0b29sc19zaGEyNTYnKSwKICAgICAgICAgICAgJ2NhY2hlX2hlYWRlcl9zaGEyNTYnOiBsaC5nZXQoJ2NhY2hlX2hlYWRlcl9zaGEyNTYnKSwKICAgICAgICAgICAgJ2NoZWNrcG9pbnRfc2hhMjU2JzogbW9kZWwuZ2V0KCdjaGVja3BvaW50X3NoYTI1NicpLAogICAgICAgICAgICAnY2hlY2twb2ludF9maWxlbmFtZSc6IG9zLnBhdGguYmFzZW5hbWUobW9kZWwuZ2V0KCdjaGVja3BvaW50X3BhdGgnLCAnJykpLAogICAgICAgICAgICAnbWF0bXVsX3ByZWNpc2lvbic6IG1vZGVsLmdldCgnbWF0bXVsX3ByZWNpc2lvbicpLCAnZGV0ZXJtaW5pc3RpYyc6IG1vZGVsLmdldCgnZGV0ZXJtaW5pc3RpYycpLAogICAgICAgICAgICAnaGVhZGVyX2tleXMnOiBzb3J0ZWQobGgpLCAnbW9kZWxfa2V5cyc6IHNvcnRlZChtb2RlbCl9CiAgICBwcmludChqc29uLmR1bXBzKG91dCwgaW5kZW50PTEsIHNvcnRfa2V5cz1UcnVlKSkKCgppZiBfX25hbWVfXyA9PSAnX19tYWluX18nOgogICAgbWFpbigpCg==
PAYLOAD
printf '%s  %s\n' 614437897ee6075652ac69b1b8362d0f1045d60c1b40465df0fd23790e58e4be '/home/thsxw/cl999_ho7b_decision/probe_supp04/tools/header_fields_01.py' | sha256sum -c
echo "== header fields"
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B "$W/probe_supp04/tools/header_fields_01.py" "$W" "$FIT"
