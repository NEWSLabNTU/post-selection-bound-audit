N=/home/thsxw/cl131/cl298_womd_port; G=$N/v2stub_guard
cd $N
L="v2stub_guard/COVERAGE_ALL.json v2stub_guard/trace_guards.json v2stub_guard/guards.stderr v2stub_guard/guards.stdout v2stub_guard/guards.rc v2stub_guard/cover.rc v2stub_guard/cover.stderr v2stub_guard/guards.started v2stub_guard/guards.done v2stub_guard/run.sh v2/tests.out v2/tests.rc"
sha256sum $L 1>&2
ls v2stub_guard/guards 1>&2
tar -czf - $L | base64 -w0
echo
