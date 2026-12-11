set -u
R=/home/thsxw/cl436_womd_reader
cd $R || exit 3
LIST="$(ls t32.log t32/DONE t32/STOP t32/harness.time harness_32/STANDIN_EVIDENCE.json 2>/dev/null; ls t32/out/*.txt t32/runs/*/RUN.json t32/runs/*/config.json t32/runs/*/count_*.json 2>/dev/null)"
echo "== FILE_SHA_BEGIN"
sha256sum $LIST
echo "== FILE_SHA_END"
echo "== SCRIPTS_AFTER_BEGIN"
(cd $R/tests_32 && sha256sum *)
echo "== SCRIPTS_AFTER_END"
echo "== B64_BEGIN"
tar -cf - $LIST | gzip -n | base64 -w0
echo
echo "== B64_END"
