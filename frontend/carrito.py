"""Diálogo y eventos del carrito de la sesión actual."""

import flet as ft

from backend import carrito as operaciones
from frontend import estilos as e

ANCHO_CARRITO = 430
TAM_IMAGEN = 54


def moneda(importe):
    """Colones con punto de millares y coma decimal."""
    entero, decimales = f"{importe:,.2f}".split(".")
    return f"₡{entero.replace(',', '.')},{decimales}"


def fila_articulo(articulo, modificar):
    producto = articulo["producto"]
    producto_id = producto["id"]
    cantidad = articulo["cantidad"]
    datos = ft.Row(
        [
            ft.Image(
                src="/" + producto["imagen"], fit=ft.BoxFit.CONTAIN,
                width=TAM_IMAGEN, height=TAM_IMAGEN, semantics_label=producto["nombre"],
                error_content=ft.Icon(ft.Icons.BROKEN_IMAGE_OUTLINED, color=e.SECUNDARIO),
            ),
            ft.Column(
                [
                    e.texto(producto["nombre"], 15, e.BOLD),
                    e.texto(
                        f'{moneda(articulo["precio"])} c/u', 13, e.MEDIUM, e.SECUNDARIO,
                        font_family_fallback=["Inter"],
                    ),
                ],
                expand=True, tight=True, spacing=4,
            ),
            ft.IconButton(
                icon=ft.Icons.DELETE_OUTLINE, icon_color=e.SECUNDARIO,
                tooltip="Eliminar artículo",
                on_click=lambda evento: modificar(operaciones.eliminar_producto, producto_id),
            ),
        ],
        spacing=8,
    )
    selector = ft.Row(
        [
            ft.IconButton(
                icon=ft.Icons.REMOVE, icon_color=e.AZUL, tooltip="Disminuir cantidad",
                disabled=cantidad == 1,
                on_click=lambda evento: modificar(operaciones.ajustar_cantidad, producto_id, -1),
            ),
            e.texto(str(cantidad), 15, e.SEMIBOLD),
            ft.IconButton(
                icon=ft.Icons.ADD, icon_color=e.AZUL, tooltip="Aumentar cantidad",
                on_click=lambda evento: modificar(operaciones.ajustar_cantidad, producto_id, 1),
            ),
        ],
        tight=True, spacing=2,
    )
    subtotal = e.texto(
        f'Subtotal {moneda(articulo["subtotal"])}', 14, e.SEMIBOLD,
        font_family_fallback=["Inter"],
    )
    return ft.Container(
        padding=ft.Padding.symmetric(vertical=12),
        border=ft.Border.only(bottom=ft.BorderSide(1, e.SEPARADOR)),
        content=ft.Column(
            [
                datos,
                ft.Row(
                    [selector, subtotal], wrap=True, spacing=8, run_spacing=4,
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
            ],
            tight=True, spacing=6,
        ),
    )


def crear_carrito(page):
    # Se crea una sola vez por sesión, incluso si cambia el ancho de la página.
    carrito = {}
    contador = e.texto("0", 12, e.BOLD, e.BLANCO, no_wrap=True)
    lista = ft.Column(width=ANCHO_CARRITO, tight=True, spacing=0)
    total = e.texto("", 18, e.BOLD, font_family_fallback=["Inter"])
    dialogo = ft.AlertDialog(
        title=e.texto("Tu carrito", 23, e.BOLD),
        content=lista, scrollable=True, bgcolor=e.BLANCO,
        shape=ft.RoundedRectangleBorder(radius=e.RADIO_TARJETA),
        inset_padding=ft.Padding.all(16),
        content_padding=ft.Padding.symmetric(horizontal=20, vertical=12),
        actions=[
            total,
            ft.TextButton(
                content=e.texto("Seguir comprando", 15, e.SEMIBOLD, e.AZUL),
                on_click=lambda evento: page.pop_dialog(),
            ),
        ],
        actions_alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )

    def mostrar(mensaje=None):
        resumen = operaciones.resumen_carrito(carrito)
        if resumen is None:
            lista.controls = [e.texto("No se pudo consultar el carrito.", 15)]
            total.value = "Total no disponible"
        else:
            articulos, unidades, importe = resumen
            contador.value = str(unidades)
            total.value = f"Total {moneda(importe)}"
            lista.controls = [fila_articulo(item, modificar) for item in articulos]
            if not articulos:
                lista.controls.append(e.texto("Tu carrito está vacío", 16, e.MEDIUM, e.SECUNDARIO))
            if mensaje:
                lista.controls.insert(0, e.texto(mensaje, 14, e.SEMIBOLD))

        if dialogo.open:
            page.update(contador, dialogo)
        else:
            page.update(contador)
            page.show_dialog(dialogo)

    def modificar(operacion, producto_id, *argumentos):
        correcto = operacion(carrito, producto_id, *argumentos)
        mostrar(None if correcto else "No se pudo actualizar el carrito. Revisa el artículo y la cantidad.")

    def abrir_carrito(evento):
        mostrar()

    def agregar_al_carrito(producto_id):
        modificar(operaciones.agregar_producto, producto_id)

    return contador, abrir_carrito, agregar_al_carrito
