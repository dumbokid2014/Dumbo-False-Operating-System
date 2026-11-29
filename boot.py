import tkinter as tk
from System.main import boot, main

import sys
from pathlib import Path
import os
sys.dont_write_bytecode = True
os.chdir(Path(__file__).resolve().parent)

win = tk.Tk()
win.title('Dumbo Fake Operating System | Version 1.0')
win.attributes('-fullscreen', True)
win.config(bg='black')

screen = tk.Frame(win, width=800, height=640, bg='black')
screen.place(relx=0.5, rely=0.5, anchor='center')

closebutton = tk.Button(win, text='X', bg='red', fg='black', command=win.quit)
closebutton.place(relx=1, x=-5, y=5, width=25, height=25, anchor='ne')

bootb = True
for argv in sys.argv:
    if (argv.startswith('user:')):
        from pathlib import Path
        users = [ folder.name for folder in Path('Users').iterdir() if (folder.is_dir()) ]
        if (not argv[5:] in users):
            print('\033[31mError: User {} does not exist.\033[0m'.format(argv[6:]))
            exit()
        else:
            main(screen, argv[5:])
            bootb = False
if (bootb): boot(screen)

win.mainloop()