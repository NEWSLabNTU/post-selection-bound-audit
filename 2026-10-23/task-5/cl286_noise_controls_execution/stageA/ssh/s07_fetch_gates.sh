W=/home/thsxw/cl131/cl286_noise_controls_execution; D=/mnt/evo/thsxw/cl286_noise_controls_execution
date -Iseconds
cd $W && sha256sum gates/*.json gates/stage.rc logs/*.log run_gates.sh 1>&2
find $W -type f | sort | xargs sha256sum | sed "s#$W/##" 1>&2
echo "--- k_test files: $(find $D/k_test -type f | wc -l)" 1>&2
df -B1 /mnt/evo/thsxw | tail -1 1>&2
cd $W && tar cf - gates/*.json gates/stage.rc logs/*.log | base64 -w0
