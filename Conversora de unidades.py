import tkinter as tk
from tkinter import ttk, messagebox
import math

class UnitConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Conversor de Unidades")

        # Configuración de colores
        self.light_mode = {
            'bg': '#FFFFFF',
            'fg': '#000000',
            'button': '#DDDDDD',
            'highlight': '#CCCCCC'
        }

        self.dark_mode = {
            'bg': '#333333',
            'fg': '#FFFFFF',
            'button': '#555555',
            'highlight': '#444444'
        }

        self.current_mode = self.light_mode

        # Crear marco para la interfaz
        self.main_frame = tk.Frame(root, bg=self.current_mode['bg'])
        self.main_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)

        # Botones para cambiar modo
        self.mode_button = tk.Button(self.main_frame, text="Modo Oscuro", command=self.toggle_mode, bg=self.current_mode['button'])
        self.mode_button.pack(pady=10)

        # Botón para cambiar sistema de medición
        self.system_button = tk.Button(self.main_frame, text="Cambiar a Sistema Inglés", command=self.toggle_system, bg=self.current_mode['button'])
        self.system_button.pack(pady=10)

        # Tipo de unidad
        self.unit_type = tk.StringVar(value="Tiempo")
        self.measurement_system = tk.StringVar(value="SI")

        # Menú para seleccionar tipo de unidad
        self.unit_menu = tk.OptionMenu(self.main_frame, self.unit_type, "Tiempo", "Peso", "Altura", "Temperatura", "Ángulo")
        self.unit_menu.pack(pady=10)

        # Entradas y botones para conversiones
        self.input_label = tk.Label(self.main_frame, text="Valor:", bg=self.current_mode['bg'], fg=self.current_mode['fg'])
        self.input_label.pack(pady=5)

        self.input_entry = tk.Entry(self.main_frame, bg=self.current_mode['highlight'], fg=self.current_mode['fg'])
        self.input_entry.pack(pady=5)

        self.output_label = tk.Label(self.main_frame, text="Resultado:", bg=self.current_mode['bg'], fg=self.current_mode['fg'])
        self.output_label.pack(pady=5)

        self.output_entry = tk.Entry(self.main_frame, bg=self.current_mode['highlight'], fg=self.current_mode['fg'])
        self.output_entry.pack(pady=5)

        # Botones para conversiones específicas
        self.convert_button_frame = tk.Frame(self.main_frame, bg=self.current_mode['bg'])
        self.convert_button_frame.pack(pady=10)

        # Botones para unidades
        self.time_buttons = self.create_buttons(["Segundos", "Minutos", "Horas"])
        self.weight_buttons = self.create_buttons(["Kilogramos", "Gramos", "Miligramos", "Libras", "Onzas"])
        self.height_buttons = self.create_buttons(["Metros", "Centímetros", "Pulgadas", "Pies"])
        self.temperature_buttons = self.create_buttons(["Celsius", "Fahrenheit", "Kelvin"])
        self.angle_buttons = self.create_buttons(["Grados", "Radianes"])

        self.smiley_label = tk.Label(self.main_frame, text="😊", font=("Arial", 40), bg=self.current_mode['bg'], fg=self.current_mode['fg'])
        self.smiley_label.pack(pady=20)

        self.unit_buttons = {
            "Tiempo": self.time_buttons,
            "Peso": self.weight_buttons,
            "Altura": self.height_buttons,
            "Temperatura": self.temperature_buttons,
            "Ángulo": self.angle_buttons
        }

        self.unit_type.trace("w", self.update_buttons)

        self.update_buttons()

    def create_buttons(self, units):
        """ Crea un conjunto de botones para una lista de unidades """
        button_frame = tk.Frame(self.convert_button_frame, bg=self.current_mode['bg'])
        for unit in units:
            button = tk.Button(button_frame, text=f"De a {unit}", command=lambda u=unit: self.set_conversion(u), bg=self.current_mode['button'])
            button.pack(side=tk.LEFT, padx=5)
        button_frame.pack()
        return button_frame

    def toggle_mode(self):
        """ Alterna entre modo claro y oscuro """
        if self.current_mode == self.light_mode:
            self.current_mode = self.dark_mode
            self.mode_button.config(text="Modo Claro")
        else:
            self.current_mode = self.light_mode
            self.mode_button.config(text="Modo Oscuro")

        # Actualizar colores en la interfaz
        self.update_colors()

    def toggle_system(self):
        """ Alterna entre el sistema SI y el sistema Inglés """
        if self.measurement_system.get() == "SI":
            self.measurement_system.set("Inglés")
            self.system_button.config(text="Cambiar a Sistema SI")
        else:
            self.measurement_system.set("SI")
            self.system_button.config(text="Cambiar a Sistema Inglés")

        # Actualizar botones de conversión
        self.update_buttons()

    def update_colors(self):
        """ Actualiza los colores de la interfaz """
        self.main_frame.config(bg=self.current_mode['bg'])
        self.input_entry.config(bg=self.current_mode['highlight'], fg=self.current_mode['fg'])
        self.output_entry.config(bg=self.current_mode['highlight'], fg=self.current_mode['fg'])
        self.smiley_label.config(bg=self.current_mode['bg'], fg=self.current_mode['fg'])
        for button in self.convert_button_frame.winfo_children():
            button.config(bg=self.current_mode['button'], fg=self.current_mode['fg'])
        for unit_frame in self.unit_buttons.values():
            unit_frame.config(bg=self.current_mode['bg'])
        for widget in self.main_frame.winfo_children():
            if isinstance(widget, tk.Button):
                widget.config(bg=self.current_mode['button'], fg=self.current_mode['fg'])
            elif isinstance(widget, tk.Label):
                widget.config(bg=self.current_mode['bg'], fg=self.current_mode['fg'])

    def update_buttons(self, *args):
        """ Actualiza los botones visibles según el tipo de unidad seleccionado """
        selected_type = self.unit_type.get()

        # Oculta todos los conjuntos de botones
        for buttons in self.unit_buttons.values():
            buttons.pack_forget()

        # Muestra el conjunto de botones del tipo de unidad seleccionado
        if selected_type in self.unit_buttons:
            self.unit_buttons[selected_type].pack(pady=10)

    def set_conversion(self, unit):
        """ Configura la conversión según la unidad seleccionada """
        conversion_functions = {
            "Tiempo": self.convert_time,
            "Peso": self.convert_weight,
            "Altura": self.convert_height,
            "Temperatura": self.convert_temperature,
            "Ángulo": self.convert_angle
        }
        selected_type = self.unit_type.get()
        self.convert_function = conversion_functions.get(selected_type)
        self.unit_to_convert = unit
        self.convert()

    def convert(self):
        """ Realiza la conversión basada en el tipo de unidad seleccionado """
        value = self.input_entry.get()
        try:
            value = float(value)
        except ValueError:
            messagebox.showwarning("Advertencia", "Introduce un valor numérico válido.")
            return

        if hasattr(self, 'convert_function'):
            result = self.convert_function(value)
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, result)

    def convert_time(self, value):
        """ Convierte tiempo en diferentes unidades """
        if self.unit_to_convert == "Segundos":
            result = f"{value} segundos = {value / 60:.2f} minutos = {value / 3600:.2f} horas"
        elif self.unit_to_convert == "Minutos":
            result = f"{value} minutos = {value * 60:.2f} segundos = {value / 60:.2f} horas"
        elif self.unit_to_convert == "Horas":
            result = f"{value} horas = {value * 3600:.2f} segundos = {value * 60:.2f} minutos"
        return result

    def convert_weight(self, value):
        """ Convierte peso en diferentes unidades """
        if self.measurement_system.get() == "SI":
            if self.unit_to_convert == "Kilogramos":
                result = f"{value} kg = {value * 1000:.2f} gramos = {value * 1e6:.2f} miligramos"
            elif self.unit_to_convert == "Gramos":
                result = f"{value} gramos = {value / 1000:.2f} kg = {value * 1000:.2f} miligramos"
            elif self.unit_to_convert == "Miligramos":
                result = f"{value} miligramos = {value / 1e6:.2f} kg = {value / 1000:.2f} gramos"
            elif self.unit_to_convert == "Libras":
                result = f"{value} libras = {value * 0.453592:.2f} kg = {value * 453.592:.2f} gramos"
            elif self.unit_to_convert == "Onzas":
                result = f"{value} onzas = {value * 0.0283495:.2f} kg = {value * 28.3495:.2f} gramos"
        else:  # Sistema Inglés
            if self.unit_to_convert == "Libras":
                result = f"{value} libras = {value * 16:.2f} onzas"
            elif self.unit_to_convert == "Onzas":
                result = f"{value} onzas = {value / 16:.2f} libras"
        return result

    def convert_height(self, value):
        """ Convierte altura en diferentes unidades """
        if self.measurement_system.get() == "SI":
            if self.unit_to_convert == "Metros":
                result = f"{value} m = {value * 100:.2f} cm = {value * 39.3701:.2f} pulgadas"
            elif self.unit_to_convert == "Centímetros":
                result = f"{value} cm = {value / 100:.2f} m = {value / 2.54:.2f} pulgadas"
            elif self.unit_to_convert == "Pulgadas":
                result = f"{value} pulgadas = {value * 2.54:.2f} cm = {value * 0.0254:.2f} m"
        else:  # Sistema Inglés
            if self.unit_to_convert == "Pies":
                result = f"{value} pies = {value * 12:.2f} pulgadas"
            elif self.unit_to_convert == "Pulgadas":
                result = f"{value} pulgadas = {value / 12:.2f} pies"
        return result

    def convert_temperature(self, value):
        """ Convierte temperatura en diferentes unidades """
        if self.unit_to_convert == "Celsius":
            result = f"{value} °C = {value * 9/5 + 32:.2f} °F = {value + 273.15:.2f} K"
        elif self.unit_to_convert == "Fahrenheit":
            result = f"{value} °F = {(value - 32) * 5/9:.2f} °C = {(value - 32) * 5/9 + 273.15:.2f} K"
        elif self.unit_to_convert == "Kelvin":
            result = f"{value} K = {value - 273.15:.2f} °C = {(value - 273.15) * 9/5 + 32:.2f} °F"
        return result

    def convert_angle(self, value):
        """ Convierte ángulos entre grados y radianes """
        if self.unit_to_convert == "Grados":
            result = f"{value} grados = {math.radians(value):.2f} radianes"
        elif self.unit_to_convert == "Radianes":
            result = f"{value} radianes = {math.degrees(value):.2f} grados"
        return result

if __name__ == "__main__":
    root = tk.Tk()
    app = UnitConverterApp(root)
    root.geometry("500x800")  # Ajusta el tamaño inicial de la ventana
    root.mainloop()
