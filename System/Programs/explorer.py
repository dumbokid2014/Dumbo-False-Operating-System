import tkinter as tk
from System.Classes.window import Window as Class

class Window(Class):
    def __init__(self, screen, user):
        Class.__init__(self, screen, width=400, height=300, title='Explorer')

        self.title = tk.Label(self, text='DumboExplorer V1.0')
        self.title.place(x=5, y=25)

        self.divider = tk.Frame(self, width=400, height=10, bg='#333333')
        self.divider.place(x=0, y=50)

        self.items = []
        self.load(screen, user, 'Users/{}'.format(user))
        return

    def load(self, screen, user, path: str, ppath='.', reditem=None):
        from importlib import import_module
        from pathlib import Path
        for item in self.items:
            item.destroy()

        self.items = []

        try:
            items = sorted([item.name for item in Path(path).iterdir()])
            items.append('..')
        except:
            file = path[path.rfind('/')+1:]
            if (file.endswith('.py')):
                print(path)
                import_module(path.strip('.py')).Window(screen, user)
            else: self.load(path=ppath, reditem=file)
            return

        for (i, item) in enumerate(items):
            frame = tk.Frame(self, width=100, height=30, bg='#bbbbbb')
            label = tk.Label(frame, text=item, bg='#bbbbbb', fg='#ff0000' if (reditem == item) else '#000000')

            frame.place(x=10, y=80+(i*30))
            label.place(x=10, rely=0.5, anchor='w')

            frame.bind('<Enter>', lambda event, frame=frame, label=label: (frame.config(bg='#ffffff'), label.config(bg='#ffffff')))
            frame.bind('<Leave>', lambda event, frame=frame, label=label: (frame.config(bg='#bbbbbb'), label.config(bg='#bbbbbb')))
            frame.bind('<Button-1>', lambda event, item=item: self.load(screen, user, '{}/{}'.format(path, item), path))

            self.items.append(frame)
            continue

        return