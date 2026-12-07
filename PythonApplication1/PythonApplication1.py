import tkinter as tk

def press(char):
    entry.insert(tk.END, char)

def clear():
    entry.delete(0, tk.END)

def equals():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except ZeroDivisionError:
        entry.delete(0, tk.END)
        entry.insert(0, "Деление на ноль!")
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Ошибка")

window = tk.Tk()
window.title("Калькулятор")
window.geometry("300x400")
window.resizable(False, False)

entry = tk.Entry(window, font=("Arial", 20), justify="right")
entry.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)

buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("C", 4, 0), ("0", 4, 1), ("=", 4, 2), ("+", 4, 3),
]

for text, row, col in buttons:
    if text == "C":
        action = clear
    elif text == "=":
        action = equals
    else:
        action = lambda ch=text: press(ch)
    tk.Button(window, text=text, font=("Arial", 16), command=action,
              width=5, height=2).grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

window.mainloop()
