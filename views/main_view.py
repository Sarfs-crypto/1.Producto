"""
Vista principal de la aplicación
"""

import tkinter as tk
from tkinter import ttk, messagebox
from views.cliente_view import ClienteView
from views.producto_view import ProductoView
from views.pedido_view import PedidoView
from utils.themes import Themes
from utils.exporters import Exporters


class MainView:
    def __init__(self, controller):
        self.controller = controller
        self.root = controller.root

        # Usar Themes.current (no current_theme)
        self.current_theme = Themes.current

        # Configurar ventana principal
        self.root.title("Sistema de Gestión Textil - Taller Textil 4")
        self.root.geometry("1300x750")
        self.root.configure(bg=self.current_theme['bg'])

        # Crear menú
        self.crear_menu()

        # Crear barra de herramientas
        self.crear_toolbar()

        # Crear notebook (pestañas)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # Crear pestañas
        self.crear_pestanas()

        # Vincular eventos
        self.notebook.bind('<<NotebookTabChanged>>', self.on_tab_change)

    def crear_menu(self):
        """Crear menú principal"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # Menú Archivo
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Archivo", menu=file_menu)
        file_menu.add_command(label="Exportar todo a Excel",
                              command=self.exportar_todo_excel)
        file_menu.add_command(label="Exportar todo a PDF",
                              command=self.exportar_todo_pdf)
        file_menu.add_separator()
        file_menu.add_command(label="Salir", command=self.root.quit)

        # Menú Ver
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Ver", menu=view_menu)
        view_menu.add_command(label="Tema Claro",
                              command=lambda: self.cambiar_tema('light'))
        view_menu.add_command(label="Tema Oscuro",
                              command=lambda: self.cambiar_tema('dark'))

        # Menú Ayuda
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Ayuda", menu=help_menu)
        help_menu.add_command(label="Acerca de", command=self.mostrar_acerca_de)

    def crear_toolbar(self):
        """Crear barra de herramientas"""
        toolbar = tk.Frame(self.root, bg=self.current_theme['bg_secondary'], height=40)
        toolbar.pack(fill='x', padx=5, pady=5)

        # Botones de exportación
        ttk.Button(toolbar, text="📊 Exportar Excel",
                   command=self.exportar_actual).pack(side='left', padx=2)

        ttk.Button(toolbar, text="📄 Exportar PDF",
                   command=self.exportar_pdf_actual).pack(side='left', padx=2)

        ttk.Separator(toolbar, orient='vertical').pack(side='left', padx=10, fill='y')

        # Buscador
        ttk.Label(toolbar, text="🔍 Buscar:").pack(side='left', padx=5)
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.on_search)
        search_entry = ttk.Entry(toolbar, textvariable=self.search_var, width=30)
        search_entry.pack(side='left', padx=5)

        # Botón de tema
        ttk.Button(toolbar, text="🌓 Cambiar Tema",
                   command=self.controller.toggle_theme).pack(side='right', padx=5)

    def crear_pestanas(self):
        """Crear pestañas"""
        # Pestaña de clientes
        self.cliente_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.cliente_frame, text="👥 Clientes")
        self.cliente_view = ClienteView(self.cliente_frame, self.controller.cliente_controller)
        self.controller.cliente_controller.set_view(self.cliente_view)

        # Pestaña de productos
        self.producto_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.producto_frame, text="📦 Productos")
        self.producto_view = ProductoView(self.producto_frame, self.controller.producto_controller)
        self.controller.producto_controller.set_view(self.producto_view)

        # Pestaña de pedidos
        self.pedido_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.pedido_frame, text="📋 Pedidos")
        self.pedido_view = PedidoView(self.pedido_frame, self.controller.pedido_controller)
        self.controller.pedido_controller.set_view(self.pedido_view)

    def on_tab_change(self, event):
        """Evento al cambiar de pestaña"""
        tab = self.notebook.select()
        tab_text = self.notebook.tab(tab, "text")

        if "Clientes" in tab_text:
            self.controller.cliente_controller.cargar_datos()
        elif "Productos" in tab_text:
            self.controller.producto_controller.cargar_datos()
        elif "Pedidos" in tab_text:
            self.controller.pedido_controller.cargar_datos()

    def on_search(self, *args):
        """Búsqueda en tiempo real"""
        busqueda = self.search_var.get()
        tab = self.notebook.select()
        tab_text = self.notebook.tab(tab, "text")

        if busqueda:
            if "Clientes" in tab_text:
                self.controller.cliente_controller.buscar_clientes(busqueda)
            elif "Productos" in tab_text:
                self.controller.producto_controller.buscar_productos(busqueda)
            elif "Pedidos" in tab_text:
                self.controller.pedido_controller.buscar_pedidos(busqueda)
        else:
            if "Clientes" in tab_text:
                self.controller.cliente_controller.cargar_datos()
            elif "Productos" in tab_text:
                self.controller.producto_controller.cargar_datos()
            elif "Pedidos" in tab_text:
                self.controller.pedido_controller.cargar_datos()

    def exportar_actual(self):
        """Exportar datos de la pestaña actual"""
        tab = self.notebook.select()
        tab_text = self.notebook.tab(tab, "text")

        if "Clientes" in tab_text:
            self.controller.cliente_controller.exportar_excel()
        elif "Productos" in tab_text:
            self.controller.producto_controller.exportar_excel()
        elif "Pedidos" in tab_text:
            self.controller.pedido_controller.exportar_excel()

    def exportar_pdf_actual(self):
        """Exportar a PDF datos de la pestaña actual"""
        tab = self.notebook.select()
        tab_text = self.notebook.tab(tab, "text")

        if "Clientes" in tab_text:
            self.controller.cliente_controller.exportar_pdf()
        elif "Productos" in tab_text:
            self.controller.producto_controller.exportar_pdf()
        elif "Pedidos" in tab_text:
            self.controller.pedido_controller.exportar_pdf()

    def exportar_todo_excel(self):
        """Exportar todos los datos a Excel"""
        # Clientes
        clientes = self.controller.cliente_controller.model.listar_todos()
        if clientes:
            Exporters.exportar_excel(clientes, ['ID', 'Nombre', 'Teléfono', 'Email'], "Todos_Clientes")

        # Productos
        productos = self.controller.producto_controller.model.listar_todos()
        if productos:
            Exporters.exportar_excel(productos, ['ID', 'Nombre', 'Precio', 'Stock'], "Todos_Productos")

    def exportar_todo_pdf(self):
        """Exportar todos los datos a PDF"""
        messagebox.showinfo("Info", "Función disponible desde cada pestaña individualmente")

    def cambiar_tema(self, tema):
        """Cambiar tema de la aplicación"""
        self.controller.toggle_theme()

    def mostrar_acerca_de(self):
        """Mostrar información de la aplicación"""
        acerca = tk.Toplevel(self.root)
        acerca.title("Acerca de")
        acerca.geometry("400x300")
        acerca.transient(self.root)
        acerca.grab_set()

        # Centrar ventana
        acerca.update_idletasks()
        x = (acerca.winfo_screenwidth() // 2) - (400 // 2)
        y = (acerca.winfo_screenheight() // 2) - (300 // 2)
        acerca.geometry(f'+{x}+{y}')

        # Contenido
        ttk.Label(acerca, text="Sistema de Gestión Textil",
                  font=('Arial', 16, 'bold')).pack(pady=20)

        ttk.Label(acerca, text="Versión 1.0").pack()
        ttk.Label(acerca, text="Taller Textil 4").pack(pady=5)
        ttk.Label(acerca, text="Desarrollado por: James Mosquera Rentería").pack(pady=5)
        ttk.Label(acerca, text="© 2024 - Todos los derechos reservados").pack(pady=5)

        ttk.Separator(acerca, orient='horizontal').pack(fill='x', padx=20, pady=20)

        ttk.Label(acerca,
                  text="Aplicación desarrollada con Python, Tkinter y SQLite\n"
                       "Implementando patrón MVC, validaciones, exportación de datos,\n"
                       "gestión de imágenes con PILLOW y temas claro/oscuro",
                  justify='center').pack(pady=10)

        ttk.Button(acerca, text="Cerrar", command=acerca.destroy).pack(pady=20)

    def mostrar_frame(self, frame_name):
        """Mostrar un frame específico"""
        if frame_name == 'clientes':
            self.notebook.select(self.cliente_frame)
        elif frame_name == 'productos':
            self.notebook.select(self.producto_frame)
        elif frame_name == 'pedidos':
            self.notebook.select(self.pedido_frame)

    def apply_theme(self, theme):
        """Aplicar tema a la vista"""
        self.current_theme = theme
        self.root.configure(bg=theme['bg'])