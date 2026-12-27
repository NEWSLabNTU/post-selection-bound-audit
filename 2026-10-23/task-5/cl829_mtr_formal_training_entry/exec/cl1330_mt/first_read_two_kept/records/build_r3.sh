# The files of the delivery that follow from the program, made once. Run from cl1330_mt: build_r3.sh <folder for them: first_read_two_kept, or a trial folder with records in it>
set -e
P="C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe -B -X utf8"; W=first_read_two_kept; O=$1
LIST=43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533
export MSYS_NO_PATHCONV=1
$P $W/records/manifest_digest.py $W | tee /dev/stderr | grep -q "$LIST"
set -C                                                   # an existing file is never written over
$P $W/records/compare_programs.py first_read_s_donor/code $W/code 33a89aafad01e8435ae91177e37cb0511d766ed9995edfe2e9c5d9697ed2f497 $LIST > $O/records/PROGRAMS_OLD_NEW_20261225_r3.txt
(echo 'Where the lines of the version delivered on 2026-12-25 13:24 (first_read_s_donor/code) stand in the program of this delivery (first_read_two_kept/code): first line - last line, shift. Lines not in a range were changed. Made by records/shift.py.'; $P $W/records/shift.py first_read_s_donor/code $W/code) > $O/records/LINES_OLD_NEW_20261225.txt
$P $W/make_candidate45.py first_read_final/RELEASE_CANDIDATE_MTR_WOMD_20261224.json e48c8e657875786fce57af34934bfaa6a355b3fb7a4cee74a825c8c1a4c3fc7f first_read_final/dress/receipts_4/RELEASE.json \
  /home/thsxw/mtr_womd_first_read_5/code $O/RELEASE_CANDIDATE_MTR_WOMD_20261225_r3.json $O/PROGRAMS_MTR_WOMD_20261225_r3.json $O/records/OPEN_FIELDS_20261225_r3.txt > $O/records/CANDIDATE_20261225_r3.txt
$P $W/records/test_lock46.py $O/RELEASE_CANDIDATE_MTR_WOMD_20261225_r3.json > $O/records/LOCK46_TRY_20261225.txt
tail -n 4 $O/records/CANDIDATE_20261225_r3.txt | cut -c1-220; tail -n 1 $O/records/LOCK46_TRY_20261225.txt; ls $W/code | grep -c pycache || true
sha256sum $O/*_r3.json $O/records/*20261225_r3.txt $O/records/LINES_OLD_NEW_20261225.txt $O/records/LOCK46_TRY_20261225.txt
