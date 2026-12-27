N-1 precondition, no database reads. Locate 06 exit/log names by locate06.sh 407e633b2a9b29182f9f47a294b760a57c3540f5628daa30cb2f2a2c7fc60a26 (#7365). 07 location per RELEASE_NDP07 and CL1070 preflight.
terminal.sh 326cbf8f3b3b06fa7062d5fc468f23706feba61a0e1059dcdcb4b357cd459306
Expect exit zero with matching PASS record and post-readback marker per RUN_NDP06/07 and readback_ledger.py. Accept each complete triple, reject changed exit code alone.
