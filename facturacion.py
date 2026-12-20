import tkinter as tk
from tkinter import messagebox, filedialog
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from datetime import datetime

class InvoiceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Generador de Factura")
        self.root.geometry("800x500")  # Tamaño aumentado para acomodar los elementos
        self.root.configure(bg="#f2f2f2")

        # Crear el marco principal
        self.frame = tk.Frame(self.root, padx=10, pady=10, bg="#f2f2f2")
        self.frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        # Información del negocio
        self.business_info_frame = tk.Frame(self.frame, bg="#e0e0e0", padx=10, pady=10)
        self.business_info_frame.grid(row=0, column=0, sticky=tk.W, pady=5, padx=5)

        tk.Label(self.business_info_frame, text="Nombre del Negocio:", bg="#e0e0e0", anchor='w', font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.business_name_entry = tk.Entry(self.business_info_frame, width=30, font=("Arial", 10), state='readonly')
        self.business_name_entry.insert(0, "LCB COMPUTER")
        self.business_name_entry.grid(row=0, column=1, pady=5)

        tk.Label(self.business_info_frame, text="Nombre del Cajero:", bg="#e0e0e0", anchor='w', font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.cashier_name_entry = tk.Entry(self.business_info_frame, width=30, font=("Arial", 10))
        self.cashier_name_entry.grid(row=1, column=1, pady=5)

        # Información del cliente
        self.client_info_frame = tk.Frame(self.frame, bg="#e0e0e0", padx=10, pady=10)
        self.client_info_frame.grid(row=1, column=0, sticky=tk.W, pady=5, padx=5)

        tk.Label(self.client_info_frame, text="Nombre del Cliente:", bg="#e0e0e0", anchor='w', font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.client_name_entry = tk.Entry(self.client_info_frame, width=30, font=("Arial", 10))
        self.client_name_entry.grid(row=0, column=1, pady=5)

        tk.Label(self.client_info_frame, text="Correo del Cliente:", bg="#e0e0e0", anchor='w', font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.client_email_entry = tk.Entry(self.client_info_frame, width=30, font=("Arial", 10))
        self.client_email_entry.grid(row=1, column=1, pady=5)

        # Información del producto
        self.product_frame = tk.LabelFrame(self.frame, text="Información del Producto", padx=10, pady=10, bg="#e0e0e0", font=("Arial", 10))
        self.product_frame.grid(row=2, column=0, sticky=tk.W, pady=5, padx=5)

        tk.Label(self.product_frame, text="Producto:", bg="#e0e0e0", anchor='w', font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.product_entry = tk.Entry(self.product_frame, width=30, font=("Arial", 10))
        self.product_entry.grid(row=0, column=1, pady=5)

        tk.Label(self.product_frame, text="Cantidad:", bg="#e0e0e0", anchor='w', font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.quantity_entry = tk.Entry(self.product_frame, width=15, font=("Arial", 10))
        self.quantity_entry.grid(row=1, column=1, pady=5)

        tk.Label(self.product_frame, text="Precio:", bg="#e0e0e0", anchor='w', font=("Arial", 10)).grid(row=2, column=0, sticky=tk.W, pady=5)
        self.price_entry = tk.Entry(self.product_frame, width=15, font=("Arial", 10))
        self.price_entry.grid(row=2, column=1, pady=5)

        # Descuentos
        self.discount_frame = tk.LabelFrame(self.frame, text="Descuento", padx=10, pady=10, bg="#e0e0e0", font=("Arial", 10))
        self.discount_frame.grid(row=3, column=0, sticky=tk.W, pady=5, padx=5)

        tk.Label(self.discount_frame, text="¿Descuento? (si/no):", bg="#e0e0e0", anchor='w', font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.discount_input = tk.Entry(self.discount_frame, width=15, font=("Arial", 10))
        self.discount_input.grid(row=0, column=1, pady=5)

        tk.Label(self.discount_frame, text="Porcentaje de Descuento:", bg="#e0e0e0", anchor='w', font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.discount_percentage_entry = tk.Entry(self.discount_frame, width=15, font=("Arial", 10))
        self.discount_percentage_entry.grid(row=1, column=1, pady=5)
        self.discount_percentage_entry.grid_forget()  # Ocultar inicialmente

        # Método de pago
        self.payment_frame = tk.LabelFrame(self.frame, text="Método de Pago", padx=10, pady=10, bg="#e0e0e0", font=("Arial", 10))
        self.payment_frame.grid(row=4, column=0, sticky=tk.W, pady=5, padx=5)

        tk.Label(self.payment_frame, text="Método de Pago:", bg="#e0e0e0", anchor='w', font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.payment_method_entry = tk.Entry(self.payment_frame, width=15, font=("Arial", 10))
        self.payment_method_entry.grid(row=0, column=1, pady=5)

        tk.Label(self.payment_frame, text="Monto en Efectivo:", bg="#e0e0e0", anchor='w', font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.cash_entry = tk.Entry(self.payment_frame, width=15, font=("Arial", 10))
        self.cash_entry.grid(row=1, column=1, pady=5)
        self.cash_entry.grid_forget()  # Ocultar inicialmente

        # Anotaciones
        self.notes_frame = tk.Frame(self.frame, bg="#e0e0e0", padx=10, pady=10)
        self.notes_frame.grid(row=0, column=1, rowspan=5, sticky=tk.N+tk.S+tk.E+tk.W, padx=5)

        tk.Label(self.notes_frame, text="Anotaciones:", bg="#e0e0e0", anchor='w', font=("Arial", 10)).pack(anchor='w', pady=5)
        self.notes_text = tk.Text(self.notes_frame, height=20, width=30, font=("Arial", 10))
        self.notes_text.pack()

        # Botones
        self.generate_button = tk.Button(self.frame, text="Generar Factura", command=self.generate_invoice, bg="#4CAF50", fg="white", font=("Arial", 12), padx=10, pady=5)
        self.generate_button.grid(row=5, column=0, pady=10, sticky=tk.W)

        self.print_button = tk.Button(self.frame, text="Imprimir Factura", command=self.print_invoice, bg="#2196F3", fg="white", font=("Arial", 12), padx=10, pady=5)
        self.print_button.grid(row=5, column=0, pady=10, sticky=tk.E)

        self.pdf_button = tk.Button(self.frame, text="Guardar como PDF", command=self.save_as_pdf, bg="#FFC107", fg="black", font=("Arial", 12), padx=10, pady=5)
        self.pdf_button.grid(row=5, column=0, pady=10, sticky=tk.E)

    def generate_invoice(self):
        # Obtener los datos de las entradas
        product = self.product_entry.get()
        cashier_name = self.cashier_name_entry.get()
        business_name = self.business_name_entry.get()
        client_name = self.client_name_entry.get()
        client_email = self.client_email_entry.get()
        notes = self.notes_text.get("1.0", tk.END).strip()

        try:
            quantity = int(self.quantity_entry.get())
            price = float(self.price_entry.get())
        except ValueError:
            messagebox.showwarning("Advertencia", "Cantidad y precio deben ser números válidos")
            return

        discount_input = self.discount_input.get().strip().lower()
        if discount_input == 'si':
            self.discount_percentage_entry.grid(row=1, column=1, pady=5)  # Mostrar el campo de descuento
            try:
                discount = float(self.discount_percentage_entry.get())
            except ValueError:
                messagebox.showwarning("Advertencia", "Porcentaje de descuento inválido")
                return
        else:
            discount = 0
            self.discount_percentage_entry.grid_forget()  # Ocultar el campo de descuento

        payment_method = self.payment_method_entry.get().strip().lower()

        # Cálculos
        subtotal = quantity * price
        discount_amount = subtotal * (discount / 100)
        subtotal_con_descuento = subtotal - discount_amount
        iva = 0.13
        total_iva = subtotal_con_descuento * iva
        totalprecio = subtotal_con_descuento + total_iva

        result = (
            f"\nDatos de la Factura:\n"
            f"Nombre del Negocio: {business_name}\n"
            f"Nombre del Cajero: {cashier_name}\n"
            f"Nombre del Cliente: {client_name}\n"
            f"Correo del Cliente: {client_email}\n"
            f"Producto: {product}\n"
            f"Cantidad: {quantity}\n"
            f"Precio unitario: {price:.2f}\n"
            f"Subtotal: {subtotal:.2f}\n"
            f"Descuento aplicado: {discount_amount:.2f}\n"
            f"Subtotal con descuento: {subtotal_con_descuento:.2f}\n"
            f"IVA (13%): {total_iva:.2f}\n"
            f"Total a pagar: {totalprecio:.2f}\n"
            f"Notas: {notes}\n"
        )

        if payment_method == 'efectivo':
            self.cash_entry.grid(row=1, column=1, pady=5)  # Mostrar el campo de efectivo
            try:
                cash_amount = float(self.cash_entry.get())
                if cash_amount < totalprecio:
                    messagebox.showwarning("Advertencia", "El monto en efectivo es menor que el total a pagar")
                    return
                change = cash_amount - totalprecio
                result += f"Pago en efectivo: {cash_amount:.2f}\nCambio: {change:.2f}\n"
            except ValueError:
                messagebox.showwarning("Advertencia", "Monto en efectivo inválido")
                return

        result += "\nLCB COMPUTER...FULL POTENTIAL"

        messagebox.showinfo("Factura Generada", result)

    def print_invoice(self):
        # Llama a la función de generación de factura y luego envíala a la impresora
        self.generate_invoice()

    def save_as_pdf(self):
        # Obtener los datos de las entradas
        product = self.product_entry.get()
        cashier_name = self.cashier_name_entry.get()
        business_name = self.business_name_entry.get()
        client_name = self.client_name_entry.get()
        client_email = self.client_email_entry.get()
        notes = self.notes_text.get("1.0", tk.END).strip()

        try:
            quantity = int(self.quantity_entry.get())
            price = float(self.price_entry.get())
        except ValueError:
            messagebox.showwarning("Advertencia", "Cantidad y precio deben ser números válidos")
            return

        discount_input = self.discount_input.get().strip().lower()
        if discount_input == 'si':
            self.discount_percentage_entry.grid(row=1, column=1, pady=5)  # Mostrar el campo de descuento
            try:
                discount = float(self.discount_percentage_entry.get())
            except ValueError:
                messagebox.showwarning("Advertencia", "Porcentaje de descuento inválido")
                return
        else:
            discount = 0
            self.discount_percentage_entry.grid_forget()  # Ocultar el campo de descuento

        payment_method = self.payment_method_entry.get().strip().lower()

        # Cálculos
        subtotal = quantity * price
        discount_amount = subtotal * (discount / 100)
        subtotal_con_descuento = subtotal - discount_amount
        iva = 0.13
        total_iva = subtotal_con_descuento * iva
        totalprecio = subtotal_con_descuento + total_iva

        result = (
            f"\nDatos de la Factura:\n"
            f"Nombre del Negocio: {business_name}\n"
            f"Nombre del Cajero: {cashier_name}\n"
            f"Nombre del Cliente: {client_name}\n"
            f"Correo del Cliente: {client_email}\n"
            f"Producto: {product}\n"
            f"Cantidad: {quantity}\n"
            f"Precio unitario: {price:.2f}\n"
            f"Subtotal: {subtotal:.2f}\n"
            f"Descuento aplicado: {discount_amount:.2f}\n"
            f"Subtotal con descuento: {subtotal_con_descuento:.2f}\n"
            f"IVA (13%): {total_iva:.2f}\n"
            f"Total a pagar: {totalprecio:.2f}\n"
            f"Notas: {notes}\n"
        )

        if payment_method == 'efectivo':
            self.cash_entry.grid(row=1, column=1, pady=5)  # Mostrar el campo de efectivo
            try:
                cash_amount = float(self.cash_entry.get())
                if cash_amount < totalprecio:
                    messagebox.showwarning("Advertencia", "El monto en efectivo es menor que el total a pagar")
                    return
                change = cash_amount - totalprecio
                result += f"Pago en efectivo: {cash_amount:.2f}\nCambio: {change:.2f}\n"
            except ValueError:
                messagebox.showwarning("Advertencia", "Monto en efectivo inválido")
                return

        result += "\nLCB COMPUTER"

        # Pedir al usuario que seleccione la carpeta y nombre del archivo
        file_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF files", "*.pdf")], title="Guardar como PDF")
        if not file_path:
            return  # El usuario canceló el diálogo de guardar

        # Crear PDF
        c = canvas.Canvas(file_path, pagesize=letter)
        width, height = letter

        # Escribir el texto en el PDF
        text = c.beginText(40, height - 40)
        text.setFont("Helvetica", 12)
        for line in result.split('\n'):
            text.textLine(line)
        c.drawText(text)
        c.save()

        messagebox.showinfo("Factura Guardada", f"Factura guardada como {file_path}")

if __name__ == "__main__":
    root = tk.Tk()
    app = InvoiceApp(root)
    root.mainloop()
