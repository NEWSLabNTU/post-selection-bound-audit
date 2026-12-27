"""Anonymous pipes with a single owner parent. Title and status never include the answer."""
from pathlib import Path
import re,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from transfer_zero import local_console
def say(label):
    sys.stdout.buffer.write(label+b'\n')
    sys.stdout.buffer.flush()
def require(ok):
    if not ok:raise ValueError()
class Screen:
    def __init__(self,session,emit,receive,paint):
        self.session=session
        self.emit=emit
        self.receive=receive
        self.paint=paint
        self.state='hidden'
    def ready(self):
        require(self.state=='hidden' and self.session())
        self.state='armed'
        self.emit(b'READY')
    def mask(self,signal):
        require(self.state=='armed' and signal==b'MASK\n' and self.session())
        self.state='masked'
        self.emit(b'MASKED')
    def click(self):
        require(self.state=='masked' and self.session())
        self.state='requested'
        self.emit(b'REVEAL')
        row=self.receive()
        try:
            require(self.session() and len(row)<=200 and
                    re.fullmatch(rb'diff=[0-9e.,NA+\-]+ A95=[0-9e.,NA+\-]+',row))
            self.paint(row.decode('ascii'))
        finally:row[:]=bytes(len(row))
        self.state='shown'
        self.emit(b'DRAWN')
    def close(self):
        self.state='closed'
        self.paint('')
        self.emit(b'CLOSED')
def actual():
    require(sys.argv[1:]==['--owner-display'] and not sys.stdin.isatty() and
            not sys.stdout.isatty() and local_console())
    import tkinter as tk
    root=tk.Tk()
    root.withdraw()
    root.title('仅交负责人本人')
    root.resizable(False,False)
    tk.Label(root,text='DenseTNT 全部窗 S 减借菜单（mm）',font=('Microsoft YaHei UI',14),
             padx=30,pady=12).pack()
    line=tk.Label(root,text='请确认只有本人可见，再点显示。',font=('Consolas',12),padx=25,pady=12)
    line.pack()
    def paint(data):line.configure(text=data)
    def receive():
        buf=bytearray(201)
        n=sys.stdin.buffer.readinto(buf)
        require(0<n<201)
        del buf[n:]
        return buf
    screen=Screen(local_console,say,receive,paint)
    def close(*args):
        try:screen.close()
        finally:root.destroy()
    def reveal():
        button.configure(state='disabled')
        try:screen.click()
        except BaseException:root.destroy()
    button=tk.Button(root,text='显示',command=reveal,width=12)
    button.pack(pady=12)
    root.protocol('WM_DELETE_WINDOW',close)
    root.bind('<Escape>',close)
    root.bind_all('<Control-c>',lambda event:'break')
    root.bind_all('<<Copy>>',lambda event:'break')
    root.update_idletasks()
    # This is a hidden window until the parent's administrative retrieval has finished.
    screen.ready()
    cmd=sys.stdin.buffer.readline(6)
    if not cmd:
        root.destroy()
        return
    screen.mask(cmd)
    root.deiconify()
    root.lift()
    root.mainloop()
    require(screen.state=='closed')
if __name__=='__main__':
    try:actual()
    except BaseException:sys.exit(24)
