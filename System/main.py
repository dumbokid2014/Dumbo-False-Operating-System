import tkinter as tk

import sys
sys.dont_write_bytecode = True

def boot(screen: tk.Frame):
    line1 = tk.Label(screen, text='Dumbo Fake Operating System V1.0', bg='black', fg='white')
    line2 = tk.Label(screen, text='Created by @dumbokid2014 on GitHub', bg='black', fg='white')
    line1.place(x=5, y=5)
    line2.place(x=5, y=30)

    def foo():
        line1.destroy()
        line2.destroy()
        return

    def foo2():
        from pathlib import Path

        labelm = tk.Label(screen, text='Select your account to continue.', bg='black', fg='white')
        labelm.place(x=5, y=5)
        users = [ folder.name for folder in Path('Users').iterdir() if (folder.is_dir()) ]

        userframes = []
        for (i, user) in enumerate(users):
            frame = tk.Frame(screen, width=780, height=50, bg='#333333')
            label = tk.Label(frame, text=user, bg='#333333', fg='white')
            frame.place(x=20, y=50*(i+1))
            label.place(x=20, rely=0.5, anchor='w')
            frame.bind('<Enter>', lambda e: ( frame.config(bg='#666666'), label.config(bg='#666666') ))
            frame.bind('<Leave>', lambda e: ( frame.config(bg='#333333'), label.config(bg='#333333') ))
            frame.bind('<Button-1>', lambda e: foo3(userframes, user, labelm) )
            userframes.append(frame)

        return

    def foo3(userframes, user, labelm):
        for frame in userframes:
            frame.destroy()
        labelm.destroy()
        screen.after(3000, lambda: main(screen, user))
        return

    screen.after(5000, foo)
    screen.after(7000, foo2)
    return

def main(screen: tk.Frame, user):
    screen.config(bg='teal')

    taskbar = tk.Frame(screen, width=800, height=40, bg='#b0b0b0')
    taskbar.place(x=0, y=600)

    from System.Programs.run import Window as Run
    from System.Programs.explorer import Window as Explorer
    runbutton = tk.Button(taskbar, text='Run', command=lambda: Run(screen, user))
    runbutton.place(x=10, rely=0.5, width=50, relheight=0.8, anchor='w')
    explorerbutton = tk.Button(taskbar, text='Explorer', command=lambda: Explorer(screen, user))
    explorerbutton.place(x=70, rely=0.5, width=50, relheight=0.8, anchor='w')

    return