from tkinter import *

root = Tk()
root.title("Drawing Test")

canvas = Canvas(root, bg="white", width=500, height=400)
canvas.pack()

last_x, last_y = None, None

def start_draw(event):
    global last_x, last_y
    last_x, last_y = event.x, event.y

def draw(event):
    global last_x, last_y
    
    x, y = event.x, event.y
    
    if last_x is not None and last_y is not None:
        canvas.create_line(last_x, last_y, x, y, width=3)
    
    last_x, last_y = x, y

def stop_draw(event):
    global last_x, last_y
    last_x, last_y = None, None

canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw)
canvas.bind("<ButtonRelease-1>", stop_draw)

root.mainloop()
