nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL477 step 2 (+ step 3): deploy the three wave-2 files (proposed 6918ead2 / d6fb7357 / c43347ad; SHAs recomputed here),
# stage.sh kept at 0e88a38b, new manifest manifest_w2; write work/DEVIATION_WAVE2.md.  Each file is replaced by rename.
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; W=$T/work; S=$W/status; N=$T/ctl/w2_notes
date -Ins
ps -o pid,args -u thsxw --no-headers | grep -E "cl308_(cpu|gpu)|chain.sh" | grep -v grep && { echo "STOP: a cl308 process is running"; exit 3; }
[ -f "$W/ARCHIVE_WAVE1.json" ] || { echo "STOP: archive step not done"; exit 3; }
( cd "$C" && sha256sum -c --quiet "$T/ctl/manifest_w1r7.sha256" && echo code_is_w1r7 ) || { echo "STOP: deployed code is not w1r7"; exit 3; }
mkdir "$N" || { echo "STOP: notes dir exists"; exit 3; }
echo "__COMMON_B64__" | base64 -d > "$N/cl308_common.py"
echo "__CONFIG_B64__" | base64 -d > "$N/cl308_config.json"
echo "__SANDBOX_B64__" | base64 -d > "$N/sandbox.sh"
echo "__DEV_B64__" | base64 -d > "$N/DEVIATION_WAVE2.md"
cat > "$N/expect.sha256" <<'EXP'
6918ead2ad4d660dbf98a088920711b938700fada36f1febb58abf168ff8eed7  cl308_common.py
d6fb735716872cca6d8cc2e23060c9f8141e5a8bf448a6ba28bea390d8a125b0  cl308_config.json
c43347ad8372d869ccc31b6d26dc2148480dcd8b0fe6ba69c681a0769aaf993f  sandbox.sh
EXP
( cd "$N" && sha256sum -c expect.sha256 ) || { echo "STOP: wave-2 files differ from the proposed SHAs"; exit 3; }
for f in cl308_common.py cl308_config.json sandbox.sh; do diff -u "$W/gates_wave1/code_wave1/$f" "$N/$f" > "$N/$f.diff"; done
sha256sum "$N"/*.diff
chmod u+w "$C"
for f in cl308_common.py cl308_config.json sandbox.sh; do
  cp "$N/$f" "$C/.$f.new"; chmod 444 "$C/.$f.new"; [ "$f" = sandbox.sh ] && chmod 555 "$C/.$f.new"; mv -f "$C/.$f.new" "$C/$f"
done
chmod a-w "$C"
cat > "$T/ctl/manifest_w2.sha256" <<'MAN'
__MANIFEST__
MAN
( cd "$C" && sha256sum -c --quiet "$T/ctl/manifest_w2.sha256" && echo code_is_w2 ) || { echo "STOP: deployed code check failed"; exit 3; }
( cd "$C" && find . -type f | sed 's|^\./||' | sort ) | grep -vxF -f <(awk '{print $2}' "$T/ctl/manifest_w2.sha256") | grep -v __pycache__ || echo "no extra files"
ls -l "$C/sandbox.sh" "$C/cl308_common.py" "$C/cl308_config.json" "$C/stage.sh"
sha256sum "$T/ctl/manifest_w2.sha256" "$C/stage.sh"
cp "$N/DEVIATION_WAVE2.md" "$W/DEVIATION_WAVE2.md"; chmod 444 "$W/DEVIATION_WAVE2.md"; sha256sum "$W/DEVIATION_WAVE2.md"
echo "$(date -Ins) CL477 step 2: wave-2 code deployed (common 6918ead2, config d6fb7357, sandbox c43347ad; stage.sh 0e88a38b kept); manifest_w2; DEVIATION_WAVE2.md" >> $S/stages.log
date -Ins
echo === end
