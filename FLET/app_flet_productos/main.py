import flet as ft
from app.home import Home


def main(page: ft.Page):
    Home(page)


if __name__ == "__main__":
    ft.app(target=main)
