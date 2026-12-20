from datetime import datetime
from fpdf import FPDF
import tkinter as tk
from tkinter import messagebox, ttk, filedialog
import csv
import os

# Definición de la clase Facturero
class Facturero:
    def __init__(self, cajero, cliente=None, impuestos=13, descuento=0, anotaciones=""):
        self.cajero = cajero
        self.cliente = cliente if cliente else "Cliente no especificado"
        self.fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.productos = []
        self.impuestos = impuestos
        self.descuento = descuento
        self.anotaciones = anotaciones

    def agregar_producto(self, nombre, precio, cantidad=1, descripcion="", categoria=""):
        producto = {
            'nombre': nombre, 
            'precio': precio, 
            'cantidad': cantidad,
            'descripcion': descripcion,
            'categoria': categoria
        }
        self.productos.append(producto)

    def calcular_total(self):
        subtotal = sum(p['precio'] * p['cantidad'] for p in self.productos)
        descuento_aplicado = subtotal * (self.descuento / 100)
        impuestos_aplicados = (subtotal - descuento_aplicado) * (self.impuestos / 100)
        total = subtotal - descuento_aplicado + impuestos_aplicados
        return total

    def generar_pdf(self, filename='factura.pdf'):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font('Arial', 'B', 16)
        pdf.cell(200, 10, f'Factura para: {self.cliente}', ln=True, align='C')
        pdf.set_font('Arial', '', 12)
        pdf.cell(200, 10, f'Cajero: {self.cajero}', ln=True, align='C')
        pdf.cell(200, 10, f'Fecha: {self.fecha}', ln=True, align='C')
        pdf.cell(200, 10, f'Impuestos: {self.impuestos}%, Descuento: {self.descuento}%', ln=True, align='C')
        pdf.cell(200, 10, f'Anotaciones: {self.anotaciones}', ln=True, align='C')
        pdf.ln(10)
        
        # Añadir productos
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(30, 10, 'Producto', 1)
        pdf.cell(30, 10, 'Precio', 1)
        pdf.cell(20, 10, 'Cant.', 1)
        pdf.cell(50, 10, 'Categoria', 1)
        pdf.cell(60, 10, 'Descripcion', 1)
        pdf.cell(30, 10, 'Total', 1)
        pdf.ln()
        
        pdf.set_font('Arial', '', 12)
        for p in self.productos:
            pdf.cell(30, 10, p['nombre'], 1)
            pdf.cell(30, 10, f"${p['precio']:.2f}", 1)
            pdf.cell(20, 10, str(p['cantidad']), 1)
            pdf.cell(50, 10, p['categoria'], 1)
            pdf.cell(60, 10, p['descripcion'], 1)
            pdf.cell(30, 10, f"${p['precio'] * p['cantidad']:.2f}", 1)
            pdf.ln()
        
        total = self.calcular_total()
        pdf.ln(10)
        pdf.cell(200, 10, f'Total a pagar: ${total:.2f}', ln=True, align='C')
        pdf.output(filename)
        print(f"PDF generado como {filename}")

# Variables globales
facturas = []
inventario = []

# Funciones de interfaz
def agregar_producto():
    nombre = entry_nombre.get()
    precio = float(entry_precio.get())
    cantidad = int(entry_cantidad.get())
    descripcion = entry_descripcion.get()
    categoria = entry_categoria.get()
    factura.agregar_producto(nombre, precio, cantidad, descripcion, categoria)
    messagebox.showinfo("Producto agregado", f"Producto '{nombre}' agregado exitosamente.")
    entry_nombre.delete(0, tk.END)
    entry_precio.delete(0, tk.END)
    entry_cantidad.delete(0, tk.END)
    entry_descripcion.delete(0, tk.END)
    entry_categoria.delete(0, tk.END)

def generar_pdf():
    filename = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF files", "*.pdf")])
    if filename:
        factura.generar_pdf(filename)
        messagebox.showinfo("PDF Generado", f"La factura ha sido guardada como PDF en {filename}.")
        facturas.append({
            'cliente': factura.cliente,
            'fecha': factura.fecha,
            'total': factura.calcular_total(),
            'archivo': filename
        })
        actualizar_historial()

