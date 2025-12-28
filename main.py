import tkinter as tk

def calculate():
    try:
        a = int(entry1.get())
        b = int(entry2.get())
        result_label.config(text=f"Result: {a + b}")
    except ValueError:
        result_label.config(text="Result: Error")

# Main window
root = tk.Tk()
root.title("tk")
root.geometry("300x150")
root.resizable(False, False)

# Labels
tk.Label(root, text="First").place(x=20, y=20)
tk.Label(root, text="Second").place(x=20, y=50)

# Entry boxes
entry1 = tk.Entry(root, width=15)
entry1.place(x=80, y=20)

entry2 = tk.Entry(root, width=15)
entry2.place(x=80, y=50)

# Button
tk.Button(root, text="Calculate", command=calculate).place(x=200, y=35)

# Result label
result_label = tk.Label(root, text="Result:")
result_label.place(x=20, y=90)

root.mainloop()
