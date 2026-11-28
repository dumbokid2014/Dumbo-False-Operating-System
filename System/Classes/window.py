import tkinter as tk

class Window(tk.Frame):
    def __init__(self, screen, width=300, height=200, title='New Window'):
        tk.Frame.__init__(self, screen, width=width, height=height+20)
        self.place(x=25, y=25)

        self.topbanner = tk.Frame(self, width=width, height=20, bg='black')
        self.topbanner.place(x=0, y=0)
        self.mousedown = False
        self.rootx, self.rooty = 0, 0
        self.topbanner.bind('<Button-1>', self.button1)
        self.topbanner.bind('<ButtonRelease-1>', self.button1r)
        self.topbanner.bind('<Motion>', self.motion)

        self.title = tk.Label(self.topbanner, text=title, bg='black', fg='white')
        self.title.place(x=1, rely=0.5, anchor='w')

        self.closebutton = tk.Button(self.topbanner, text='X', bg='red', fg='black', command=self.destroy)
        self.closebutton.place(relx=1, x=-1, rely=0.5, width=18, height=18, anchor='e')

        self.minimizebutton = tk.Button(self.topbanner, text='-', bg='yellow', fg='black', command=self.minimize)
        self.minimizebutton.place(relx=1, x=-20, rely=0.5, width=18, height=18, anchor='e')
        self.minimized = True
        self.trueheight = height
        return

    def button1(self, event):
        self.mousedown = True
        self.rootx, self.rooty = event.x, event.y
        return

    def button1r(self, event):
        self.mousedown = False
        return

    def motion(self, event):
        if (not self.mousedown): return
        self.place(
            x=self.winfo_x() + (event.x - self.rootx),
            y=self.winfo_y() + (event.y - self.rooty) )
        return

    def minimize(self):
        self.minimized = (not self.minimized)
        if (self.minimized): self.config(height=20)
        else: self.config(height=self.trueheight)
        return