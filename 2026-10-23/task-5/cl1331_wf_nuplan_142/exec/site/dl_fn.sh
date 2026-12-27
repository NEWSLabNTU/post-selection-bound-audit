size() { find "$1" -type f -printf '%s\n' 2>/dev/null | awk '{s+=$1;n++} END{printf "%d files %.0f bytes",n,s}'; }
export -f size
