R=/home/thsxw/cl436_womd_reader; S=$R/s07
cat $S/run.log; echo ---; head -12 $S/run.sh; echo ---; pgrep -u thsxw -af 's07|run_s07' | cut -c1-160
