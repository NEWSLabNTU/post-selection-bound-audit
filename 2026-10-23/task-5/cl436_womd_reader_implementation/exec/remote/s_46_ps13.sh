for p in $(pgrep -u thsxw -f "standin.harness --root /home/thsxw/cl436_womd_reader/harness_13|womdr.entry.*harness_13"); do grep -E "^State" /proc/$p/status | tr '\n' ' '; ps -o etime=,pcpu=,rss= -p $p | tr '\n' ' '; head -1 /proc/$p/io; tr '\0' ' ' < /proc/$p/cmdline | cut -c60-200; echo; done
cat /proc/pressure/io | head -1
