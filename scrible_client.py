import socket
import threading
from tkinter import *

# -------- SOCKET --------
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 5000))

# -------- GUI --------
root = Tk()
root.title("Client (Drawer)")

canvas = Canvas(root, bg="white", width=500, height=400)
canvas.pack()

word = input("Enter the secret word: ").lower()

last_x, last_y = None, None

# -------- DRAWING --------
def start_draw(event):
    global last_x, last_y
    last_x, last_y = event.x, event.y

def draw(event):
    global last_x, last_y
    
    x, y = event.x, event.y
    
    if last_x is not None:
        canvas.create_line(last_x, last_y, x, y, width=3)
        
        # SEND DRAW DATA
        data = f"DRAW {last_x} {last_y} {x} {y}"
        client.send(data.encode())
    
    last_x, last_y = x, y

def stop_draw(event):
    global last_x, last_y
    last_x, last_y = None, None

canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw)
canvas.bind("<ButtonRelease-1>", stop_draw)

# -------- RECEIVE GUESS --------
def receive():
    while True:
        data = client.recv(1024).decode()
        
        if data.startswith("GUESS"):
            _, guess = data.split()
            
            if guess.lower() == word:
                client.send("CORRECT".encode())
            else:
                client.send("WRONG".encode())

threading.Thread(target=receive, daemon=True).start()

root.mainloop()
