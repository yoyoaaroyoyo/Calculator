import tkinter as tk 

root = tk.Tk()
root.title("Calculator")
root.geometry("200x200+500+300")

result_var = tk.IntVar()

label = tk.Label(root, text = "hello!")
label.grid(row=0, column=0)

button = tk.Button(root, text="Stop", width=5, height=2, command=root.destroy)
button.grid(row=6, column=1)

label2 = tk.Label(root, text="num1").grid(row=1, column=0)
label3 = tk.Label(root, text="num2").grid(row=2, column=0)
en1 = tk.Entry(root, text="num1")
en2 = tk.Entry(root, text="num2")
en1.grid(row=1, column=1)
en2.grid(row=2, column=1)


def add():
    try:
        a = int(en1.get())
        b = int(en2.get())

        sum = a + b
        result_var.set(f"Total is {sum}")

    except ValueError:
        result_var.set("invalid input")

result_var.set("result: 0")
label4 = tk.Label(root, textvariable=result_var).grid(row=3, column=0)

b1 = tk.Button(root, text="ADD", width=5, command=add)
b1.grid(row=5, column=1)

root.mainloop()
