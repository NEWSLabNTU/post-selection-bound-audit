"""CL580 section 4: does the mechanism that wakes this session fire when a background process ends with an uncaught exception (exit 1),
as alarm v3.1 would on an OSError while reading its log?  This script prints one line, then raises, so Python prints a traceback and exits 1.
It is run as a background task exactly as the alarms are run; the notification that arrives (or not) is the answer.  It writes nothing."""
import datetime

print('EXIT_WAKE_PROBE start %s' % datetime.datetime.now().astimezone().isoformat(timespec='seconds'), flush=True)
raise OSError('stand-in for a read error of the watch log (CL580 section 4)')