def actualizar_historial(filtro=""):
    for i in tree_historial.get_children():
        tree_historial.delete(i)
    for f in facturas:
        if filtro.lower() in f['cliente'].lower() or filtro in f['fecha']:
            tree_historial.insert('', 'end', values=(f['cliente'], f['fecha'], f['total'], f['archivo']))

def cargar_catalogo():
    filepath = 'catalogo.csv'  # Cargar automáticamente desde este archivo
    if os.path.exists(filepath):
        with open(filepath, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                inventario.append({
                    'nombre': row['nombre'],
                    'precio': float(row['precio']),
                    'cantidad': int(row['cantidad']),
                    'descripcion': row['descripcion'],
                    'categoria': row['categoria']
                })
            actualizar_inventario()
    else:
        messagebox.showerror("Error", f"No se encontró el archivo {filepath}. Verifica el archivo.")

def actualizar_inventario():
    for i in tree_inventario.get_children():
        tree_inventario.delete(i)
    for p in inventario:
        tree_inventario.insert('', 'end', values=(p['nombre'], p['precio'], p['cantidad'], p['categoria'], p['descripcion']))

def crear_factura():
    global factura
    cajero = entry_cajero.get()
    cliente = entry_cliente.get()
    descuento = float(entry_descuento.get() or 0)
    anotaciones = entry_anotaciones.get("1.0", tk.END)
    impuestos = impuesto_seleccionado.get()
    
    factura = Facturero(cajero=cajero, cliente=cliente, impuestos=impuestos, descuento=descuento, anotaciones=anotaciones)
    messagebox.showinfo("Factura Creada", "La factura ha sido creada exitosamente.")

def buscar_historial(event):
    filtro = entry_buscar.get()
    actualizar_historial(filtro)

# Crear ventana
ventana = tk.Tk()
ventana.title("Facturero")
ventana.geometry("800x600")
ventana.configure(bg="#2e2e2e")

# Crear pestañas
tab_control = ttk.Notebook(ventana)

# Pestaña de Facturación
tab_facturacion = ttk.Frame(tab_control)
tab_control.add(tab_facturacion, text="Facturación")

# Pestaña de Inventario
tab_inventario = ttk.Frame(tab_control)
tab_control.add(tab_inventario, text="Inventario")

# Pestaña de Historial
tab_historial = ttk.Frame(tab_control)
tab_control.add(tab_historial, text="Historial de Facturas")

tab_control.pack(expand=1, fill='both')

# --- Configuración de la pestaña de facturación ---
label_titulo = tk.Label(tab_facturacion, text="Sistema de Facturación", bg="#2e2e2e", fg="#d9d9d9", font=("Arial", 16, "bold"))
label_titulo.pack(pady=10)

frame = tk.Frame(tab_facturacion, bg="#3e3e3e", padx=10, pady=10)
frame.pack(padx=20, pady=10)

label_cajero = tk.Label(frame, text="Nombre del Cajero:", bg="#3e3e3e", fg="#d9d9d9")
label_cajero.grid(row=0, column=0, sticky="e")
entry_cajero = tk.Entry(frame)
entry_cajero.grid(row=0, column=1)

label_cliente = tk.Label(frame, text="Nombre del Cliente (Opcional):", bg="#3e3e3e", fg="#d9d9d9")
label_cliente.grid(row=1, column=0, sticky="e")
entry_cliente = tk.Entry(frame)
entry_cliente.grid(row=1, column=1)

label_descuento = tk.Label(frame, text="Descuento (%):", bg="#3e3e3e", fg="#d9d9d9")
label_descuento.grid(row=2, column=0, sticky="e")
entry_descuento = tk.Entry(frame)
entry_descuento.grid(row=2, column=1)

label_anotaciones = tk.Label(frame, text="Anotaciones:", bg="#3e3e3e", fg="#d9d9d9")
label_anotaciones.grid(row=3, column=0, sticky="ne")
entry_anotaciones = tk.Text(frame, width=30, height=4)
entry_anotaciones.grid(row=3, column=1)

label_impuestos = tk.Label(frame, text="Tipo de Impuestos:", bg="#3e3e3e", fg="#d9d9d9")
label_impuestos.grid(row=4, column=0, sticky="e")
impuesto_seleccionado = tk.DoubleVar(value=13)
combo_impuestos = ttk.Combobox(frame, textvariable=impuesto_seleccionado, values=[13, 4, 2], state="readonly")
combo_impuestos.grid(row=4, column=1)

btn_crear_factura = tk.Button(tab_facturacion, text="Crear Factura", command=crear_factura, bg="#0a74da", fg="white")
btn_crear_factura.pack(pady=5)

label_producto = tk.Label(tab_facturacion, text="Agregar Productos", bg="#2e2e2e", fg="#d9d9d9", font=("Arial", 14, "bold"))
label_producto.pack(pady=5)

frame_productos = tk.Frame(tab_facturacion, bg="#3e3e3e", padx=10, pady=10)
frame_productos.pack(padx=20, pady=10)

label_nombre = tk.Label(frame_productos, text="Nombre del Producto:", bg="#3e3e3e", fg="#d9d9d9")
label_nombre.grid(row=0, column=0, sticky="e")
entry_nombre = tk.Entry(frame_productos)
entry_nombre.grid(row=0, column=1)

label_precio = tk.Label(frame_productos, text="Precio:", bg="#3e3e3e", fg="#d9d9d9")
label_precio.grid(row=1, column=0, sticky="e")
entry_precio = tk.Entry(frame_productos)
entry_precio.grid(row=1, column=1)

label_cantidad = tk.Label(frame_productos, text="Cantidad:", bg="#3e3e3e", fg="#d9d9d9")
label_cantidad.grid(row=2, column=0, sticky="e")
entry_cantidad = tk.Entry(frame_productos)
entry_cantidad.grid(row=2, column=1)

label_descripcion = tk.Label(frame_productos, text="Descripción del Producto:", bg="#3e3e3e", fg="#d9d9d9")
label_descripcion.grid(row=3, column=0, sticky="e")
entry_descripcion = tk.Entry(frame_productos)
entry_descripcion.grid(row=3, column=1)

label_categoria = tk.Label(frame_productos, text="Categoría:", bg="#3e3e3e", fg="#d9d9d9")
label_categoria.grid(row=4, column=0, sticky="e")
entry_categoria = tk.Entry(frame_productos)
entry_categoria.grid(row=4, column=1)

btn_agregar = tk.Button(tab_facturacion, text="Agregar Producto", command=agregar_producto, bg="#0a74da", fg="white")
btn_agregar.pack(pady=5)

btn_pdf = tk.Button(tab_facturacion, text="Generar PDF", command=generar_pdf, bg="#0a74da", fg="white")
btn_pdf.pack(pady=5)

# --- Configuración de la pestaña de inventario ---
tree_inventario = ttk.Treeview(tab_inventario, columns=('nombre', 'precio', 'cantidad', 'categoria', 'descripcion'), show='headings')
tree_inventario.heading('nombre', text='Nombre')
tree_inventario.heading('precio', text='Precio')
tree_inventario.heading('cantidad', text='Cantidad')
tree_inventario.heading('categoria', text='Categoría')
tree_inventario.heading('descripcion', text='Descripción')
tree_inventario.pack(expand=True, fill='both')

# Carga automática del inventario
cargar_catalogo()

# --- Configuración de la pestaña de historial ---
label_buscar = tk.Label(tab_historial, text="Buscar Factura:", bg="#2e2e2e", fg="#d9d9d9")
label_buscar.pack(pady=5)
entry_buscar = tk.Entry(tab_historial)
entry_buscar.pack(pady=5)
entry_buscar.bind("<KeyRelease>", buscar_historial)

tree_historial = ttk.Treeview(tab_historial, columns=('cliente', 'fecha', 'total', 'archivo'), show='headings')
tree_historial.heading('cliente', text='Cliente')
tree_historial.heading('fecha', text='Fecha')
tree_historial.heading('total', text='Total')
tree_historial.heading('archivo', text='Archivo PDF')
tree_historial.pack(expand=True, fill='both')

# Ejecutar ventana
ventana.mainloop()
