import datetime
import tkinter as tk
from tkinter import messagebox, ttk
from collections import Counter
from PIL import Image, ImageTk


# ==========================================
# CONFIGURACIÓN DE PRODUCTOS
# ==========================================
productos = {
    "Lechuga": {"precio": 150.00, "imagen_archivo": "manzana.png", "mostrar_nombre": "Manzana"},
    "Jugo": {"precio": 300.00, "imagen_archivo": "jugo.png", "mostrar_nombre": "Jugo Citric"},
    "Papas": {"precio": 250.00, "icono": "🥔", "mostrar_nombre": "Papas"},
    "Coca": {"precio": 200.00, "imagen_archivo": "sodapdf-converted (3).png", "mostrar_nombre": "Coca Cola"},
    "Helado": {"precio": 450.00, "imagen_archivo": "helado.png", "mostrar_nombre": "Helado"},
    "Vino": {"precio": 800.00, "icono": "🍷", "mostrar_nombre": "Vino"},
    "Cerveza": {"precio": 350.00, "imagen_archivo": "cerveza.png", "mostrar_nombre": "Cerveza Heineken"},
    "Agua": {"precio": 180.00, "icono": "💧", "mostrar_nombre": "Agua"},
    "Banana": {"precio": 220.00, "imagen_archivo": "banana.jpg", "mostrar_nombre": "Banana"}
}

class SupermercadoApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Caja Registradora Profesional")
        
        # Modo pantalla completa adaptivo
        self.root.attributes("-fullscreen", True)
        self.root.configure(bg="#ffffff") # Fondo principal blanco

        # Variables de estado
        self.total = 0.0
        self.dinero_ingresado = 0.0
        self.metodo_pago = tk.StringVar(value="Efectivo")
        self.items_comprados = []

        # Configuración del grid principal
        self.root.columnconfigure(0, weight=3) 
        self.root.columnconfigure(1, weight=2) 
        self.root.columnconfigure(2, weight=3) 
        self.root.rowconfigure(1, weight=1)

        # Referencias de imágenes
        self.imagenes_renderizadas = {}

        # ==========================================
        # HEADER (Barra Superior)
        # ==========================================
        header = tk.Frame(root, bg="#f5f5f5", height=65, bd=1, relief="groove") # Gris muy claro
        header.grid(row=0, column=0, columnspan=3, sticky="ew")
        header.pack_propagate(False)

        tk.Label(
            header,
            text=" 🖥️  SISTEMA DE CAJA REGISTRADORA PRO",
            font=("Segoe UI", 16, "bold"),
            fg="#00c853", # Verde oscuro legible
            bg="#f5f5f5"
        ).pack(side="left", padx=25)

        tk.Button(
            header,
            text="SALIR (ESC)",
            bg="#d32f2f", # Rojo estándar
            fg="white",
            font=("Segoe UI", 11, "bold"),
            bd=0,
            cursor="hand2",
            padx=20,
            command=root.destroy
        ).pack(side="right", padx=25, pady=12)

        self.root.bind("<Escape>", lambda e: root.destroy())

        # ==========================================
        # COLUMNA 1: PRODUCTOS DISPONIBLES
        # ==========================================
        col_productos = tk.Frame(root, bg="#ffffff", padx=20, pady=20)
        col_productos.grid(row=1, column=0, sticky="nsew")

        tk.Label(
            col_productos,
            text="Catálogo de Productos",
            bg="#ffffff",
            fg="#212121", # Texto casi negro
            font=("Segoe UI", 14, "bold")
        ).pack(anchor="w", pady=(0, 15))

        grid_prod = tk.Frame(col_productos, bg="#ffffff")
        grid_prod.pack(fill="both", expand=True)
        
        for i in range(3):
            grid_prod.columnconfigure(i, weight=1, uniform="prod_cols")

        for i, (nombre, info) in enumerate(productos.items()):
            grid_prod.rowconfigure(i // 3, weight=1, uniform="prod_rows")
            
            btn = tk.Button(
                grid_prod,
                font=("Segoe UI", 11, "bold"),
                bg="#f8f9fa", # Botones gris claro para contrastar con el fondo blanco
                fg="#212121",
                bd=1,
                relief="solid",
                highlightthickness=0,
                activebackground="#e2e6ea",
                activeforeground="#00c853",
                cursor="hand2",
                compound="top",
                command=lambda n=nombre, p=info["precio"]: self.agregar_producto(n, p)
            )

            if "imagen_archivo" in info:
                try:
                    img = Image.open(info["imagen_archivo"])
                    img = img.resize((75, 75), Image.Resampling.LANCZOS)
                    img_tk = ImageTk.PhotoImage(img)
                    self.imagenes_renderizadas[nombre] = img_tk
                    btn.config(image=img_tk, text=f"\n{info['mostrar_nombre']}\n${info['precio']:.2f}")
                except Exception:
                    btn.config(text=f"❓\n\n{info['mostrar_nombre']}\n${info['precio']:.2f}")
            else:
                btn.config(text=f"{info['icono']}\n\n{info['mostrar_nombre']}\n${info['precio']:.2f}")

            btn.grid(row=i // 3, column=i % 3, padx=6, pady=6, sticky="nsew")

        # ==========================================
        # COLUMNA 2: PROCESAR PAGO
        # ==========================================
        col_pago = tk.Frame(root, bg="#ffffff", padx=20, pady=20)
        col_pago.grid(row=1, column=1, sticky="nsew")

        frame_metodos = tk.LabelFrame(
            col_pago,
            text=" Medios de Pago ",
            fg="#00c853",
            bg="#ffffff",
            font=("Segoe UI", 12, "bold"),
            padx=15,
            pady=15
        )
        frame_metodos.pack(fill="both", expand=True)

        tamano_img_pago = (160, 65)
        try:
            self.img_efectivo = ImageTk.PhotoImage(Image.open("efectivo.png").resize((70, 70), Image.Resampling.LANCZOS))
            self.img_mp = ImageTk.PhotoImage(Image.open("mercado pago.png").resize((85, 65), Image.Resampling.LANCZOS))
            self.img_visa = ImageTk.PhotoImage(Image.open("visa.png").resize(tamano_img_pago, Image.Resampling.LANCZOS))
        except Exception as e:
            print(f"Aviso: Error cargando imágenes de pago ({e}).")
            self.img_efectivo, self.img_mp, self.img_visa = None, None, None

        self.btn_efectivo = tk.Button(
            frame_metodos, image=self.img_efectivo, text="  EFECTIVO",
            compound="left", font=("Segoe UI", 12, "bold"), bg="#f8f9fa", fg="#212121", bd=2, relief="solid",
            highlightcolor="#00c853", cursor="hand2", command=lambda: self.cambiar_metodo_pago("Efectivo")
        )
        self.btn_efectivo.pack(fill="x", pady=8)

        self.btn_mp = tk.Button(
            frame_metodos, image=self.img_mp, text="  MERCADO PAGO",
            compound="left", font=("Segoe UI", 12, "bold"), bg="#ffffff", fg="#212121", bd=1, relief="solid",
            cursor="hand2", command=lambda: self.cambiar_metodo_pago("Mercado Pago")
        )
        self.btn_mp.pack(fill="x", pady=8)

        self.btn_visa = tk.Button(
            frame_metodos, image=self.img_visa, text="  TARJETA VISA" if not self.img_visa else "",
            compound="left", font=("Segoe UI", 12, "bold"), bg="#ffffff", fg="#212121", bd=1, relief="solid",
            cursor="hand2", command=lambda: self.cambiar_metodo_pago("Tarjeta")
        )
        self.btn_visa.pack(fill="x", pady=8)

        self.panel_billetes = tk.Frame(frame_metodos, bg="#ffffff")
        self.panel_billetes.pack(fill="x", pady=(15, 0))

        tk.Label(
            self.panel_billetes, text="Ingreso de Efectivo:", 
            bg="#ffffff", fg="#212121", font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", pady=(0, 5))

        grid_billetes = tk.Frame(self.panel_billetes, bg="#ffffff")
        grid_billetes.pack(fill="x")
        
        billetes_valores = [100, 500, 1000, 2000, 5000]
        for idx, b in enumerate(billetes_valores):
            tk.Button(
                grid_billetes,
                text=f"${b}",
                font=("Segoe UI", 10, "bold"),
                bg="#f8f9fa",
                fg="#00c853",
                bd=1,
                relief="solid",
                height=2,
                cursor="hand2",
                command=lambda v=b: self.adicionar_dinero(v)
            ).grid(row=idx//3, column=idx%3, padx=4, pady=4, sticky="ew")
        grid_billetes.columnconfigure((0,1,2), weight=1)

        # ==========================================
        # COLUMNA 3: RESUMEN DE COMPRA Y TOTALES
        # ==========================================
        col_resumen = tk.Frame(root, bg="#f5f5f5", padx=25, pady=20, bd=1, relief="groove") # Panel lateral gris claro
        col_resumen.grid(row=1, column=2, sticky="nsew")

        tk.Label(
            col_resumen,
            text="Resumen del Ticket",
            font=("Segoe UI", 14, "bold"),
            bg="#f5f5f5",
            fg="#212121"
        ).pack(anchor="w", pady=(0, 10))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background="#ffffff",
            foreground="#212121",
            fieldbackground="#ffffff",
            rowheight=32,
            font=("Segoe UI", 11)
        )
        style.configure(
            "Treeview.Heading",
            background="#e0e0e0",
            foreground="#212121",
            font=("Segoe UI", 11, "bold")
        )

        self.tree = ttk.Treeview(col_resumen, columns=("Producto", "Precio"), show="headings")
        self.tree.heading("Producto", text="Ítem Detalle")
        self.tree.heading("Precio", text="Subtotal")
        self.tree.column("Producto", width=200, anchor="w")
        self.tree.column("Precio", width=100, anchor="e")
        self.tree.pack(fill="both", expand=True, pady=(0, 15))

        self.lbl_total = tk.Label(
            col_resumen, text="TOTAL: $0.00", 
            bg="#f5f5f5", fg="#00c853", font=("Segoe UI", 26, "bold")
        )
        self.lbl_total.pack(anchor="e")

        self.lbl_pagado = tk.Label(
            col_resumen, text="Efectivo Ingresado: $0.00", 
            bg="#f5f5f5", fg="#616161", font=("Segoe UI", 13)
        )
        self.lbl_pagado.pack(anchor="e", pady=(0, 25))

        frame_acciones = tk.Frame(col_resumen, bg="#f5f5f5")
        frame_acciones.pack(fill="x")

        tk.Button(
            frame_acciones, text="🗑️ ANULAR VENTA", bg="#e53935", fg="white",
            font=("Segoe UI", 11, "bold"), bd=0, height=2, cursor="hand2", command=self.limpiar_caja
        ).pack(side="left", fill="x", expand=True, padx=(0, 6))

        tk.Button(
            frame_acciones, text="✔ FINALIZAR COBRO", bg="#00c853", fg="white",
            font=("Segoe UI", 12, "bold"), bd=0, height=2, cursor="hand2", command=self.procesar_factura
        ).pack(side="right", fill="x", expand=True, padx=(6, 0))

    # ==========================================
    # LÓGICA DE CONTROL DE LA CAJA
    # ==========================================
    def cambiar_metodo_pago(self, metodo):
        self.metodo_pago.set(metodo)
        
        for btn in [self.btn_efectivo, self.btn_mp, self.btn_visa]:
            btn.config(relief="solid", bd=1, bg="#ffffff")

        if metodo == "Efectivo":
            self.btn_efectivo.config(relief="solid", bd=3, bg="#e2e6ea")
            self.panel_billetes.pack(fill="x", pady=(15, 0))
            self.lbl_pagado.config(text=f"Efectivo Ingresado: ${self.dinero_ingresado:.2f}")
        elif metodo == "Mercado Pago":
            self.btn_mp.config(relief="solid", bd=3, bg="#e2e6ea")
            self.panel_billetes.pack_forget()
            self.lbl_pagado.config(text="Validación vía: Mercado Pago")
        else:
            self.btn_visa.config(relief="solid", bd=3, bg="#e2e6ea")
            self.panel_billetes.pack_forget()
            self.lbl_pagado.config(text="Validación vía: Tarjeta Posnet")

    def agregar_producto(self, nombre, precio):
        self.items_comprados.append(nombre)
        self.total += precio
        self.sincronizar_interfaz_ticket()

    def adicionar_dinero(self, valor):
        if self.metodo_pago.get() == "Efectivo":
            self.dinero_ingresado += valor
            self.lbl_pagado.config(text=f"Efectivo Ingresado: ${self.dinero_ingresado:.2f}")

    def sincronizar_interfaz_ticket(self):
        for fila in self.tree.get_children():
            self.tree.delete(fila)

        contador = Counter(self.items_comprados)

        for prod_nombre, cantidad in contador.items():
            costo_base = productos[prod_nombre]["precio"]
            subtotal_item = costo_base * cantidad
            nombre_visible = productos[prod_nombre]["mostrar_nombre"]
            
            formato_texto = f"{nombre_visible} x{cantidad}" if cantidad > 1 else nombre_visible
            self.tree.insert("", "end", values=(formato_texto, f"${subtotal_item:.2f}"))

        self.lbl_total.config(text=f"TOTAL: ${self.total:.2f}")

    def limpiar_caja(self):
        self.total = 0.0
        self.dinero_ingresado = 0.0
        self.items_comprados.clear()
        for fila in self.tree.get_children():
            self.tree.delete(fila)
        self.lbl_total.config(text="TOTAL: $0.00")
        self.cambiar_metodo_pago("Efectivo")

    def procesar_factura(self):
        if not self.items_comprados:
            messagebox.showwarning("Caja Vacía", "Por favor cargue productos antes de cobrar.")
            return

        if self.metodo_pago.get() != "Efectivo":
            self.dinero_ingresado = self.total

        if self.dinero_ingresado < self.total:
            monto_faltante = self.total - self.dinero_ingresado
            messagebox.showerror("Monto Insuficiente", f"El pago no cubre el total.\nFaltan: ${monto_faltante:.2f}")
            return

        vuelto_caja = self.dinero_ingresado - self.total
        fecha_hora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        ticket_impreso = "===================================\n"
        ticket_impreso += "       FACTURA DE COMPRA CONSUMIDOR\n"
        ticket_impreso += "===================================\n\n"
        ticket_impreso += f"Fecha/Hora: {fecha_hora}\n"
        ticket_impreso += f"Medio Pago: {self.metodo_pago.get()}\n"
        ticket_impreso += "-----------------------------------\n"

        contador_items = Counter(self.items_comprados)
        total_articulos = 0

        for producto, cant in contador_items.items():
            total_articulos += cant
            monto_acumulado = productos[producto]["precio"] * cant
            nombre_visible = productos[producto]["mostrar_nombre"]
            
            linea_nombre = f"{nombre_visible} x{cant}" if cant > 1 else nombre_visible
            espaciado = " " * max(2, (24 - len(linea_nombre)))
            ticket_impreso += f"{linea_nombre}{espaciado}${monto_acumulado:8.2f}\n"

        ticket_impreso += "-----------------------------------\n"
        ticket_impreso += f"Cant. Artículos: {total_articulos}\n"
        ticket_impreso += f"TOTAL A PAGAR:   ${self.total:.2f}\n"
        ticket_impreso += f"Abonado:         ${self.dinero_ingresado:.2f}\n"
        ticket_impreso += f"Vuelto:          ${vuelto_caja:.2f}\n\n"
        ticket_impreso += "===================================\n"
        ticket_impreso += "     ¡Muchas gracias por elegirnos!\n"
        ticket_impreso += "==================================="

        messagebox.showinfo("Operación Exitosa", ticket_impreso)
        self.limpiar_caja()

if __name__ == "__main__":
    root = tk.Tk()
    app = SupermercadoApp(root)
    root.mainloop()