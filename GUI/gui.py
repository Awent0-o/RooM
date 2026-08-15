import tkinter as tk
from connect.url import URL, show

#CONST
WIDTH, HEIGHT = 800, 600
HSTEP, VSTEP = 13, 18
SCROLL_STEP = 100

class Browser:
    def __init__(self):
        self.window = tk.Tk()
        self.canvas = tk.Canvas(self.window, width=WIDTH, height=HEIGHT)
        self.canvas.pack()

        self.cursor_x = HSTEP
        self.cursor_y = VSTEP

        self.scroll = 0

        self.window.bind("<Down>", self.scrolldown)

    def draw(self):
        self.canvas.delete("all")
        for x, y, c in self.display_list:
            if y > self.scroll + HEIGHT: continue
            if y + VSTEP < self.scroll: continue
            self.canvas.create_text(x, y - self.scroll, text=c, font=("DejaVu Sans", 20))

    #delete load in connect/url.py and add this
    def load(self, url):
        body = url.request()
        self.text = show(body)
        self.display_list = self.layout(self.text)
        self.draw()

    def layout(self, text):
        self.display_list = []
        self.cursor_x = HSTEP
        self.cursor_y = VSTEP

        for c in text:
            self.display_list.append((self.cursor_x, self.cursor_y, c))

        return self.display_list

    def scrolldown(self, e):
        self.scroll += SCROLL_STEP
        self.draw()

def start():
    import sys
    Browser().load(URL(sys.argv[1]))
    tk.mainloop()