# CL715 s06: fetch the A outputs and self-test outputs (read-only): SHA list on stderr, a base64 tar on stdout.
D=/home/thsxw/cl131/cl715_batch_shape
cd $D
sha256sum out/a.rc out/a_s*.json out/a_s*.time out/a_s*.log out/a_wrapper.log out/selftest_*.json out/counts.json out/first50.txt run_a.sh 1>&2
tar --sort=name -cf - out/a.rc out/a_s*.json out/a_s*.time out/a_s*.log out/a_wrapper.log out/selftest_*.json out/counts.json out/first50.txt run_a.sh | base64 -w0
echo
