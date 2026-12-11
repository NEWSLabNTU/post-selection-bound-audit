# CL534 section 2: the one approved read-only query.  Only prints: no file is written, no signal is sent, nothing stays running.
nvidia-smi
P='[f]ormal_daemon[^ ]*[.]py'
show() {  # runs "$@": its stdout as it is, then its rc, then its stderr
  local err rc
  echo "FORM $*"
  echo "STDOUT_BEGIN"
  { err=$("$@" 2>&1 1>&3 3>&-); rc=$?; } 3>&1
  echo "STDOUT_END"
  echo "RC $rc"
  echo "STDERR [$err]"
}
echo "### 2 version"
show pgrep --version
echo "### 3 four forms"
show pgrep -u thsxw -fc "$P"
show pgrep -u thsxw -f -c "$P"
show pgrep -u thsxw -f "$P"
show pgrep -f -a "$P"
echo "### 4 our processes whose command line has formal_daemon"
ps -u thsxw -o pid=,ppid=,args= -ww | grep '[f]ormal_daemon'
echo "PS_END"
echo "### 5 /tmp3"
findmnt /tmp3
ls -ld /tmp3
echo "END_QUERY"
