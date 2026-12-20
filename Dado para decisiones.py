import tkinter as tk
import random

class DiceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lanzador de Dados")
        self.root.geometry("500x600")
        self.root.configure(bg="#F5DEB3")  # Dorado más pálido

        # Crear el marco principal
        self.frame = tk.Frame(self.root, bg="#F5DEB3")
        self.frame.pack(pady=20)

        # Crear el área para el dado
        self.dice_frame = tk.Frame(self.frame, bg="#F5DEB3")
        self.dice_frame.pack(pady=20)

        # Crear el dado visual
        self.dice_canvas = tk.Canvas(self.dice_frame, width=100, height=100, bg="red", bd=0, highlightthickness=0)
        self.dice_canvas.pack()

        # Crear el área de resultados del dado
        self.dice_result_label = tk.Label(self.frame, text="", font=("Arial", 60, "bold"), bg="#F5DEB3", fg="black")
        self.dice_result_label.pack(pady=20)

        # Crear el botón para lanzar el dado
        self.roll_button = tk.Button(self.frame, text="Lanzar Dado", font=("Arial", 16), bg="black", fg="#F5DEB3", command=self.roll_dice)
        self.roll_button.pack(pady=10)

        # Área para mostrar significados
        self.meaning_frame = tk.Frame(self.frame, bg="#F5DEB3")
        self.meaning_frame.pack(pady=10)

        self.meaning_labels = {}
        self.meaning_entries = {}
        meanings = ["Bailar", "Cantar", "Saltar", "Reír", "Girar", "Aplaudir"]
        for i in range(1, 7):
            tk.Label(self.meaning_frame, text=f"{i}: ", font=("Arial", 12), bg="#F5DEB3").grid(row=i-1, column=0, padx=5, pady=2, sticky=tk.W)
            entry = tk.Entry(self.meaning_frame, font=("Arial", 12), width=20)
            entry.grid(row=i-1, column=1, padx=5, pady=2)
            entry.insert(0, meanings[i-1])
            self.meaning_entries[i] = entry

        # Colores del arcoíris para los números del dado
        self.colors = {
            1: "#FF0000",   # Rojo
            2: "#FF7F00",   # Naranja
            3: "#FFFF00",   # Amarillo
            4: "#00FF00",   # Verde
            5: "#0000FF",   # Azul
            6: "#4B0082"    # Índigo
        }

        self.dice_sides = {i: self.dice_canvas.create_text(50, 50, text=str(i), font=("Arial", 40, "bold"), fill="white") for i in range(1, 7)}
        self.roll_dice()  # Lanzar el dado inicialmente para mostrar un resultado

    def roll_dice(self):
        # Generar un número aleatorio entre 1 y 6
        result = random.randint(1, 6)
        
        # Actualizar el texto del label y el color de fondo según el número
        self.dice_result_label.config(
            text=str(result),
            fg=self.colors[result]
        )
        
        # Mostrar el dado de color rojo con el número actual
        self.dice_canvas.delete("all")
        self.dice_canvas.create_rectangle(10, 10, 90, 90, fill="red", outline="black")
        self.dice_canvas.create_text(50, 50, text=str(result), font=("Arial", 40, "bold"), fill="white")

        # Actualizar el significado del número
        self.meaning_labels = {i: self.meaning_entries[i].get() for i in range(1, 7)}

if __name__ == "__main__":
    root = tk.Tk()
    app = DiceApp(root)
    root.mainloop()
