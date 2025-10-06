import tkinter as tk
from tkinter import font, filedialog, messagebox, colorchooser
from tkinter.scrolledtext import ScrolledText

class WordProcessor:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Word Processor")
        self.root.geometry("800x600")
        
        # Initialize variables
        self.current_font_family = "Arial"
        self.current_font_size = 12
        self.current_color = "#000000"
        self.current_bgcolor = "#FFFFFF"
        self.filename = None
        
        # Create main components
        self.create_menu()
        self.create_toolbar()
        self.create_text_area()
        
    def create_menu(self):
        menubar = tk.Menu(self.root)
        
        # File Menu
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="New", command=self.new_file, accelerator="Ctrl+N")
        file_menu.add_command(label="Open", command=self.open_file, accelerator="Ctrl+O")
        file_menu.add_command(label="Save", command=self.save_file, accelerator="Ctrl+S")
        file_menu.add_command(label="Save As", command=self.save_as_file, accelerator="Ctrl+Shift+S")
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        menubar.add_cascade(label="File", menu=file_menu)
        
        # Edit Menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        edit_menu.add_command(label="Undo", command=self.undo, accelerator="Ctrl+Z")
        edit_menu.add_command(label="Redo", command=self.redo, accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label="Cut", command=self.cut, accelerator="Ctrl+X")
        edit_menu.add_command(label="Copy", command=self.copy, accelerator="Ctrl+C")
        edit_menu.add_command(label="Paste", command=self.paste, accelerator="Ctrl+V")
        menubar.add_cascade(label="Edit", menu=edit_menu)
        
        # Format Menu
        format_menu = tk.Menu(menubar, tearoff=0)
        format_menu.add_command(label="Font", command=self.choose_font)
        format_menu.add_command(label="Text Color", command=self.choose_text_color)
        format_menu.add_command(label="Background Color", command=self.choose_bg_color)
        menubar.add_cascade(label="Format", menu=format_menu)
        
        # Help Menu
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about)
        menubar.add_cascade(label="Help", menu=help_menu)
        
        self.root.config(menu=menubar)
        
    def create_toolbar(self):
        toolbar = tk.Frame(self.root, bg="#f0f0f0")
        toolbar.pack(side=tk.TOP, fill=tk.X)
        
        # Font family
        self.font_family_var = tk.StringVar(value=self.current_font_family)
        font_families = sorted(font.families())
        font_family_menu = tk.OptionMenu(
            toolbar, self.font_family_var, *font_families,
            command=self.change_font_family
        )
        font_family_menu.config(width=15)
        font_family_menu.pack(side=tk.LEFT, padx=2)
        
        # Font size
        self.font_size_var = tk.IntVar(value=self.current_font_size)
        font_size_spinbox = tk.Spinbox(
            toolbar, from_=8, to=72, textvariable=self.font_size_var,
            width=5, command=self.change_font_size
        )
        font_size_spinbox.pack(side=tk.LEFT, padx=2)
        
        # Formatting buttons
        tk.Button(toolbar, text="B", command=self.toggle_bold, width=3).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="I", command=self.toggle_italic, width=3).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="U", command=self.toggle_underline, width=3).pack(side=tk.LEFT, padx=2)
        
        # Alignment buttons
        tk.Button(toolbar, text="L", command=lambda: self.align_text("left"), width=3).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="C", command=lambda: self.align_text("center"), width=3).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="R", command=lambda: self.align_text("right"), width=3).pack(side=tk.LEFT, padx=2)
        
        # Color buttons
        tk.Button(toolbar, text="T", command=self.choose_text_color, width=3).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="B", command=self.choose_bg_color, width=3).pack(side=tk.LEFT, padx=2)
        
    def create_text_area(self):
        self.text_area = ScrolledText(
            self.root,
            wrap=tk.WORD,
            font=(self.current_font_family, self.current_font_size),
            fg=self.current_color,
            bg=self.current_bgcolor,
            undo=True
        )
        self.text_area.pack(expand=True, fill=tk.BOTH)
        
        # Configure tags for formatting
        self.text_area.tag_configure("bold", font=(self.current_font_family, self.current_font_size, "bold"))
        self.text_area.tag_configure("italic", font=(self.current_font_family, self.current_font_size, "italic"))
        self.text_area.tag_configure("underline", font=(self.current_font_family, self.current_font_size, "underline"))
        
    # File operations
    def new_file(self):
        if self.text_area.edit_modified():
            response = messagebox.askyesnocancel("Unsaved Changes", "Do you want to save changes?")
            if response is True:
                self.save_file()
            elif response is None:
                return
        self.text_area.delete(1.0, tk.END)
        self.filename = None
        self.text_area.edit_modified(False)
        
    def open_file(self):
        file_path = filedialog.askopenfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if file_path:
            with open(file_path, "r") as file:
                self.text_area.delete(1.0, tk.END)
                self.text_area.insert(tk.END, file.read())
            self.filename = file_path
            self.text_area.edit_modified(False)
            
    def save_file(self):
        if self.filename:
            with open(self.filename, "w") as file:
                file.write(self.text_area.get(1.0, tk.END))
            self.text_area.edit_modified(False)
        else:
            self.save_as_file()
            
    def save_as_file(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if file_path:
            self.filename = file_path
            self.save_file()
            
    # Edit operations
    def undo(self):
        self.text_area.edit_undo()
        
    def redo(self):
        self.text_area.edit_redo()
        
    def cut(self):
        self.text_area.event_generate("<<Cut>>")
        
    def copy(self):
        self.text_area.event_generate("<<Copy>>")
        
    def paste(self):
        self.text_area.event_generate("<<Paste>>")
        
    # Formatting operations
    def change_font_family(self, family):
        self.current_font_family = family
        self.update_font()
        
    def change_font_size(self):
        self.current_font_size = self.font_size_var.get()
        self.update_font()
        
    def update_font(self):
        current_tags = self.text_area.tag_names(tk.SEL_FIRST)
        font_style = ""
        
        if "bold" in current_tags:
            font_style += "bold "
        if "italic" in current_tags:
            font_style += "italic "
        if "underline" in current_tags:
            font_style += "underline "
            
        self.text_area.tag_config(
            "current_font",
            font=(self.current_font_family, self.current_font_size, font_style)
        )
        self.text_area.tag_add("current_font", tk.SEL_FIRST, tk.SEL_LAST)
        
    def toggle_bold(self):
        current_tags = self.text_area.tag_names(tk.SEL_FIRST)
        if "bold" in current_tags:
            self.text_area.tag_remove("bold", tk.SEL_FIRST, tk.SEL_LAST)
        else:
            self.text_area.tag_add("bold", tk.SEL_FIRST, tk.SEL_LAST)
            
    def toggle_italic(self):
        current_tags = self.text_area.tag_names(tk.SEL_FIRST)
        if "italic" in current_tags:
            self.text_area.tag_remove("italic", tk.SEL_FIRST, tk.SEL_LAST)
        else:
            self.text_area.tag_add("italic", tk.SEL_FIRST, tk.SEL_LAST)
            
    def toggle_underline(self):
        current_tags = self.text_area.tag_names(tk.SEL_FIRST)
        if "underline" in current_tags:
            self.text_area.tag_remove("underline", tk.SEL_FIRST, tk.SEL_LAST)
        else:
            self.text_area.tag_add("underline", tk.SEL_FIRST, tk.SEL_LAST)
            
    def align_text(self, alignment):
        self.text_area.tag_configure(alignment, justify=alignment)
        self.text_area.tag_add(alignment, "sel.first", "sel.last")
        
    def choose_text_color(self):
        color = colorchooser.askcolor(initialcolor=self.current_color)[1]
        if color:
            self.current_color = color
            self.text_area.tag_add("color", tk.SEL_FIRST, tk.SEL_LAST)
            self.text_area.tag_config("color", foreground=color)
            
    def choose_bg_color(self):
        color = colorchooser.askcolor(initialcolor=self.current_bgcolor)[1]
        if color:
            self.current_bgcolor = color
            self.text_area.tag_add("bgcolor", tk.SEL_FIRST, tk.SEL_LAST)
            self.text_area.tag_config("bgcolor", background=color)
            
    def choose_font(self):
        font_dialog = tk.Toplevel(self.root)
        font_dialog.title("Choose Font")
        
        # Font family
        tk.Label(font_dialog, text="Font:").grid(row=0, column=0, sticky="e")
        font_family_var = tk.StringVar(value=self.current_font_family)
        font_family_menu = tk.OptionMenu(
            font_dialog, font_family_var, *sorted(font.families())
        )
        font_family_menu.grid(row=0, column=1, sticky="ew")
        
        # Font size
        tk.Label(font_dialog, text="Size:").grid(row=1, column=0, sticky="e")
        font_size_var = tk.IntVar(value=self.current_font_size)
        font_size_spinbox = tk.Spinbox(
            font_dialog, from_=8, to=72, textvariable=font_size_var
        )
        font_size_spinbox.grid(row=1, column=1, sticky="ew")
        
        # Sample text
        sample_text = tk.Text(font_dialog, height=3, width=20)
        sample_text.grid(row=2, column=0, columnspan=2, pady=10)
        sample_text.insert(tk.END, "Sample Text")
        
        def update_sample(event=None):
            sample_font = font.Font(
                family=font_family_var.get(),
                size=font_size_var.get()
            )
            sample_text.config(font=sample_font)
            
        font_family_var.trace("w", lambda *args: update_sample())
        font_size_var.trace("w", lambda *args: update_sample())
        update_sample()
        
        def apply_font():
            self.current_font_family = font_family_var.get()
            self.current_font_size = font_size_var.get()
            self.update_font()
            font_dialog.destroy()
            
        tk.Button(font_dialog, text="Apply", command=apply_font).grid(row=3, column=0, columnspan=2)
        
    def show_about(self):
        messagebox.showinfo(
            "About",
            "Simple Word Processor\n\n"
            "A basic text editor with formatting features\n"
            "Created using Python and Tkinter"
        )

if __name__ == "__main__":
    root = tk.Tk()
    app = WordProcessor(root)
    root.mainloop()