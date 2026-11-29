import tkinter as tk
from System.Classes.window import Window as Class

class Window(Class):
    def __init__(self, screen, user):
        Class.__init__(self, screen, width=430, height=400, title='DumboPaint V1.0')

        self.active = True
        self.closebutton.bind('<Button-1>', lambda event: self.__setattr__('active', False))

        self.pallette = tk.Frame(self, width=30, height=400, bg='#666666')
        self.pallette.place(x=0, y=20)

        self.canvas = tk.Canvas(self, width=400, height=400, bg='white')
        self.canvas.place(x=30, y=20)

        self.canvas.bind('<Button-1>', self.button1)
        self.canvas.bind('<ButtonRelease-1>', self.button1r)
        self.canvas.bind('<Motion>', self.motion)

        self.mousedown = False
        self.mousex, self.mousey = 0, 0

        self.colors = [
            '#ff0000', '#ffaa00', '#ffff00',
            '#009900', '#0000ff', '#aa00ff',
            '#ff00ff', '#000000', '#999999', '#ffffff'
        ]

        self.color = 7
        self.size = 2

        self.colorframes = [ tk.Frame(self.pallette, width=20, height=20, bg=self.colors[i]) for i in range(10) ]

        for (i, frame) in enumerate(self.colorframes):
            frame.place(relx=0.5, y=i*30+10, anchor='n')
            frame.bind('<Button-1>', lambda event, i=i: self.__setattr__('color', i))
            continue

        self.clearbutton = tk.Button(self.pallette, text='C', command=lambda: self.canvas.delete('all'))
        self.clearbutton.place(relx=0.5, y=320, width=20, height=20, anchor='n')

        self.sizelabel = tk.Label(self.pallette, text='S')
        self.sizelabel.place(relx=0.5, y=350, anchor='n')

        self.sizeslider = tk.Scale(
            self.pallette,
            from_=1,
            to=20,
            orient='vertical',
            command=lambda value: self.__setattr__('size', int(value))
        )

        self.sizeslider.set(2)
        self.sizeslider.place(relx=0.5, y=370, height=80, anchor='n')

        self.loop()
        return

    def button1(self, event):
        self.mousedown = True

        self.canvas.create_oval(
            event.x-self.size,
            event.y-self.size,
            event.x+self.size,
            event.y+self.size,
            fill=self.colors[self.color],
            outline=self.colors[self.color]
        )

        return

    def button1r(self, event):
        self.mousedown = False
        return

    def motion(self, event):
        self.mousex = event.x
        self.mousey = event.y
        return

    def loop(self):
        if (self.mousedown):
            self.canvas.create_oval(
                self.mousex-self.size,
                self.mousey-self.size,
                self.mousex+self.size,
                self.mousey+self.size,
                fill=self.colors[self.color],
                outline=self.colors[self.color]
            )

        if (self.active):
            self.after(int(1000 / 60), self.loop)

        return