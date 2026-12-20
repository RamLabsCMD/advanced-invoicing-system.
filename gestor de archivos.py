import tkinter as tk
from tkinter import filedialog, messagebox
import os

class FileManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor de Archivos")

        # Color scheme
        self.bg_color = "#f0f8ff"
        self.button_color = "#87cefa"
        self.button_text_color = "#00008b"

        # Initialize interface
        self.create_main_frame()

    def create_main_frame(self):
        self.main_frame = tk.Frame(self.root, bg=self.bg_color)
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # Directory Listing
        self.dir_listbox = tk.Listbox(self.main_frame, width=50, height=15, bg="#ffffff", fg="#000000")
        self.dir_listbox.pack(padx=10, pady=10)

        self.update_directory_listing(os.getcwd())

        # Buttons
        self.create_button = tk.Button(self.main_frame, text="Crear Archivo", font=("Arial", 12), bg=self.button_color, fg=self.button_text_color, command=self.create_file)
        self.create_button.pack(pady=5)

        self.create_dir_button = tk.Button(self.main_frame, text="Crear Carpeta", font=("Arial", 12), bg=self.button_color, fg=self.button_text_color, command=self.create_directory)
        self.create_dir_button.pack(pady=5)

        self.delete_button = tk.Button(self.main_frame, text="Eliminar", font=("Arial", 12), bg="#ff6347", fg="#ffffff", command=self.delete_item)
        self.delete_button.pack(pady=5)

        self.rename_button = tk.Button(self.main_frame, text="Renombrar", font=("Arial", 12), bg=self.button_color, fg=self.button_text_color, command=self.rename_item)
        self.rename_button.pack(pady=5)

        self.back_button = tk.Button(self.main_frame, text="Regresar", font=("Arial", 12), bg="#ff6347", fg="#ffffff", command=self.root.quit)
        self.back_button.pack(pady=10)

        self.dir_listbox.bind('<Double-1>', self.on_item_double_click)

    def update_directory_listing(self, path):
        self.current_path = path
        self.dir_listbox.delete(0, tk.END)

        try:
            for item in os.listdir(path):
                full_path = os.path.join(path, item)
                if os.path.isdir(full_path):
                    self.dir_listbox.insert(tk.END, f"[DIR] {item}")
                else:
                    self.dir_listbox.insert(tk.END, f"[FILE] {item}")
        except PermissionError:
            messagebox.showerror("Error", "No se puede acceder a este directorio.")

    def create_file(self):
        filename = filedialog.asksaveasfilename(initialdir=self.current_path, title="Crear Archivo", defaultextension=".txt")
        if filename:
            try:
                with open(filename, 'w') as file:
                    pass
                self.update_directory_listing(self.current_path)
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo crear el archivo: {e}")

    def create_directory(self):
        dirname = filedialog.asksaveasfilename(initialdir=self.current_path, title="Crear Carpeta", filetypes=[("Directorio", "")], initialfile="new_folder")
        if dirname:
            try:
                os.makedirs(dirname, exist_ok=True)
                self.update_directory_listing(self.current_path)
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo crear la carpeta: {e}")

    def delete_item(self):
        selected = self.dir_listbox.curselection()
        if not selected:
            messagebox.showwarning("Advertencia", "Seleccione un archivo o carpeta para eliminar.")
            return

        item = self.dir_listbox.get(selected[0])
        item_name = item.split(' ', 1)[1]
        item_path = os.path.join(self.current_path, item_name)

        if messagebox.askyesno("Confirmación", f"¿Está seguro de que desea eliminar '{item_name}'?"):
            try:
                if os.path.isdir(item_path):
                    os.rmdir(item_path)
                else:
                    os.remove(item_path)
                self.update_directory_listing(self.current_path)
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo eliminar el archivo o carpeta: {e}")

    def rename_item(self):
        selected = self.dir_listbox.curselection()
        if not selected:
            messagebox.showwarning("Advertencia", "Seleccione un archivo o carpeta para renombrar.")
            return

        item = self.dir_listbox.get(selected[0])
        item_name = item.split(' ', 1)[1]
        item_path = os.path.join(self.current_path, item_name)

        new_name = filedialog.asksaveasfilename(initialdir=self.current_path, title="Renombrar Archivo/Carpeta", initialfile=item_name)
        if new_name:
            try:
                os.rename(item_path, new_name)
                self.update_directory_listing(self.current_path)
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo renombrar el archivo o carpeta: {e}")

    def on_item_double_click(self, event):
        selected = self.dir_listbox.curselection()
        if not selected:
            return

        item = self.dir_listbox.get(selected[0])
        item_name = item.split(' ', 1)[1]
        item_path = os.path.join(self.current_path, item_name)

        if os.path.isdir(item_path):
            self.update_directory_listing(item_path)

if __name__ == "__main__":
    root = tk.Tk()
    file_manager = FileManager(root)
    root.mainloop()
