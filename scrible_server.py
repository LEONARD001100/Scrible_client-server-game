import socket
import threading
from tkinter import *

# -------- SOCKET --------
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 5000))
server.listen(1)

print("Waiting for client...")
conn, addr = server.accept()
print("Connected to", addr)

# -------- GUI --------
root = Tk()
root.title("Server (Guesser)")

canvas = Canvas(root, bg="white", width=500, height=400)
canvas.pack()

entry = Entry(root)
entry.pack()

result_label = Label(root, text="Result will appear here")
result_label.pack()

chances = 5

# -------- RECEIVE DRAW --------
def receive():
    global chances
    
    while True:
        data = conn.recv(1024).decode()
        
        if data.startswith("DRAW"):
            _, x1, y1, x2, y2 = data.split()
            
            canvas.create_line(
                int(x1), int(y1),
                int(x2), int(y2),
                width=3
            )
        
        elif data in ["CORRECT", "WRONG"]:
            if data == "CORRECT":
                result_label.config(text="You guessed correctly! 🎉")
            else:
                chances -= 1
                result_label.config(text=f"Wrong! Chances left: {chances}")
                
                if chances == 0:
                    result_label.config(text="Game Over ❌")

threading.Thread(target=receive, daemon=True).start()

# -------- SEND GUESS --------
def send_guess():
    guess = entry.get()
    conn.send(f"GUESS {guess}".encode())

button = Button(root, text="Send Guess", command=send_guess)
button.pack()

root.mainloop()
