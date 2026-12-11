N=/mnt/disk1/thsxw/cl254_trainbias
sha256sum $N/inventory/INVENTORY.json; cat $N/inventory.time | grep -E "Elapsed|Maximum resident"
echo "=== B64 INVENTORY"; gzip -n -c $N/inventory/INVENTORY.json | base64 -w0; echo
echo "=== END"
du -sh $N; df -h /mnt/disk1 | tail -n 1
