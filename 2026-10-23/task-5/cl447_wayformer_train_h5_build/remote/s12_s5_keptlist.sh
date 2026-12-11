# CL447 supplement 12: the user decided to keep our test directory; read-only listing and du of it
nvidia-smi
R=/tmp3/thsxw_wf/cl447_b142
date -Iseconds
stat -c '%F %U inode=%i %n' $R
du -sB1 $R; du -sh $R; du -B1 --max-depth=1 $R
cat $R/NOT_FOR_TRAINING.txt
echo "LISTING $(find $R -xdev -printf '%y\t%s\t%b\t%TY-%Tm-%TdT%TH:%TM\t%p\n' | LC_ALL=C sort -t "$(printf '\t')" -k5 | gzip -n | base64 -w0)"
