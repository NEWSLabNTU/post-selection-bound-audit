# Own task directory on 118: unpack the two code trees, verify every file, check the interpreter.
cd /home/thsxw/k11_k6sim
df -B1 --output=avail,target /home | tail -n 1
mkdir runs
for v in A B; do
  tar -xzf tree$v.tar.gz
  (cd tree$v && cut -f1 ../tree$v.manifest.tsv | sha256sum -c --quiet) && echo "tree$v verified $(wc -l < tree$v.manifest.tsv) files"
done
/usr/bin/python3 -I -B check_env.py
grep -E '^(MemAvailable|Shmem):' /proc/meminfo
cat /proc/loadavg
ls -la
