import flet as ft
from app.styles.estilos import Colores, EstilosTexto, EstilosInput, EstilosBoton, EstilosCard


class Home:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "Calculadora de Productos"
        
        self.input_nombre = EstilosInput.crear("Nombre del Producto", "")
        self.input_precio = EstilosInput.crear("Precio", "")
        self.input_cantidad = EstilosInput.crear("Cantidad", "")
        
        self.resultado_container = ft.Column(controls=[], visible=False)
        self.error_text = ft.Text(value="", color=Colores.ERROR, visible=False)
        
        self.build()
    
    def calcular_total(self, e):
        try:
            nombre = self.input_nombre.value
            precio = float(self.input_precio.value)
            cantidad = int(self.input_cantidad.value)
            
            if not nombre or nombre.strip() == "":
                raise ValueError("El nombre del producto no puede estar vacío")
            if precio <= 0:
                raise ValueError("El precio debe ser mayor a 0")
            if cantidad <= 0:
                raise ValueError("La cantidad debe ser mayor a 0")
            
            total = precio * cantidad
            
            self.error_text.visible = False
            self.resultado_container.visible = True
            self.resultado_container.controls = [
                ft.Text(""),
                ft.Text(f"Producto: {nombre}", style=EstilosTexto.resultado()),
                ft.Text(f"Precio: ${precio:.2f}", style=EstilosTexto.resultado()),
                ft.Text(f"Cantidad: {cantidad}", style=EstilosTexto.resultado()),
                ft.Text(f"Total: ${total:.2f}", size=16, weight=ft.FontWeight.BOLD, color=Colores.SUCCESS)
            ]
            
        except ValueError as error:
            self.error_text.value = f"Error: {str(error)}"
            self.error_text.visible = True
            self.resultado_container.visible = False
        
        self.page.update()
    
    def build(self):
        contenido = ft.Column(
            controls=[
                ft.Text("Calculadora de Productos", style=EstilosTexto.titulo()),
                self.input_nombre,
                self.input_precio,
                self.input_cantidad,
                self.error_text,
                EstilosBoton.crear("Calcular Total", self.calcular_total),
                self.resultado_container
            ],
            spacing=10
        )
        
        self.page.add(EstilosCard.crear(contenido))
