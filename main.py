import mimetypes

import flet as ft

from frontend import estilos
from frontend.banner import activar_rotacion
from frontend.carrito import crear_carrito
from frontend.encabezado import crear_campo_busqueda
from frontend.inicio import VISTA_PREVIA, crear_inicio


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

    contador, abrir_carrito, agregar_al_carrito = crear_carrito(page)
    campo_busqueda = crear_campo_busqueda()
    carrusel = ft.PageView()
    vista = VISTA_PREVIA
    opciones = {}

    def construir_inicio():
        return crear_inicio(
            page.width or 1024, contador, abrir_carrito, agregar_al_carrito, campo_busqueda, carrusel,
            vista, navegar, opciones, cambiar_opcion,
        )

    def actualizar_vista(evento=None):
        page.controls[0] = construir_inicio()
        page.update()

    def cambiar_opcion(clave, valor):
        opciones[clave] = valor
        actualizar_vista()

    async def navegar(evento):
        nonlocal vista
        destino = evento.control.data
        if vista != destino or campo_busqueda.value or opciones:
            vista = destino
            campo_busqueda.value = ""
            opciones.clear()
            actualizar_vista(evento)
        await page.scroll_to(offset=0)

    page.add(construir_inicio())
    page.on_resize = actualizar_vista
    activar_rotacion(page, carrusel)


if __name__ == "__main__":
    # En este Windows, los archivos .js se identifican como texto plano.
    mimetypes.add_type("text/javascript", ".js")
    ft.run(
        main, view=ft.AppView.WEB_BROWSER, host="127.0.0.1",
        assets_dir="assets", no_cdn=True,
    )
