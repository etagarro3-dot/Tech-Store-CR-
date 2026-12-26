"""Identidad, buscador y dos filas superiores de la tienda."""

import flet as ft

from frontend import estilos as e

# Cambia esta ruta para reemplazar el símbolo del encabezado y del pie de página.
LOGO = "/images/logo/techstore.svg"
MENU = ["Inicio", "Catálogo", "Ofertas", "Novedades", "Marcas"]


def logotipo(tamano, blanco=False):
    lado = tamano * 1.35
    return ft.Row(
        [
            ft.Image(src=LOGO, width=lado, height=lado, color=e.BLANCO if blanco else None),
            # El nombre de la tienda se dibuja aparte del símbolo.
            e.texto(
                "Tech", tamano, e.EXTRABOLD, e.BLANCO if blanco else e.TEXTO,
                letras=-tamano * 0.045,
                spans=[ft.TextSpan("Store", style=ft.TextStyle(color=e.BLANCO if blanco else e.AZUL))],
            ),
        ],
        spacing=tamano * 0.18,
        tight=True,
    )


def buscador(ancho):
    # Solo hay texto e iconos. No hay un campo de entrada editable.
    tamano = 15 if ancho >= 380 else min(13, ancho / 25)
    return ft.Container(
        bgcolor=e.FONDO_BUSCADOR,
        height=e.ALTO_BUSCADOR,
        border_radius=e.RADIO_BOTON,
        padding=ft.Padding.only(left=16),
        content=ft.Row(
            [
                e.texto(
                    "Buscar productos, marcas y más...", tamano,
                    e.REGULAR, e.SECUNDARIO, expand=True,
                    max_lines=1, overflow=ft.TextOverflow.ELLIPSIS,
                ),
                ft.Container(
                    width=56, height=e.ALTO_BUSCADOR, bgcolor=e.AZUL,
                    border_radius=e.RADIO_BOTON, alignment=ft.Alignment.CENTER,
                    content=ft.Icon(ft.Icons.SEARCH, color=e.BLANCO, size=26),
                ),
            ],
            spacing=6,
        ),
    )


def opciones_usuario(ancho, con_texto):
    icono = 26 if ancho >= 400 else 22
    carrito = ft.Stack(
        width=icono + 11,
        height=icono + 12,
        controls=[
            ft.Icon(ft.Icons.SHOPPING_CART_OUTLINED, color=e.TEXTO, size=icono, bottom=0, left=0),
            ft.Container(
                width=20, height=20, top=0, right=0, bgcolor=e.CONTADOR,
                shape=ft.BoxShape.CIRCLE, alignment=ft.Alignment.CENTER,
                content=e.texto("2", 12, e.BOLD, e.BLANCO),
            ),
        ],
    )
    cuenta = [ft.Icon(ft.Icons.PERSON_OUTLINE, size=icono + 2, color=e.TEXTO)]
    compra = [carrito]
    if con_texto:
        cuenta.append(e.texto("Mi cuenta", 15, e.SEMIBOLD))
        compra.append(e.texto("Carrito", 15, e.SEMIBOLD))

    return ft.Row(
        [
            ft.Icon(ft.Icons.FAVORITE_BORDER, size=icono, color=e.TEXTO),
            ft.Container(width=1, height=24, bgcolor=e.SEPARADOR),
            ft.Row(cuenta, tight=True, spacing=5),
            ft.Container(width=1, height=24, bgcolor=e.SEPARADOR),
            ft.Row(compra, tight=True, spacing=4),
        ],
        spacing=14 if ancho >= 960 else (10 if ancho >= 400 else 6),
        tight=True,
    )


def crear_encabezado(ancho, movil, escritorio):
    if movil:
        fila = ft.Row(
            [logotipo(min(30, ancho * 0.08)), opciones_usuario(ancho, ancho >= 520)],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN, spacing=0,
        )
        contenido = ft.Column([fila, buscador(ancho)], spacing=12)
    else:
        contenido = ft.Row(
            [
                logotipo(e.TAM_LOGO if escritorio else 31),
                ft.Container(
                    content=buscador(ancho), width=ancho * 0.40 if escritorio else None,
                    expand=not escritorio,
                ),
                opciones_usuario(ancho, escritorio),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            spacing=0 if escritorio else 20,
            height=e.ALTO_ENCABEZADO if escritorio else 86,
        )
    return ft.Container(
        alignment=ft.Alignment.CENTER, bgcolor=e.FONDO,
        border=ft.Border.only(bottom=ft.BorderSide(1, e.SEPARADOR)),
        padding=ft.Padding.symmetric(vertical=14 if movil else 0),
        content=ft.Container(width=ancho, content=contenido),
    )


def crear_navegacion(ancho, movil, escritorio):
    tamano = e.TAM_MENU if escritorio else min(15, ancho / 25)
    opciones = []
    for nombre in MENU:
        inicio = nombre == "Inicio"
        elementos = [e.texto(nombre, tamano, e.BOLD if inicio else e.SEMIBOLD, e.AZUL if inicio else e.TEXTO)]
        if nombre == "Catálogo":
            elementos.append(ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN, color=e.TEXTO, size=tamano + 3))
        opciones.append(
            ft.Container(
                height=e.ALTO_NAVEGACION if escritorio else 44,
                padding=ft.Padding.only(top=4 if inicio else 0),
                border=ft.Border.only(bottom=ft.BorderSide(4, e.AZUL)) if inicio else None,
                content=ft.Row(elementos, spacing=1, tight=True),
            )
        )

    menu = ft.Row(
        opciones, tight=not movil, spacing=38 if escritorio else (0 if movil else 14),
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN if movil else ft.MainAxisAlignment.START,
    )
    envios = ft.Row(
        [
            ft.Icon(ft.Icons.LOCAL_SHIPPING_OUTLINED, color=e.AZUL, size=24 if escritorio else 20),
            e.texto("Envíos a todo Costa Rica", 16 if escritorio else 13, e.SEMIBOLD),
        ],
        spacing=8, tight=True,
    )
    if movil:
        contenido = ft.Column(
            [menu, ft.Container(content=envios, alignment=ft.Alignment.CENTER, height=36)],
            spacing=0,
        )
    else:
        contenido = ft.Row([menu, envios], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
    return ft.Container(
        alignment=ft.Alignment.CENTER, bgcolor=e.FONDO,
        border=ft.Border.only(bottom=ft.BorderSide(1, e.SEPARADOR)),
        content=ft.Container(width=ancho, content=contenido),
    )
