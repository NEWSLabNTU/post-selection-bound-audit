set -u
# CL1017-14: read-only look at the 139 setup job (inputs re-verification + driver r5 CPU smoke) and the seed-07 certificate.
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
date -Iseconds
grep -vE 'UserWarning|IntTensor|warnings.warn' "$N/setup_job.log" | cut -c1-300 | tail -n 60
ls -la "$N" | cut -c1-150
grep -E '^(LEDGER_PROGRESS certificate|READBACK|LEDGER_STAGE)' /var/tmp/thsxw_mtr_womd07_139_20261210/production.log | tail -2
ps -u thsxw -o pid=,etime=,args= | grep -E 'production_s07|run_s07|setup_job|noise_driver|verify_inputs' | grep -v grep | cut -c1-160
echo CL1017_14_READ_SETUP_END
