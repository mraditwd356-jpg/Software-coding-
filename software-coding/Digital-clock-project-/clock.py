import tkinter as tk
from datetime import datetime


root = tk.Tk()
root.title("Digital Clock")
root.geometry("400x400")


label_clock = tk.Label(root, font=("Consolas", 48, "bold"))
label_clock.pack()

label_date = tk.Label(root, font=("Segoe UI", 14))
label_date.pack()



def update_time():
    now = datetime.now()
    time_string = now.strftime("%H:%M:%S")
    date_string = now.strftime("%A, %d %B %Y")

    
    label_clock.config(text=time_string)
    label_date.config(text=date_string)

    root.after(200, update_time)


update_time()
root.mainloop()
