from ttkthemes import ThemedTk
import tkinter as tk
from tkinter import ttk
import random

win = ThemedTk(theme="ubuntu")
win.title("Guess The Number")
win.geometry("600x450")

secret = 0
tries = 0


def Exit():
    win.destroy()

def Random():
    entry.configure(state='enabled')
    global secret, tries
    tries = 0
    triesLbl.config(text="Tries: 0")

    level = diff.get()

    if level == 1:
        secret = random.randint(0, 50)
    elif level == 2:
        secret = random.randint(0, 100)
    else:
        secret = random.randint(0, 200)

    PicLbl.config(image=die)
    entry.delete(0, tk.END)





def Game(event=None):
    global tries, secret

    num = entry.get()
    if not num.isdigit():
        return

    guess = int(num)
    tries += 1
    triesLbl.config(text=f"Tries: {tries}")

    if guess < secret:
        PicLbl.config(image=uparrow)
    elif guess > secret:
        PicLbl.config(image=downarrow)
    else:
        PicLbl.config(image=correct)


uparrow = tk.PhotoImage(file="uparrow.png")
downarrow = tk.PhotoImage(file="downarrow.png")
correct = tk.PhotoImage(file="check.png")
die = tk.PhotoImage(file="dice.png")


titleLbl = tk.Label(win, text="Guess The Number", fg="#660000",font=("Helvetica", 22, "bold"))
titleLbl.pack(pady=10)

instr = tk.Label(
    win, fg="#FF1717",font=("Helvetica", 12),text="Try to guess the secret number!\n""Choose a difficulty and press Randomize.")
instr.pack()

diff = tk.IntVar(value=2)

frmDif = tk.Frame(win)
frmDif.pack(pady=10)

ttk.Radiobutton(frmDif, text="Easy (0-50)", value=1, variable=diff).grid(row=0, column=0, padx=10)
ttk.Radiobutton(frmDif, text="Normal (0-100)", value=2, variable=diff).grid(row=0, column=1, padx=10)
ttk.Radiobutton(frmDif, text="Hard (0-200)", value=3, variable=diff).grid(row=0, column=2, padx=10)

entry = ttk.Entry(win, width=12, justify="center", font=("Helvetica", 12))

entry.pack(pady=10)
entry.bind("<Return>", Game)
entry.config(state="disabled")


PicLbl = tk.Label(win, image=die )
PicLbl.pack(pady=10)


frmBtns = tk.Frame(win)
frmBtns.pack(pady=10)

ttk.Button(frmBtns, text="Exit", command=Exit).grid(row=0, column=0, padx=20)
ttk.Button(frmBtns, text="Randomize", command=Random).grid(row=0, column=1, padx=20)


triesLbl = tk.Label( win, text="Tries: 0",font=("Helvetica", 14, "bold"), fg="#B8002E")
triesLbl.pack(pady=10)

bLbl = tk.Label( win, text="created by Gunnaras124",font=("Helvetica", 7, "bold"), fg="#FF0000")
bLbl.pack(pady=12)



win.mainloop()