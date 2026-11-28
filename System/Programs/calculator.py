import tkinter as tk
from System.Classes.window import Window as Class

class Window(Class):
    def __init__(self, screen, user):
        Class.__init__(self, screen, width=200, height=300, title='Calculator')

        self.display = tk.Text(self)
        self.display.place(x=5, y=25, width=190, height=60)

        self.btnx = '7894561230'
        def gencmd(index): return lambda i=index: self.add('7894561230'[i])
        self.buttons = [ tk.Button(self, text=self.btnx[i], command=gencmd(i)) for i in range(10) ]

        for (i, button) in enumerate(self.buttons):
            if (i == 9):
                button.place(x=5, y=210, width=60, height=35)
            else:
                col = i % 3
                row = i // 3
                button.place(x=5+col*65, y=90+row*40, width=60, height=35)

            continue

        self.clearbutton = tk.Button(self, text='C', command=self.clear)
        self.clearbutton.place(x=70, y=210, width=60, height=35)

        self.calculatebutton = tk.Button(self, text='=', command=self.calculate)
        self.calculatebutton.place(x=135, y=210, width=60, height=35)

        self.btnx = '+-x/'
        self.buttons2 = [ tk.Button(self, text=self.btnx[i], command=lambda btnx=self.btnx, i=i: self.add(btnx[i])) for i in range(4) ]

        for (i, button) in enumerate(self.buttons2):
            button.place(x=5+i*48, y=250, width=45, height=35)
            continue

        return

    def add(self, text):
        self.display.insert('end', str(text))
        return

    def clear(self):
        self.display.delete('1.0', 'end')
        return

    def calculate(self):
        text = self.display.get('1.0', 'end').strip()

        try:
            result = eval(text.replace('x', '*'))
            self.clear()
            self.display.insert('end', str(result))

        except:
            self.clear()
            self.display.insert('end', 'Error')

        return