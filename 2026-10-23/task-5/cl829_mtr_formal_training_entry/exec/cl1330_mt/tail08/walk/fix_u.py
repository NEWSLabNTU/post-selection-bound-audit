from fix_q import edit,W
if __name__=='__main__':
    # In the seconds between the delivery and the first log line the original collector itself ends with an error; the intake refuses and one collects again.
    edit(W/'intake_walk2.py',("line(s+' delivered, not begun',r['state']=='WAITING',r=r)","line(s+' delivered, not begun: refused, collect again',r['state']=='refused',r=r)"),
      ("p=RUN([BASH,'--noprofile'","for _ in range(3):\n      p=RUN([BASH,'--noprofile'"),
      ("input=input,capture_output=True,env=e);sends.append(sha(input));return p","input=input,capture_output=True,env=e)\n      if p.returncode<256:break   # above: this PC could not start the shell at all (out of memory), nothing ran\n    sends.append(sha(input));return p"))
    print('ok')
