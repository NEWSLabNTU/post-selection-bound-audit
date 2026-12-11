R=/home/thsxw/cl436_womd_reader/harness_11
ls -la --time-style=+%H:%M:%S $R/base/run/run/ $R/base/run/seed/ 2>&1 | grep -v "^total"
for p in $(pgrep -u thsxw -f "womdr.entry --config $R"); do grep State /proc/$p/status; tr '\0' ' ' < /proc/$p/cmdline | grep -o "seed [0-9]*\|joint"; cat /proc/$p/io | head -1; done
cat /proc/pressure/io; free -g | head -2
