N=/home/thsxw/cl131/cl254_trainbias
cat $N/pack/pack.rc; cat $N/pack/pack.stdout
sha256sum $N/pack/pack200.h5
echo "=== B64 PACK"
base64 -w0 $N/pack/pack200.h5; echo
echo "=== END"
