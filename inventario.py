import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import sqlite3
import unicodedata
from datetime import datetime

# CONEXION A LA BASE DE DATOS

conexion = sqlite3.connect("inventario.db")
cursor = conexion.cursor()

# Tabla de productos
cursor.execute("""
CREATE TABLE IF NOT EXISTS productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    precio REAL NOT NULL,
    cantidad INTEGER NOT NULL
)
""")

# Tabla de ventas
cursor.execute("""
CREATE TABLE IF NOT EXISTS ventas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    producto_id INTEGER,
    nombre_producto TEXT NOT NULL,
    cantidad INTEGER NOT NULL,
    precio_unitario REAL NOT NULL,
    total REAL NOT NULL,
    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conexion.commit()



# CONFIGURACION DEL SISTEMA


usuario_correcto = "admin"
contrasena_correcta = "1234"

color_fondo = "#F1F5F9"
color_azul = "#2563EB"



# VENTANA PRINCIPAL

ventana = tk.Tk()
ventana.title("Sistema de Inventario")
ventana.configure(bg=color_fondo)

# Permitir cambiar el tamaño de la ventana
ventana.resizable(True, True)

# Maximizar automáticamente
def maximizar_ventana():
    try:
        ventana.state("zoomed")
    except tk.TclError:
        try:
            ventana.attributes("-zoomed", True)
        except tk.TclError:
            ancho = ventana.winfo_screenwidth()
            alto = ventana.winfo_screenheight()
            ventana.geometry(f"{ancho}x{alto}+0+0")

ventana.after(100, maximizar_ventana)



# FUNCION PARA NORMALIZAR TEXTO


def normalizar(texto):

    texto = texto.lower().strip()

    return "".join(
        caracter
        for caracter in unicodedata.normalize("NFD", texto)
        if unicodedata.category(caracter) != "Mn"
    )



# INICIO DE SESION


def iniciar_sesion():

    usuario = entrada_usuario.get()
    contrasena = entrada_contrasena.get()

    if usuario == usuario_correcto and contrasena == contrasena_correcta:

        ventana_login.destroy()
        abrir_inventario()

    else:

        messagebox.showerror(
            "Error",
            "Usuario o contraseña incorrectos"
        )



# INTERFAZ DEL LOGIN


ventana_login = tk.Frame(
    ventana,
    bg="white",
    padx=40,
    pady=30
)

ventana_login.place(
    relx=0.5,
    rely=0.5,
    anchor="center"
)

tk.Label(
    ventana_login,
    text="SISTEMA DE INVENTARIO",
    font=("Arial", 22, "bold"),
    bg="white",
    fg=color_azul
).pack(pady=15)

tk.Label(
    ventana_login,
    text="Iniciar sesión",
    font=("Arial", 14),
    bg="white"
).pack(pady=10)

tk.Label(
    ventana_login,
    text="Nombre de usuario",
    bg="white"
).pack(anchor="w")

entrada_usuario = tk.Entry(
    ventana_login,
    font=("Arial", 12),
    width=30
)

entrada_usuario.pack(pady=8)

tk.Label(
    ventana_login,
    text="Contraseña",
    bg="white"
).pack(anchor="w")

entrada_contrasena = tk.Entry(
    ventana_login,
    font=("Arial", 12),
    width=30,
    show="*"
)

entrada_contrasena.pack(pady=8)

tk.Button(
    ventana_login,
    text="ACCEDER",
    bg=color_azul,
    fg="white",
    font=("Arial", 12, "bold"),
    width=25,
    command=iniciar_sesion
).pack(pady=20)



# SISTEMA DE INVENTARIO


def abrir_inventario():

    ventana.title("Administracion de Inventario")
    ventana.resizable(True, True)

    # TITULO

    tk.Label(
        ventana,
        text="SISTEMA DE INVENTARIO",
        font=("Arial", 22, "bold"),
        bg=color_fondo,
        fg=color_azul
    ).pack(pady=15)

    # FORMULARIO DE PRODUCTOS

    formulario = tk.Frame(
        ventana,
        bg="white",
        padx=20,
        pady=15
    )

    formulario.pack(fill="x", padx=30)

    tk.Label(
        formulario,
        text="Nombre del producto",
        bg="white"
    ).grid(row=0, column=0, padx=10)

    tk.Label(
        formulario,
        text="Precio",
        bg="white"
    ).grid(row=0, column=1, padx=10)

    tk.Label(
        formulario,
        text="Cantidad (al editar: cantidad a agregar)",
        bg="white"
    ).grid(row=0, column=2, padx=10)

    entrada_nombre = tk.Entry(
        formulario,
        width=25
    )

    entrada_nombre.grid(
        row=1,
        column=0,
        padx=10,
        pady=10
    )

    entrada_precio = tk.Entry(
        formulario,
        width=15
    )

    entrada_precio.grid(
        row=1,
        column=1,
        padx=10,
        pady=10
    )

    entrada_cantidad = tk.Entry(
        formulario,
        width=15
    )

    entrada_cantidad.grid(
        row=1,
        column=2,
        padx=10,
        pady=10
    )

    # BARRA DE BUSQUEDA

    marco_busqueda = tk.Frame(
        ventana,
        bg=color_fondo
    )

    marco_busqueda.pack(pady=10)

    tk.Label(
        marco_busqueda,
        text="⌕",
        font=("Arial", 20),
        bg=color_fondo
    ).pack(side="left", padx=5)

    entrada_busqueda = tk.Entry(
        marco_busqueda,
        width=45,
        font=("Arial", 12)
    )

    entrada_busqueda.pack(
        side="left",
        ipady=5
    )

    # TABLA DE PRODUCTOS

    marco_tabla = tk.Frame(ventana)

    marco_tabla.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=10
    )

    tabla = ttk.Treeview(
        marco_tabla,
        columns=("ID", "Nombre", "Precio", "Cantidad"),
        show="headings",
        height=12
    )

    tabla.heading("ID", text="ID")
    tabla.heading("Nombre", text="PRODUCTO")
    tabla.heading("Precio", text="PRECIO")
    tabla.heading("Cantidad", text="CANTIDAD")

    tabla.column(
        "ID",
        width=60,
        anchor="center"
    )

    tabla.column(
        "Nombre",
        width=350
    )

    tabla.column(
        "Precio",
        width=150,
        anchor="center"
    )

    tabla.column(
        "Cantidad",
        width=150,
        anchor="center"
    )

    scroll = ttk.Scrollbar(
        marco_tabla,
        orient="vertical",
        command=tabla.yview
    )

    tabla.configure(
        yscrollcommand=scroll.set
    )

    tabla.pack(
        side="left",
        fill="both",
        expand=True
    )

    scroll.pack(
        side="right",
        fill="y"
    )

    # MOSTRAR PRODUCTOS

    def mostrar_productos(filtro=""):

        for elemento in tabla.get_children():
            tabla.delete(elemento)

        cursor.execute("""
        SELECT * FROM productos
        ORDER BY id
        """)

        productos = cursor.fetchall()

        texto = normalizar(filtro)

        for producto in productos:

            if texto in normalizar(producto[1]):

                tabla.insert(
                    "",
                    "end",
                    values=(
                        producto[0],
                        producto[1],
                        f"${producto[2]:.2f}",
                        producto[3]
                    )
                )

    # LIMPIAR CAMPOS

    def limpiar_campos():

        entrada_nombre.delete(0, tk.END)
        entrada_precio.delete(0, tk.END)
        entrada_cantidad.delete(0, tk.END)

    # LIMPIAR BUSQUEDA

    def limpiar_busqueda():

        entrada_busqueda.delete(0, tk.END)

        mostrar_productos()

    # AGREGAR PRODUCTO

    def agregar_producto():

        nombre = entrada_nombre.get().strip()

        try:

            precio = float(entrada_precio.get())
            cantidad = int(entrada_cantidad.get())

            if not nombre or precio < 0 or cantidad < 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Error",
                "Ingresa datos validos para el producto"
            )

            return

        cursor.execute("""
        INSERT INTO productos (nombre, precio, cantidad)
        VALUES (?, ?, ?)
        """, (
            nombre,
            precio,
            cantidad
        ))

        conexion.commit()

        mostrar_productos(entrada_busqueda.get())
        limpiar_campos()

        messagebox.showinfo(
            "Correcto",
            "Producto agregado correctamente"
        )

    # SELECCIONAR PRODUCTO

    def seleccionar_producto(event):

        seleccionado = tabla.selection()

        if seleccionado:

            datos = tabla.item(
                seleccionado[0],
                "values"
            )

            limpiar_campos()

            entrada_nombre.insert(0, datos[1])

            entrada_precio.insert(
                0,
                datos[2].replace("$", "")
            )

            # En edición, la cantidad escrita se SUMARÁ a la existencia actual.
            # Se deja vacío para evitar sumar accidentalmente la cantidad completa.

    tabla.bind(
        "<<TreeviewSelect>>",
        seleccionar_producto
    )

    # EDITAR PRODUCTO
    # La cantidad escrita se suma a la existencia actual.
    # Si se modifica el precio, se solicita la contraseña de autorización.

    def editar_producto():

        seleccionado = tabla.selection()

        if not seleccionado:
            messagebox.showwarning(
                "Aviso",
                "Selecciona un producto de la tabla"
            )
            return

        datos = tabla.item(seleccionado[0], "values")
        producto_id = datos[0]

        nombre = entrada_nombre.get().strip()

        try:
            precio = float(entrada_precio.get())

            # Si la cantidad queda vacía, se entiende que no se agregarán unidades.
            texto_cantidad = entrada_cantidad.get().strip()
            cantidad_a_sumar = int(texto_cantidad) if texto_cantidad else 0

            if not nombre or precio < 0 or cantidad_a_sumar < 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Error",
                "Verifica el nombre, el precio y la cantidad ingresada"
            )
            return

        # Obtener los datos actuales directamente de la base de datos.
        cursor.execute(
            "SELECT precio, cantidad FROM productos WHERE id = ?",
            (producto_id,)
        )
        producto_actual = cursor.fetchone()

        if producto_actual is None:
            messagebox.showerror(
                "Error",
                "No se encontró el producto seleccionado"
            )
            return

        precio_actual, cantidad_actual = producto_actual

        # Solicitar contraseña únicamente cuando el precio realmente cambia.
        if round(precio, 2) != round(float(precio_actual), 2):
            contrasena = simpledialog.askstring(
                "Autorización requerida",
                "Para cambiar el precio, ingresa la contraseña:",
                show="*",
                parent=ventana
            )

            if contrasena is None:
                return

            if contrasena != "12345":
                messagebox.showerror(
                    "Acceso denegado",
                    "Contraseña incorrecta. El precio no fue modificado."
                )
                return

        # Sumar las unidades nuevas a las que ya existen.
        nueva_cantidad = cantidad_actual + cantidad_a_sumar

        cursor.execute("""
        UPDATE productos
        SET nombre = ?, precio = ?, cantidad = ?
        WHERE id = ?
        """, (
            nombre,
            precio,
            nueva_cantidad,
            producto_id
        ))

        conexion.commit()

        mostrar_productos(entrada_busqueda.get())
        limpiar_campos()

        messagebox.showinfo(
            "Correcto",
            f"Producto actualizado correctamente.\n"
            f"Existencia anterior: {cantidad_actual}\n"
            f"Unidades agregadas: {cantidad_a_sumar}\n"
            f"Nueva existencia: {nueva_cantidad}"
        )

    # ELIMINAR PRODUCTO

    def eliminar_producto():

        seleccionado = tabla.selection()

        if not seleccionado:

            messagebox.showwarning(
                "Aviso",
                "Selecciona un producto"
            )

            return

        datos = tabla.item(
            seleccionado[0],
            "values"
        )

        producto_id = datos[0]

        confirmar = messagebox.askyesno(
            "Confirmar",
            "¿Deseas eliminar este producto?"
        )

        if confirmar:

            cursor.execute(
                "DELETE FROM productos WHERE id = ?",
                (producto_id,)
            )

            conexion.commit()

            mostrar_productos(entrada_busqueda.get())
            limpiar_campos()

            messagebox.showinfo(
                "Correcto",
                "Producto eliminado"
            )

    # ======================================
    # VENTANA DE VENTAS
    # ======================================

    def abrir_ventas():

        ventana_ventas = tk.Toplevel(ventana)

        ventana_ventas.title("Registrar venta")
        ventana_ventas.geometry("450x480")
        ventana_ventas.configure(bg="white")
        ventana_ventas.resizable(False, False)

        tk.Label(
            ventana_ventas,
            text="REGISTRAR VENTA",
            font=("Arial", 19, "bold"),
            bg="white",
            fg=color_azul
        ).pack(pady=20)

        # Seleccionar articulo

        tk.Label(
            ventana_ventas,
            text="🔎 Buscar producto para vender:",
            font=("Arial", 11, "bold"),
            bg="white"
        ).pack(pady=5)

        cursor.execute("""
        SELECT id, nombre, precio, cantidad
        FROM productos
        WHERE cantidad > 0
        ORDER BY nombre
        """)

        productos_disponibles = cursor.fetchall()

        if not productos_disponibles:

            messagebox.showwarning(
                "Sin productos",
                "No hay productos disponibles para vender"
            )

            ventana_ventas.destroy()
            return

        # Buscador editable: permite escribir el nombre y filtra en tiempo real.
        mapa_productos = {
            f"{p[1]} - Disponibles: {p[3]}": p
            for p in productos_disponibles
        }
        opciones = list(mapa_productos.keys())

        combo_producto = ttk.Combobox(
            ventana_ventas,
            values=opciones,
            width=42,
            state="normal"
        )
        combo_producto.pack(pady=8)
        combo_producto.set("")

        def filtrar_productos(event=None):
            # No filtrar por teclas de navegación o selección.
            if event and event.keysym in ("Up", "Down", "Left", "Right", "Return", "Escape", "Tab"):
                return

            texto = normalizar(combo_producto.get())
            coincidencias = [
                opcion for opcion in opciones
                if texto in normalizar(opcion)
            ] if texto else opciones

            combo_producto["values"] = coincidencias

            # Abrir sugerencias cuando el usuario está escribiendo.
            if texto and coincidencias:
                try:
                    combo_producto.event_generate("<Down>")
                except tk.TclError:
                    pass


        # Cantidad a vender

        tk.Label(
            ventana_ventas,
            text="¿Cuantos articulos se venderan?",
            font=("Arial", 11, "bold"),
            bg="white"
        ).pack(pady=8)

        entrada_venta = tk.Entry(
            ventana_ventas,
            font=("Arial", 12),
            justify="center",
            width=20
        )

        entrada_venta.pack(pady=5)

        # Precio por unidad

        etiqueta_precio = tk.Label(
            ventana_ventas,
            text="Precio por unidad: $0.00",
            font=("Arial", 11),
            bg="white"
        )

        etiqueta_precio.pack(pady=8)

        # Existencias disponibles

        etiqueta_disponible = tk.Label(
            ventana_ventas,
            text="Disponibles: 0",
            font=("Arial", 11),
            bg="white"
        )

        etiqueta_disponible.pack(pady=5)

        # Total de la venta

        etiqueta_total = tk.Label(
            ventana_ventas,
            text="TOTAL: $0.00",
            font=("Arial", 17, "bold"),
            fg="#16A34A",
            bg="white"
        )

        etiqueta_total.pack(pady=15)

        # ==================================
        # OBTENER PRODUCTO SELECCIONADO
        # ==================================

        def obtener_producto():

            seleccion = combo_producto.get().strip()
            return mapa_productos.get(seleccion)

        # ==================================
        # CALCULAR TOTAL
        # ==================================

        def actualizar_total(event=None):

            producto = obtener_producto()

            if producto is None:

                etiqueta_precio.config(
                    text="Precio por unidad: $0.00"
                )

                etiqueta_disponible.config(
                    text="Disponibles: 0"
                )

                etiqueta_total.config(
                    text="TOTAL: $0.00"
                )

                return

            producto_id, nombre, precio, cantidad = producto

            etiqueta_precio.config(
                text=f"Precio por unidad: ${precio:.2f}"
            )

            etiqueta_disponible.config(
                text=f"Disponibles: {cantidad}"
            )

            try:

                unidades = int(entrada_venta.get())

                if unidades < 0:
                    raise ValueError

                total = unidades * precio

                etiqueta_total.config(
                    text=f"TOTAL: ${total:.2f}"
                )

            except ValueError:

                etiqueta_total.config(
                    text="TOTAL: $0.00"
                )

        combo_producto.bind(
            "<KeyRelease>",
            filtrar_productos
        )

        combo_producto.bind(
            "<<ComboboxSelected>>",
            actualizar_total
        )

        entrada_venta.bind(
            "<KeyRelease>",
            actualizar_total
        )

        # ==================================
        # CONFIRMAR VENTA
        # ==================================

        def confirmar_venta():

            producto = obtener_producto()

            if producto is None:

                messagebox.showwarning(
                    "Aviso",
                    "Selecciona un producto"
                )

                return

            producto_id, nombre, precio, cantidad_actual = producto

            try:

                unidades = int(entrada_venta.get())

                if unidades <= 0:
                    raise ValueError

            except ValueError:

                messagebox.showerror(
                    "Cantidad incorrecta",
                    "Ingresa una cantidad valida"
                )

                return

            if unidades > cantidad_actual:

                messagebox.showerror(
                    "Inventario insuficiente",
                    f"Solo tienes {cantidad_actual} unidades disponibles"
                )

                return

            total = precio * unidades

            confirmar = messagebox.askyesno(
                "Confirmar venta",
                f"Producto: {nombre}\n"
                f"Cantidad: {unidades}\n"
                f"Precio por unidad: ${precio:.2f}\n"
                f"TOTAL DE LA VENTA: ${total:.2f}\n\n"
                "¿Deseas registrar esta venta?"
            )

            if not confirmar:
                return

            try:

                # Descontar unidades del inventario

                cursor.execute("""
                UPDATE productos
                SET cantidad = cantidad - ?
                WHERE id = ? AND cantidad >= ?
                """, (
                    unidades,
                    producto_id,
                    unidades
                ))

                if cursor.rowcount == 0:

                    conexion.rollback()

                    messagebox.showerror(
                        "Error",
                        "No hay suficientes unidades disponibles"
                    )

                    return

                # Guardar la venta en el historial

                cursor.execute("""
                INSERT INTO ventas (
                    producto_id,
                    nombre_producto,
                    cantidad,
                    precio_unitario,
                    total
                )
                VALUES (?, ?, ?, ?, ?)
                """, (
                    producto_id,
                    nombre,
                    unidades,
                    precio,
                    total
                ))

                conexion.commit()

                # Actualizar inventario

                mostrar_productos(entrada_busqueda.get())

                limpiar_campos()

                messagebox.showinfo(
                    "Venta realizada",
                    f"Venta registrada correctamente.\n\n"
                    f"Articulo: {nombre}\n"
                    f"Unidades vendidas: {unidades}\n"
                    f"Dinero recibido: ${total:.2f}\n"
                    f"Existencias restantes: {cantidad_actual - unidades}"
                )

                ventana_ventas.destroy()

            except sqlite3.Error as error:

                conexion.rollback()

                messagebox.showerror(
                    "Error de base de datos",
                    f"No se pudo registrar la venta:\n{error}"
                )

        # Boton confirmar

        tk.Button(
            ventana_ventas,
            text="CONFIRMAR VENTA",
            bg="#16A34A",
            fg="white",
            font=("Arial", 12, "bold"),
            width=25,
            command=confirmar_venta
        ).pack(pady=15)

        # Boton cancelar

        tk.Button(
            ventana_ventas,
            text="CANCELAR",
            bg="#64748B",
            fg="white",
            width=25,
            command=ventana_ventas.destroy
        ).pack(pady=5)

    # ======================================
    # HISTORIAL DE VENTAS POR DIA
    # ======================================

    def mostrar_historial():

        historial = tk.Toplevel(ventana)

        historial.title("Historial de ventas")
        historial.geometry("950x550")
        historial.configure(bg=color_fondo)

        # Titulo

        tk.Label(
            historial,
            text="HISTORIAL DE VENTAS",
            font=("Arial", 20, "bold"),
            fg=color_azul,
            bg=color_fondo
        ).pack(pady=15)

        # ==================================
        # SELECCIONAR FECHA
        # ==================================

        marco_fecha = tk.Frame(
            historial,
            bg=color_fondo
        )

        marco_fecha.pack(pady=10)

        tk.Label(
            marco_fecha,
            text="Seleccionar dia:",
            font=("Arial", 12, "bold"),
            bg=color_fondo
        ).pack(side="left", padx=10)

        fecha_actual = datetime.now().strftime("%Y-%m-%d")

        cursor.execute("""
        SELECT DISTINCT date(fecha, 'localtime')
        FROM ventas
        ORDER BY date(fecha, 'localtime') DESC
        """)

        fechas_guardadas = [
            registro[0]
            for registro in cursor.fetchall()
            if registro[0] is not None
        ]

        if fecha_actual not in fechas_guardadas:
            fechas_guardadas.insert(0, fecha_actual)

        combo_fecha = ttk.Combobox(
            marco_fecha,
            values=fechas_guardadas,
            width=18,
            state="readonly"
        )

        combo_fecha.set(fecha_actual)

        combo_fecha.pack(
            side="left",
            padx=10
        )

        # ==================================
        # TABLA DE VENTAS
        # ==================================

        columnas = (
            "ID",
            "Producto",
            "Cantidad",
            "Precio",
            "Total",
            "Hora"
        )

        tabla_ventas = ttk.Treeview(
            historial,
            columns=columnas,
            show="headings",
            height=13
        )

        for columna in columnas:

            tabla_ventas.heading(
                columna,
                text=columna.upper()
            )

            tabla_ventas.column(
                columna,
                width=130,
                anchor="center"
            )

        tabla_ventas.column(
            "Producto",
            width=200
        )

        tabla_ventas.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        # ==================================
        # RESUMEN DEL DIA
        # ==================================

        etiqueta_resumen = tk.Label(
            historial,
            text="",
            font=("Arial", 13, "bold"),
            bg=color_fondo,
            fg="#16A34A"
        )

        etiqueta_resumen.pack(pady=12)

        # ==================================
        # ACTUALIZAR HISTORIAL
        # ==================================

        def actualizar_historial(event=None):

            fecha_seleccionada = combo_fecha.get()

            # Limpiar tabla

            for elemento in tabla_ventas.get_children():
                tabla_ventas.delete(elemento)

            # Consultar ventas del dia seleccionado

            cursor.execute("""
            SELECT
                id,
                nombre_producto,
                cantidad,
                precio_unitario,
                total,
                time(fecha, 'localtime')
            FROM ventas
            WHERE date(fecha, 'localtime') = ?
            ORDER BY id DESC
            """, (fecha_seleccionada,))

            registros = cursor.fetchall()

            for venta in registros:

                tabla_ventas.insert(
                    "",
                    "end",
                    values=(
                        venta[0],
                        venta[1],
                        venta[2],
                        f"${venta[3]:.2f}",
                        f"${venta[4]:.2f}",
                        venta[5]
                    )
                )

            # Calcular resumen del dia

            cursor.execute("""
            SELECT
                COUNT(*),
                COALESCE(SUM(cantidad), 0),
                COALESCE(SUM(total), 0)
            FROM ventas
            WHERE date(fecha, 'localtime') = ?
            """, (fecha_seleccionada,))

            resumen = cursor.fetchone()

            numero_ventas = resumen[0]
            unidades_vendidas = resumen[1]
            total_vendido = resumen[2]

            etiqueta_resumen.config(
                text=(
                    f"Ventas: {numero_ventas}    |    "
                    f"Unidades vendidas: {unidades_vendidas}    |    "
                    f"TOTAL DEL DIA: ${total_vendido:.2f}"
                )
            )

            if numero_ventas == 0:

                etiqueta_resumen.config(
                    text="No hay ventas registradas para este dia"
                )

        # Actualizar al seleccionar otra fecha

        combo_fecha.bind(
            "<<ComboboxSelected>>",
            actualizar_historial
        )

        # Boton actualizar

        tk.Button(
            marco_fecha,
            text="ACTUALIZAR",
            bg=color_azul,
            fg="white",
            command=actualizar_historial
        ).pack(side="left", padx=10)

        # Mostrar el dia actual

        actualizar_historial()

    # ======================================
    # BUSQUEDA EN TIEMPO REAL
    # ======================================

    def actualizar_busqueda(event=None):

        mostrar_productos(
            entrada_busqueda.get()
        )

    entrada_busqueda.bind(
        "<KeyRelease>",
        actualizar_busqueda
    )

    # ======================================
    # BOTONES PRINCIPALES
    # ======================================

    botones = tk.Frame(
        ventana,
        bg=color_fondo
    )

    botones.pack(pady=12)

    tk.Button(
        botones,
        text="AGREGAR",
        bg="#16A34A",
        fg="white",
        width=13,
        command=agregar_producto
    ).grid(row=0, column=0, padx=5)

    tk.Button(
        botones,
        text="EDITAR",
        bg="#2563EB",
        fg="white",
        width=13,
        command=editar_producto
    ).grid(row=0, column=1, padx=5)

    tk.Button(
        botones,
        text="ELIMINAR",
        bg="#DC2626",
        fg="white",
        width=13,
        command=eliminar_producto
    ).grid(row=0, column=2, padx=5)

    tk.Button(
        botones,
        text="LIMPIAR",
        bg="#64748B",
        fg="white",
        width=13,
        command=limpiar_campos
    ).grid(row=0, column=3, padx=5)

    tk.Button(
        botones,
        text="VENTAS",
        bg="#059669",
        fg="white",
        width=13,
        font=("Arial", 10, "bold"),
        command=abrir_ventas
    ).grid(row=0, column=4, padx=5)

    tk.Button(
        botones,
        text="HISTORIAL",
        bg="#7C3AED",
        fg="white",
        width=13,
        command=mostrar_historial
    ).grid(row=0, column=5, padx=5)

    # Boton para limpiar busqueda

    tk.Button(
        marco_busqueda,
        text="✕",
        command=limpiar_busqueda
    ).pack(side="left", padx=5)

    # ======================================
    # MOSTRAR PRODUCTOS INICIALES
    # ======================================

    mostrar_productos()

    # ======================================
    # CERRAR PROGRAMA
    # ======================================

    def cerrar_programa():

        conexion.close()
        ventana.destroy()

    ventana.protocol(
        "WM_DELETE_WINDOW",
        cerrar_programa
    )


# ==========================================
# EJECUTAR PROGRAMA
# ==========================================

ventana.mainloop()