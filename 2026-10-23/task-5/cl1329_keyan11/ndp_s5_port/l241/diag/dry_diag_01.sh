# Diagnostic for the p01 dry runs that printed nothing at 21:08 (research 11, 2026-12-22).  Starts no lane; the dry
# runs write nothing under the p01 root; their outputs and this diagnostic's files go to the p00 root (diag/).
# 1 descriptors and thread variables a background job inherits when started like the 21:08 dry runs;
# 2 dry run of lane A started as at 21:08, synchronous, with its exit code;
# 3 the same dry run through diag/dryx.py, which reports the exception, threads and descriptors;
# 4 the same dry run with the environment outer5.py gives its child (filtered variables, one thread each).
set -u
umask 077
R=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
P00=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p00
D=$P00/diag
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
PKG=4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
GSHA=$(sha256sum "$R/grant5.json" | awk '{print $1}')
echo "GRANT $GSHA"
if [ -e "$D" ]; then echo "STOP diag exists"; exit 3; fi
mkdir -m 700 "$D"
printf '%s' 'IiIiRGlhZ25vc3RpYyBmb3IgdGhlIHAwMSBkcnkgcnVuIG9uIDI0MSAocmVzZWFyY2ggMTEsIDIwMjYtMTItMjIpLiAgT3V0c2lkZSB0aGUgcGFja2FnZS4KICBweXRob24gLUkgLUIgZHJ5eC5weSA8cm9vdD4gPGdyYW50NSBzaGEyNTY+IDxwYWNrYWdlIHNoYTI1Nj4gPGxhbmU+ClJ1bnMgZW50cnk1LnJ1biguLi4sIGRyeT1UcnVlKSBmcm9tIDxyb290Pi9jb2RlIHVuY2hhbmdlZC4gIEJlZm9yZSB0aGUgY2FsbCBpdCBrZWVwcyBhIGR1cGxpY2F0ZSBvZiB0aGUgb3JpZ2luYWwKc3RkZXJyIChhIHBpcGUgaW4gdGhlIGRpYWdub3N0aWMgY2FsbCwgd2hpY2ggdGhlIGVudHJ5J3MgaGFuZGxlIGNoZWNrIGFsbG93cyk7IGlmIHRoZSBkcnkgcnVuIHJhaXNlcywgaXQgd3JpdGVzIHRoZXJlCnRoZSB0cmFjZWJhY2ssIHRoZSBudW1iZXIgb2YgdGhyZWFkcyBhbmQgdGhlaXIgbmFtZXMsIHRoZSBvcGVuIGRlc2NyaXB0b3JzIHdpdGggdGhlaXIgdHlwZXMsIGFuZCB0aGUgdGhyZWFkCnZhcmlhYmxlcyBvZiB0aGUgZW52aXJvbm1lbnQuICBBZG1pbmlzdHJhdGl2ZSB2YWx1ZXMgb25seTsgdGhlIGRyeSBydW4gcmVhZHMgbm8gaW5wdXQgYW5kIHdyaXRlcyBub3RoaW5nLiIiIgppbXBvcnQgb3MsIHN0YXQsIHN5cywgdHJhY2ViYWNrCgpyb290LCBnLCBwLCBsYW5lID0gc3lzLmFyZ3ZbMTo1XQpzeXMucGF0aFs6MF0gPSBbb3MucGF0aC5qb2luKHJvb3QsICdjb2RlJyldCmVyciA9IG9zLmR1cCgyKQoKCmRlZiBzYXkodGV4dCk6CiAgICBvcy53cml0ZShlcnIsICh0ZXh0ICsgJ1xuJykuZW5jb2RlKCd1dGYtOCcsICdyZXBsYWNlJykpCgoKdHJ5OgogICAgaW1wb3J0IGVudHJ5NQogICAgcmMgPSBlbnRyeTUucnVuKHJvb3QsIGcsIHAsIGxhbmUsIGRyeT1UcnVlKQpleGNlcHQgQmFzZUV4Y2VwdGlvbjoKICAgIHNheSh0cmFjZWJhY2suZm9ybWF0X2V4YygpKQogICAgcmMgPSA5OQogICAgdGFza3MgPSBvcy5saXN0ZGlyKCcvcHJvYy9zZWxmL3Rhc2snKQogICAgbmFtZXMgPSBbXQogICAgZm9yIHQgaW4gdGFza3M6CiAgICAgICAgdHJ5OgogICAgICAgICAgICB3aXRoIG9wZW4oJy9wcm9jL3NlbGYvdGFzay8lcy9jb21tJyAlIHQpIGFzIGY6CiAgICAgICAgICAgICAgICBuYW1lcy5hcHBlbmQoZi5yZWFkKCkuc3RyaXAoKSkKICAgICAgICBleGNlcHQgT1NFcnJvciBhcyBleGM6CiAgICAgICAgICAgIG5hbWVzLmFwcGVuZCh0eXBlKGV4YykuX19uYW1lX18pCiAgICBzYXkoJ1RIUkVBRFMgJWQgJXMnICUgKGxlbih0YXNrcyksIHNvcnRlZChuYW1lcykpKQogICAgZm9yIG4gaW4gc29ydGVkKG9zLmxpc3RkaXIoJy9wcm9jL3NlbGYvZmQnKSwga2V5PWludCk6CiAgICAgICAgdHJ5OgogICAgICAgICAgICBzdCA9IG9zLmZzdGF0KGludChuKSkKICAgICAgICAgICAga2luZCA9IFtrIGZvciBrLCBmIGluICgoJ1JFRycsIHN0YXQuU19JU1JFRyksICgnQ0hSJywgc3RhdC5TX0lTQ0hSKSwgKCdGSUZPJywgc3RhdC5TX0lTRklGTyksCiAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgKCdTT0NLJywgc3RhdC5TX0lTU09DSyksICgnRElSJywgc3RhdC5TX0lTRElSKSkgaWYgZihzdC5zdF9tb2RlKV0KICAgICAgICAgICAgc2F5KCdGRCAlcyAlcyAlcycgJSAobiwga2luZCBvciBbJ09USEVSOiVvJyAlIHN0LnN0X21vZGVdLCBvcy5yZWFkbGluaygnL3Byb2Mvc2VsZi9mZC8nICsgbikpKQogICAgICAgIGV4Y2VwdCBPU0Vycm9yIGFzIGV4YzoKICAgICAgICAgICAgc2F5KCdGRCAlcyAlcycgJSAobiwgdHlwZShleGMpLl9fbmFtZV9fKSkKICAgIHNheSgnRU5WICcgKyAnICcuam9pbignJXM9JXMnICUgKGssIG9zLmVudmlyb25ba10pIGZvciBrIGluIHNvcnRlZChvcy5lbnZpcm9uKQogICAgICAgICAgICAgICAgICAgICAgICAgIGlmIGsuZW5kc3dpdGgoJ19USFJFQURTJykgb3Igay5zdGFydHN3aXRoKCgnT01QXycsICdNS0xfJywgJ09QRU5CTEFTXycsICdDVURBXycpKSkpCiAgICB0cnk6CiAgICAgICAgaW1wb3J0IHRvcmNoCiAgICAgICAgc2F5KCdUT1JDSCB0aHJlYWRzPSVkIGludGVyb3A9JWQgY3VkYV9pbml0PSVzJyAlICh0b3JjaC5nZXRfbnVtX3RocmVhZHMoKSwgdG9yY2guZ2V0X251bV9pbnRlcm9wX3RocmVhZHMoKSwKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICB0b3JjaC5jdWRhLmlzX2luaXRpYWxpemVkKCkpKQogICAgZXhjZXB0IEJhc2VFeGNlcHRpb24gYXMgZXhjOgogICAgICAgIHNheSgnVE9SQ0ggJyArIHR5cGUoZXhjKS5fX25hbWVfXykKICAgIHNheSgnQUZGSU5JVFkgJXMnICUgc29ydGVkKG9zLnNjaGVkX2dldGFmZmluaXR5KDApKSkKc2F5KCdEUllYX1JDICVzJyAlIHJjKQo=' | base64 -d > "$D/dryx.py"
echo "DRYX $(sha256sum "$D/dryx.py" | awk '{print $1}')"
cd "$R" || exit 5
echo "STEP 1 inherited"
env CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c3 ls -l /proc/self/fd > "$D/fd_bg.txt" 2>&1 < /dev/null &
wait
cat "$D/fd_bg.txt"
env | grep -E '^(OMP|MKL|OPENBLAS|NUMEXPR|VECLIB)_' || echo "NO_THREAD_VARS"
echo "STEP 2 plain dry A"
env CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c3 "$PY" -I -B "$R/code/entry5.py" "$R" "$GSHA" "$PKG" A --dry > "$D/dryA_plain.txt" 2> "$D/dryA_plain.err" < /dev/null
echo "PLAIN_RC $?"
cat "$D/dryA_plain.txt"; tail -c 2000 "$D/dryA_plain.err"
echo "STEP 3 dryx A"
env CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c3 "$PY" -I -B "$D/dryx.py" "$R" "$GSHA" "$PKG" A < /dev/null 2>&1 | cat
echo "STEP 4 outer environment dry A"
nice -n 19 ionice -c3 env -i PATH="$PATH" HOME="$HOME" USER="$USER" ${LANG+LANG="$LANG"} ${LC_ALL+LC_ALL="$LC_ALL"} \
  CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  "$PY" -I -B "$R/code/entry5.py" "$R" "$GSHA" "$PKG" A --dry > "$D/dryA_outerenv.txt" 2> "$D/dryA_outerenv.err" < /dev/null
echo "OUTERENV_RC $?"
cat "$D/dryA_outerenv.txt"; tail -c 2000 "$D/dryA_outerenv.err"
echo "STEP listing"
ls -A "$R/admin" "$R/restricted" "$R/restricted/packets"
pgrep -af "cl1330_ndp_s5_E9-S5-125705-p01" || echo "NO_PROCESS"
date '+DATE %F %T %z'
