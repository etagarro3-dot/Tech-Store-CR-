"""Identidad, buscador y dos filas superiores de la tienda."""

import flet as ft

from frontend import estilos as e
from frontend.datos_ejemplo import CATEGORIAS, PRODUCTOS_POR_MARCA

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


def crear_campo_busqueda():
    return ft.TextField(
        hint_text="Buscar por nombre o ID...", hint_max_lines=1,
        expand=True, dense=True, content_padding=0, border=ft.NoInputBorder(),
        color=e.TEXTO, cursor_color=e.AZUL, text_input_action=ft.TextInputAction.SEARCH,
    )


def buscador(ancho, campo):
    tamano = 15 if ancho >= 380 else min(13, ancho / 25)
    campo.text_size = tamano
    campo.hint_style = ft.TextStyle(size=tamano, font_family=e.REGULAR, color=e.SECUNDARIO)
    return ft.Container(
        bgcolor=e.FONDO_BUSCADOR,
        height=e.ALTO_BUSCADOR,
        border_radius=e.RADIO_BOTON,
        padding=ft.Padding.only(left=16),
        content=ft.Row(
            [
                campo,
                ft.Container(
                    width=56, height=e.ALTO_BUSCADOR, bgcolor=e.AZUL,
                    border_radius=e.RADIO_BOTON, alignment=ft.Alignment.CENTER,
                    content=ft.Icon(ft.Icons.SEARCH, color=e.BLANCO, size=26),
                    on_click=campo.on_submit, tooltip="Buscar",
                ),
            ],
            spacing=6,
        ),
    )


def opciones_usuario(ancho, con_texto, contador, abrir_carrito):
    icono = 26 if ancho >= 400 else 22
    carrito = ft.Stack(
        width=icono + 11,
        height=icono + 12,
        controls=[
            ft.Icon(ft.Icons.SHOPPING_CART_OUTLINED, color=e.TEXTO, size=icono, bottom=0, left=0),
            ft.Container(
                min_width=20, height=20, top=0, right=0, bgcolor=e.CONTADOR,
                padding=ft.Padding.symmetric(horizontal=3), border_radius=10,
                alignment=ft.Alignment.CENTER, content=contador,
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
            ft.Row(cuenta, tight=True, spacing=5),
            ft.Container(width=1, height=24, bgcolor=e.SEPARADOR),
            ft.Container(
                content=ft.Row(compra, tight=True, spacing=4),
                on_click=abrir_carrito, tooltip="Abrir carrito",
            ),
        ],
        spacing=14 if ancho >= 960 else (10 if ancho >= 400 else 6),
        tight=True,
    )


def crear_encabezado(ancho, movil, escritorio, contador, abrir_carrito, campo_busqueda):
    barra = buscador(ancho, campo_busqueda)
    opciones = opciones_usuario(ancho, ancho >= 520 if movil else escritorio, contador, abrir_carrito)
    if movil:
        fila = ft.Row(
            [logotipo(min(30, ancho * 0.08)), opciones],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN, spacing=0,
        )
        contenido = ft.Column([fila, barra], spacing=12)
    else:
        contenido = ft.Row(
            [
                logotipo(e.TAM_LOGO if escritorio else 31),
                ft.Container(
                    content=barra, width=ancho * 0.40 if escritorio else None,
                    expand=not escritorio,
                ),
                opciones,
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


def menu_desplegable(boton, opciones, vista, navegar):
    return ft.PopupMenuButton(
        content=boton, padding=0, bgcolor=e.BLANCO,
        menu_position=ft.PopupMenuPosition.UNDER,
        shape=ft.RoundedRectangleBorder(radius=e.RADIO_BOTON),
        items=[
            ft.PopupMenuItem(
                content=e.texto(nombre, 15, e.MEDIUM, e.AZUL if clave == vista else e.TEXTO),
                data=clave, on_click=navegar,
            )
            for clave, nombre in opciones
        ],
    )


def crear_navegacion(ancho, movil, escritorio, vista, navegar):
    tamano = e.TAM_MENU if escritorio else min(15, ancho / 25)
    opciones = []
    seccion_activa = "Catálogo" if vista in CATEGORIAS else vista.capitalize()
    if vista.startswith("marca:"):
        seccion_activa = "Marcas"
    for nombre in MENU:
        activa = nombre == seccion_activa
        color = e.AZUL if activa else e.TEXTO
        elementos = [e.texto(nombre, tamano, e.BOLD if activa else e.SEMIBOLD, color)]
        if nombre in ("Catálogo", "Marcas"):
            elementos.append(ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN, color=color, size=tamano + 3))
        boton = ft.Container(
            height=e.ALTO_NAVEGACION if escritorio else 44,
            padding=ft.Padding.only(top=4 if activa else 0),
            border=ft.Border.only(bottom=ft.BorderSide(4, e.AZUL)) if activa else None,
            content=ft.Row(elementos, spacing=1, tight=True),
        )
        if nombre in ("Inicio", "Ofertas", "Novedades"):
            boton.data = nombre.lower()
            boton.on_click = navegar
        elif nombre == "Catálogo":
            categorias = [(clave, categoria["nombre"]) for clave, categoria in CATEGORIAS.items()]
            boton = menu_desplegable(boton, categorias, vista, navegar)
        elif nombre == "Marcas":
            marcas = [(f"marca:{marca}", marca) for marca in sorted(PRODUCTOS_POR_MARCA, key=str.casefold)]
            boton = menu_desplegable(boton, marcas, vista, navegar)
        opciones.append(boton)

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
