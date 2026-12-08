import tkinter as tk


root = tk.Tk()
root.title("calculator simple")
root.geometry("350x450")
root.configure(bg="#43A579")  


entry = tk.Entry(root, font=("Arial", 20), borderwidth=5, relief="ridge", justify="right")
entry.pack(pady=20, padx=10, fill="x")


def click_button(value):
    entry.insert(tk.END, value)

def clear_button():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")


frame = tk.Frame(root, bg="#2C3E50")
frame.pack()


buttons = [
    ("7", "#1ABC9C"), ("8", "#1ABC9C"), ("9", "#1ABC9C"), ("/", "#E74C3C"),
    ("4", "#3498DB"), ("5", "#3498DB"), ("6", "#3498DB"), ("*", "#E74C3C"),
    ("1", "#F1C40F"), ("2", "#F1C40F"), ("3", "#F1C40F"), ("-", "#E74C3C"),
    ("0", "#9B59B6"), (".", "#9B59B6"), ("+", "#E74C3C"), ("=", "#2ECC71"),
]


row, col = 0, 0
for (text, color) in buttons:
    if text == "=":
        btn = tk.Button(frame, text=text, width=10, height=2, bg=color, fg="white",
                        font=("Arial", 14, "bold"), command=calculate)
    else:
        btn = tk.Button(frame, text=text, width=5, height=2, bg=color, fg="white",
                        font=("Arial", 14, "bold"),
                        command=lambda t=text: click_button(t))
    btn.grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col > 3:
        col = 0
        row += 1


clear_btn = tk.Button(root, text="CLEAR", width=15, height=2, bg="#E67E22", fg="white",
                      font=("Arial", 14, "bold"), command=clear_button)
clear_btn.pack(pady=10)

root.mainloop()