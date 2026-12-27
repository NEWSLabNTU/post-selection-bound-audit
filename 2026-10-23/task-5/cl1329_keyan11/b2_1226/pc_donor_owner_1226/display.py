"""Only for a separately approved, attended private desktop. No console or file output."""
import sys
def display():
    import tkinter as tk
    root=tk.Tk()
    root.withdraw()
    root.title('Owner only')
    label=tk.Label(root,text='Private display ready',font=('Consolas',14),padx=24,pady=18)
    label.pack()
    if sys.argv[1:]==['--ready']:
        root.destroy()
        return 0
    if sys.argv[1:]!=['--show-once']:
        return 2
    row=sys.stdin.buffer.read(201)
    if not row.startswith(b'diff=') or b' A95=' not in row or not 0<len(row)<=200:
        return 2
    # Do not allow a clipboard shortcut or show the row in the window title.
    label.config(text=row.decode('ascii'))
    root.bind_all('<Control-c>',lambda ev:'break')
    root.bind_all('<Escape>',lambda ev:root.destroy())
    root.after(45000,root.destroy)
    root.deiconify()
    root.mainloop()
    return 0
if __name__=='__main__':
    try:
        rc=display()
    except BaseException:
        rc=2
    sys.exit(rc)
