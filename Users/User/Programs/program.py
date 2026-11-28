import tkinter as tk
from System.Classes.window import Window as Class

class Window(Class):
  def __init__(self, screen, user):
    Class.__init__(self, screen)
    self.label = tk.Label(self, text='Hello, world!')
    self.label.place(x=5, y=25)
    self.after(5000, self.destroy)
    return
