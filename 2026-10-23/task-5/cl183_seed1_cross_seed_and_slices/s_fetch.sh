N=/home/thsxw/cl131/cl183_seed1
cd $N || exit 3
ls -la slices/* table_real 1>&2; du -sh cl168 cl172 cl176 jdiff 1>&2
(cd slices/s20261006_slice && sha256sum *) 1>&2; (cd slices/s20261006_repeat && sha256sum *) 1>&2; (cd table_real && sha256sum *) 1>&2
tar -cf - stage.rc run.sh driver.time driver.stdout driver.stderr SHA256SUMS_CL183_STAGE.txt manifest.sha256 logs cl168/out cl172/s1_r1 cl172/s1_r2/RUN_CHECKS_s1.json jdiff cl176/out slices/s20261006_slice/HEADER.json slices/s20261006_repeat/HEADER.json table_real/HEADER.json | gzip -c | base64 -w0
echo
