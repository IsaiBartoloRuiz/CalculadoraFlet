import flet as ft


class Colores:
    PRIMARY = "blue"
    BACKGROUND = "white"
    ERROR = "red"
    SUCCESS = "green"


class EstilosTexto:
    @staticmethod
    def titulo():
        return ft.TextStyle(size=20, weight=ft.FontWeight.BOLD)
    
    @staticmethod
    def subtitulo():
        return ft.TextStyle(size=16)
    
    @staticmethod
    def resultado():
        return ft.TextStyle(size=14)


class EstilosInput:
    @staticmethod
    def crear(label, hint):
        return ft.TextField(label=label)


class EstilosBoton:
    @staticmethod
    def crear(texto, on_click):
        return ft.ElevatedButton(
            content=ft.Text(texto),
            on_click=on_click
        )


class EstilosCard:
    @staticmethod
    def crear(contenido):
        return ft.Container(
            content=contenido,
            padding=20
        )
