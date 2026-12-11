G=/home/thsxw/cl131/formal_s20261008/gate
cd $G || exit 3
sha256sum A1_REHEARSAL.json GATE_RESULT.json unlock_minimum_usability_gate.json a1.time a2.time 1>&2
tar -cf - A1_REHEARSAL.json GATE_RESULT.json unlock_minimum_usability_gate.json a1.time a2.time | base64 -w0
echo
