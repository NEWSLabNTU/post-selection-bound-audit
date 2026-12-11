# CL536 section 2 item 4: what each by-command-line count of the package really counts on 142, right now.  Read-only (note 02 A.1).
# For each pattern: all matches, and "roots" (matches whose parent is not itself a match).  Our account only; 20 samples, 0.5 s apart.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "NOW $(date -Iseconds)"
T=/tmp3/thsxw_wf
echo "running_markers [$(ls $T/repack/markers | grep '[.]running$' | tr '\n' ' ')]"
echo "ok_markers $(ls $T/repack/markers | grep -c '[.]ok$') verified_markers $(ls $T/xfer/markers | grep -c '[.]verified$')"

census() {  # tag, pattern
  local pids p pp all=0 roots=0 detail=
  pids=$(pgrep -u thsxw -f "$2")
  for p in $pids; do
    all=$((all + 1))
    pp=$(awk '{print $4}' "/proc/$p/stat" 2>/dev/null)
    case " $(echo $pids) " in
      *" $pp "*) detail="$detail $p<$pp" ;;
      *) roots=$((roots + 1)); detail="$detail $p" ;;
    esac
  done
  echo "COUNT $1 all=$all roots=$roots pids=[$detail]"
}

for i in {1..20}; do
  echo "SAMPLE $i"
  census formal_daemon '[f]ormal_daemon[^ ]*[.]py'
  census v4_1_watcher '[t]ools/formal_daemon_v3_1[.]py'
  census make_frozen '[m]ake_frozen[^ ]*[.]py'
  census make_config '[m]ake_config[^ ]*[.]py'
  census preconditions '[l]aunch_preconditions[^ ]*[.]py'
  census entry_launcher '[e]ntry_launcher[.]py'
  census train_entry '[t]rain_entry[.]py'
  census repack_daemon '[r]epack_daemon[.]sh'
  census pilot2 '[p]ilot2/code/run_dual[.]sh'
  census pilot_wf2 '[p]ilot_wf2[.]py'
  census xfer_dd '[o]f=/tmp3/thsxw_wf/data/'
  census xfer_manifest '[m]anifest142[.]py'
  sleep 0.5
done
echo "### our process table"
ps -u thsxw -o pid,ppid,stat,etimes,args -ww | cut -c1-260
echo "END_CENSUS"
