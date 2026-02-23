import tkinter as tk
from tkinter import messagebox


def displayData():
    first = entFirst.get()
    last = entLast.get()
    email = entEmail.get()
    phone = entPhone.get()

    output = (
        f"Welcome to tkinter, {first}\n"
        f"You entered:\n"
        f"Name: {first} {last}\n"
        f"Email: {email}\n"
        f"Phone: {phone}"
    )

    messagebox.showinfo(" ", output)


def Clear():
    entFirst.delete(0, tk.END)
    entLast.delete(0, tk.END)
    entEmail.delete(0, tk.END)
    entPhone.delete(0, tk.END)


root = tk.Tk()
root.title("tkinter Form")
root.geometry("500x300")


lblFrPerson = tk.LabelFrame(root, text="Personal Info")
lblFrPerson.pack(padx=10, pady=10)


lblFirst = tk.Label(lblFrPerson, text="*First Name:", bg="blue", fg="white")
lblFirst.grid(column=0, row=0, padx=5, pady=5, sticky="w")

entFirst = tk.Entry(lblFrPerson)
entFirst.grid(column=1, row=0, padx=5, pady=5)


lblLast = tk.Label(lblFrPerson, text="*Last Name:", bg="blue", fg="white")
lblLast.grid(column=0, row=1, padx=5, pady=5, sticky="w")

entLast = tk.Entry(lblFrPerson)
entLast.grid(column=1, row=1, padx=5, pady=5)


lblEmail = tk.Label(lblFrPerson, text="Email:")
lblEmail.grid(column=0, row=2, padx=5, pady=5, sticky="w")

entEmail = tk.Entry(lblFrPerson)
entEmail.grid(column=1, row=2, padx=5, pady=5)


lblPhone = tk.Label(lblFrPerson, text="Phone:")
lblPhone.grid(column=0, row=3, padx=5, pady=5, sticky="w")

entPhone = tk.Entry(lblFrPerson)
entPhone.grid(column=1, row=3, padx=5, pady=5)


fraButtons = tk.Frame(lblFrPerson)
fraButtons.grid(column=0, row=4, columnspan=2, pady=10)

btnS = tk.Button(fraButtons, text="Submit", width=5, command=displayData)
btnS.pack(side=tk.LEFT, padx=10)

btnR = tk.Button(fraButtons, text="Reset", width=5, command=Clear)
btnR.pack(side=tk.LEFT, padx=10)

btnQ = tk.Button(fraButtons, text="Quit", width=5, command=root.destroy)
btnQ.pack(side=tk.LEFT, padx=10)


root.mainloop()
