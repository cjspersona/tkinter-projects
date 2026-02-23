import tkinter as tk
from PIL import Image, ImageTk
import os


class FoodViewer:

    def __init__(self):

        # Main Window
        self.root = tk.Tk()
        self.root.title("Food Viewer")
        self.root.geometry("400x350")
        self.root.resizable(False, False)

        # Frames
        self.img_frame = tk.Frame(self.root)
        self.img_frame.pack()

        self.rbdBtn_frame = tk.Frame(self.root)
        self.rbdBtn_frame.pack()

        # Correct image path (works no matter where file is run)
        base_path = os.path.dirname(os.path.abspath(__file__))
        image_path = os.path.join(base_path, "images")

        # Load Images
        self.img1 = Image.open(os.path.join(image_path, "chicken.jpg"))
        self.img1 = self.img1.resize((400, 300))
        self.imgOne = ImageTk.PhotoImage(self.img1)

        self.img2 = Image.open(os.path.join(image_path, "pie.jpg"))
        self.img2 = self.img2.resize((400, 300))
        self.imgTwo = ImageTk.PhotoImage(self.img2)

        self.img3 = Image.open(os.path.join(image_path, "pizza.jpg"))
        self.img3 = self.img3.resize((350, 300))
        self.imgThree = ImageTk.PhotoImage(self.img3)

        self.img4 = Image.open(os.path.join(image_path, "steak.jpg"))
        self.img4 = self.img4.resize((300, 300))
        self.imgFour = ImageTk.PhotoImage(self.img4)

        # Label (default image = Chicken)
        self.lbl = tk.Label(self.img_frame, image=self.imgOne)
        self.lbl.pack()

        # IntVar to store selected radio button
        self.var = tk.IntVar()
        self.var.set(1)

        # Radiobuttons
        self.radio_a = tk.Radiobutton(
            self.rbdBtn_frame,
            text="Chicken",
            variable=self.var,
            value=1,
            command=self.on_radio_select
        )
        self.radio_a.pack(side="left", padx=10)

        self.radio_b = tk.Radiobutton(
            self.rbdBtn_frame,
            text="Pie",
            variable=self.var,
            value=2,
            command=self.on_radio_select
        )
        self.radio_b.pack(side="left", padx=10)

        self.radio_c = tk.Radiobutton(
            self.rbdBtn_frame,
            text="Pizza",
            variable=self.var,
            value=3,
            command=self.on_radio_select
        )
        self.radio_c.pack(side="left", padx=10)

        self.radio_d = tk.Radiobutton(
            self.rbdBtn_frame,
            text="Steak",
            variable=self.var,
            value=4,
            command=self.on_radio_select
        )
        self.radio_d.pack(side="left", padx=10)

        self.root.mainloop()

    # Method to change image
    def on_radio_select(self):

        choice = self.var.get()

        if choice == 1:
            self.lbl.config(image=self.imgOne)
        elif choice == 2:
            self.lbl.config(image=self.imgTwo)
        elif choice == 3:
            self.lbl.config(image=self.imgThree)
        elif choice == 4:
            self.lbl.config(image=self.imgFour)


# Run the program
FoodViewer()