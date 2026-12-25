import mimetypes

import flet as ft

from frontend import estilos
from frontend.inicio import crear_inicio


def main(page: ft.Page):
    page.title = "TechStore"
    page.bgcolor = estilos.FONDO
    page.theme_mode = ft.ThemeMode.LIGHT
    page.fonts = estilos.FUENTES
    page.theme = ft.Theme(font_family=estilos.REGULAR)
    page.padding = 0
    page.spacing = 0
    page.scroll = ft.ScrollMode.AUTO
    page.horizontal_alignment = ft.CrossAxisAlignment.STRETCH

    # El único evento de la maqueta adapta el diseño al ancho del navegador.
    def ajustar_ancho(evento):
        page.controls[0] = crear_inicio(page.width)
        page.update()

    page.add(crear_inicio(page.width or 1024))
    page.on_resize = ajustar_ancho


if __name__ == "__main__":
    # En este Windows, los archivos .js se identifican como texto plano.
    mimetypes.add_type("text/javascript", ".js")
    ft.run(
        main, view=ft.AppView.WEB_BROWSER, host="127.0.0.1",
        assets_dir="assets", no_cdn=True,
    )
