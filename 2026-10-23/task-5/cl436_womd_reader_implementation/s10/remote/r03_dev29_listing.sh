R=/home/thsxw/cl436_womd_reader
echo "== dev_29 files by extension"
find $R/dev_29 -type f | sed 's/.*\.//' | sort | uniq -c
echo "== files in the tar"
tar -tf $R/dev_29/code.tar | wc -l
echo "== files under dev_29 that are not tar members"
cd $R/dev_29 && diff <(tar -tf code.tar | sort) <(find . -type f -printf '%P\n' | sort)
echo "== names to be created are free"
for p in dev_32 tests_32 t32 harness_32; do test -e $R/$p && echo "exists $p" || echo "free $p"; done
