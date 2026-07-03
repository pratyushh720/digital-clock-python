from tkinter import *
import time


root = Tk()
root.title("Digital Clock")
root.geometry("700x200")
root.configure(bg="black")


def present_time():
    current_time = time.strftime("%H:%M:%S")
    digi_clock.config(text=current_time)
    root.after(1000, present_time)


digi_clock = Label(
    root,
    font=("Arial", 80, "bold"),
    bg="black",
    fg="cyan"
)
digi_clock.pack(expand=True)


present_time()


root.mainloop()