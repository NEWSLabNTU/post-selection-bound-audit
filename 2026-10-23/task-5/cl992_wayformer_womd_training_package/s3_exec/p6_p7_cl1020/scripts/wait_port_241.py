"""Local wait: returns when port 22 of 241 opens twice in a row 20 s apart (prints the time), or at END_ISO. Opens and closes a TCP connection only."""
import datetime as dt, socket, sys, time
end = dt.datetime.fromisoformat(sys.argv[1]); ok = 0
while dt.datetime.now() < end:
    try:
        socket.create_connection(('10.4.42.241', 22), 6).close(); ok += 1
    except OSError:
        ok = 0
    if ok == 2:
        print('OPEN', dt.datetime.now().isoformat(timespec='seconds')); sys.exit(0)
    time.sleep(20 if ok else 60)
print('STILL CLOSED', dt.datetime.now().isoformat(timespec='seconds')); sys.exit(3)
