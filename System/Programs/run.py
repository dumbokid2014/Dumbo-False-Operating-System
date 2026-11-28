import tkinter as tk
from System.Classes.window import Window as Class

class Window(Class):
    def __init__(self, screen, user):
        Class.__init__(self, screen, title='Run')

        self.label = tk.Label(self, text='Enter a program to run.')
        self.label.place(x=5, y=25)

        self.entry = tk.Entry(self)
        self.entry.place(x=5, y=50)
        self.entry.bind('<Return>', lambda event: self.check(screen, user))

        self.enterbutton = tk.Button(self, text='Enter', command=lambda: self.check(screen, user))
        self.enterbutton.place(x=5, y=75, width=70, height=40)

    def check(self, screen, user):
        from importlib import import_module
        from pathlib import Path
        name = self.entry.get()

        userfiles = [ file.stem for file in Path('Users/{}/Programs'.format(user)).iterdir() if (file.is_file()) ]
        userfolders = [ folder.name for folder in Path('Users/{}/Programs'.format(user)).iterdir() if (folder.is_dir()) ]
        systemfiles = [ file.stem for file in Path('System/Programs').iterdir() if (file.is_file()) ]
        systemfolders = [ folder.name for folder in Path('System/Programs').iterdir() if (folder.is_dir()) ]

        if (name in userfiles): import_module('Users.{}.Programs.{}'.format(user, name)).Window(screen, user)
        elif (name in userfolders): import_module('Users.{}.Programs.{}.window'.format(user, name)).Window(screen, user)
        elif (name in systemfiles): import_module('System.Programs.{}'.format(name)).Window(screen, user)
        elif (name in systemfolders): import_module('System.Programs.{}.window'.format(name)).Window(screen, user)
        else: notfound(screen)

        self.destroy()
        return

class notfound(Class):
    def __init__(self, screen):
        Class.__init__(self, screen, width=200, height=160, title='Not found!')
        self.label = tk.Label(self, text='Not found!')
        self.label.place(x=5, y=25)
        self.after(5000, self.destroy)
        return