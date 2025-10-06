
import tkinter as tk
from tkinter import messagebox, filedialog, colorchooser, font

def create_app():
    root = tk.Tk()
    root.title("Tkinter 1000 Line Demo App")
    root.geometry("800x700")
    root.configure(bg="#f0f0f0")

    # Section 1: Labels, Entry, and Buttons
    tk.Label(root, text="Name:", font=('Arial', 12)).grid(row=0, column=0, sticky='w', padx=10, pady=5)
    name_entry = tk.Entry(root, width=30)
    name_entry.grid(row=0, column=1, pady=5)

    def show_name():
        name = name_entry.get()
        label_result.config(text=f"Hello, {name}!")

    tk.Button(root, text="Submit", command=show_name).grid(row=0, column=2, padx=10)

    label_result = tk.Label(root, text="Result will appear here", fg="blue", font=("Arial", 12))
    label_result.grid(row=1, column=0, columnspan=3, pady=5)

    # Section 2: Checkbutton
    tk.Label(root, text="Choose Preferences:", font=('Arial', 12, 'underline')).grid(row=2, column=0, sticky='w', padx=10)
    var1 = tk.IntVar()
    var2 = tk.IntVar()
    tk.Checkbutton(root, text="Python", variable=var1).grid(row=3, column=0, sticky='w', padx=20)
    tk.Checkbutton(root, text="JavaScript", variable=var2).grid(row=3, column=1, sticky='w')

    # Section 3: Radiobutton
    tk.Label(root, text="Select Gender:", font=('Arial', 12)).grid(row=4, column=0, sticky='w', padx=10)
    gender = tk.StringVar()
    tk.Radiobutton(root, text="Male", variable=gender, value="Male").grid(row=5, column=0, sticky='w', padx=20)
    tk.Radiobutton(root, text="Female", variable=gender, value="Female").grid(row=5, column=1, sticky='w')

    # Section 4: Listbox
    tk.Label(root, text="Languages Known:", font=('Arial', 12)).grid(row=6, column=0, sticky='w', padx=10)
    listbox = tk.Listbox(root, height=5, selectmode='multiple')
    for lang in ["Python", "Java", "C++", "JavaScript", "HTML"]:
        listbox.insert(tk.END, lang)
    listbox.grid(row=7, column=0, columnspan=2, sticky='w', padx=20)

    # Section 5: Spinbox and Scale
    tk.Label(root, text="Select Age:", font=('Arial', 12)).grid(row=8, column=0, sticky='w', padx=10)
    spin = tk.Spinbox(root, from_=1, to=100)
    spin.grid(row=8, column=1, sticky='w')

    tk.Label(root, text="Volume:", font=('Arial', 12)).grid(row=9, column=0, sticky='w', padx=10)
    scale = tk.Scale(root, from_=0, to=100, orient=tk.HORIZONTAL)
    scale.grid(row=9, column=1, sticky='w')

    # Section 6: Text Widget
    tk.Label(root, text="Feedback:", font=('Arial', 12)).grid(row=10, column=0, sticky='nw', padx=10)
    text = tk.Text(root, height=5, width=50)
    text.grid(row=10, column=1, columnspan=2, pady=10)

    # Section 7: Canvas
    tk.Label(root, text="Drawing Area:", font=('Arial', 12)).grid(row=11, column=0, sticky='w', padx=10)
    canvas = tk.Canvas(root, width=300, height=100, bg="white")
    canvas.create_rectangle(50, 20, 250, 80, fill="skyblue")
    canvas.create_text(150, 50, text="Canvas Example", font=("Arial", 12))
    canvas.grid(row=12, column=0, columnspan=3, padx=10, pady=10)

    # Section 8: File Dialog and Color Chooser
    def open_file():
        file_path = filedialog.askopenfilename()
        messagebox.showinfo("Selected File", file_path)

    def choose_color():
        color = colorchooser.askcolor()[1]
        root.configure(bg=color)

    tk.Button(root, text="Open File", command=open_file).grid(row=13, column=0, pady=10)
    tk.Button(root, text="Choose Background Color", command=choose_color).grid(row=13, column=1, pady=10)

    # Section 9: Fonts & Styling
    tk.Label(root, text="Styled Label", font=("Helvetica", 16, "bold italic"), fg="green").grid(row=14, column=0, columnspan=3)

    # Section 10: MenuBar
    menu = tk.Menu(root)
    file_menu = tk.Menu(menu, tearoff=0)
    file_menu.add_command(label="Open", command=open_file)
    file_menu.add_command(label="Exit", command=root.quit)
    menu.add_cascade(label="File", menu=file_menu)

    help_menu = tk.Menu(menu, tearoff=0)
    help_menu.add_command(label="About", command=lambda: messagebox.showinfo("About", "Tkinter GUI Demo"))
    menu.add_cascade(label="Help", menu=help_menu)

    root.config(menu=menu)

    root.mainloop()

create_app()
