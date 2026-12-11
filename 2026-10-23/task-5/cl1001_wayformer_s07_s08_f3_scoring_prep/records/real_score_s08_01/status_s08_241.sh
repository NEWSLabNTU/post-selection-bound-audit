set -u
date "+NOW %F %T"
pgrep -u thsxw -af "driver.sh|scoring_entries.py score|check_disposition" | grep -v pgrep || echo "NO_SCORING_PROCESS"
cat /home/thsxw/cl812_s08_rehearsal_01/real_score_08_01/SCORE.log 2>/dev/null
ls -la --time-style=full-iso /home/thsxw/cl812_s08_rehearsal_01/real_score_08_01 /home/thsxw/cl812_s08_rehearsal_01/real_score_08_01/primary 2>&1 | head -40
tail -c 600 /home/thsxw/cl812_s08_rehearsal_01/real_score_08_01/ACCESS_LOG.md
echo STATUS_END
