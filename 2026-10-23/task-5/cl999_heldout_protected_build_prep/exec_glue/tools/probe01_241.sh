# CL999A probe 01 (read-only): resources, the CL965 stage-1 retry rehearsal tree, its code digests.
nvidia-smi
free -g
df -h /home /mnt/evo
E=/home/thsxw/cl131/cl965_apply_entry
R=$E/stage1_r2_retry
echo '== task root'; ls -la "$E"
echo '== retry root'; ls -la "$R"
echo '== retry code'; ls -la "$R/code"; (cd "$R/code" && sha256sum -- *.py)
echo '== retry input'; ls -la "$R/input"
echo '== retry private (top)'; ls -la "$R/private"
echo '== retry one_recording_per_day (top)'; ls -la "$R/private/one_recording_per_day" 2>&1
echo '== status files'; for f in R2_RC R2_PASS R2_START_UTC R2_END_UTC R3_COMPLETE_UTC; do printf '%s: ' "$f"; cat "$R/$f"; done
echo '== fit dir (top)'; ls -la "$E/cl449_v5_frozen"
echo '== fit frozen (top)'; ls -la "$E/cl449_v5_frozen/frozen"
echo '== rehearsal destination'; ls -la /home/thsxw/cl999_glue_rehearsal 2>&1
echo '== tools'; command -v strace; /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -V; uname -r
