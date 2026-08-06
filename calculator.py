import tkinter as tk 

#root means the window
root = tk.Tk()
root.title("Calculator")
root.geometry("500x200+1000+300")

result_var = tk.IntVar()

#label is the text at the top
label = tk.Label(root, text = "hello!")
label.grid(row=0, column=0)

button = tk.Button(root, text="Stop", width=5, height=2, command=root.destroy)
button.grid(row=8, column=1)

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


b1 = tk.Button(root, text="ADD", width=5, padx=10, command=add)
b1.grid(row=1, column=13)

def subtract():
    try:
        a = int(en1.get())
        b = int(en2.get())

        subtract = a - b
        result_var.set(f"Total is {subtract}")

    except ValueError:
        result_var.set("invalid input")


b2 = tk.Button(root, text="SUBTRACT", width=8, padx=12, command=subtract)
b2.grid(row=2, column=13)

def multiply():
    try:
        a = int(en1.get())
        b = int(en2.get())

        multiply = a * b
        result_var.set(f"Total is {multiply}")

    except ValueError:
        result_var.set("invalid input")


b3 = tk.Button(root, text="MULTIPLY", width=8, padx=12, command=multiply)
b3.grid(row=3, column=13)

def divide():
    try:
        a = int(en1.get())
        b = int(en2.get())

        divide = a / b
        result_var.set(f"Total is {divide}")

    except ValueError:
        result_var.set("invalid input")


b4 = tk.Button(root, text="DIVIDE", width=8, padx=12, command=divide)
b4.grid(row=4, column=13)



result_var.set("result: 0")
label4 = tk.Label(root, textvariable=result_var).grid(row=3, column=0)


root.mainloop() #this keeps the program running