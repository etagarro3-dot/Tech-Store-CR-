"""Pie de página y ventanas de información de la tienda."""

import flet as ft

from frontend import estilos as e
from frontend.encabezado import logotipo

# Datos de ejemplo. Cada sección contiene los subtítulos y textos de su ventana.
CORREO_SOPORTE = "ayuda@techstore.example"
INFORMACION = {
    "Ayuda": [
        (
            "¿Cómo encuentro un producto?",
            "Escribe el nombre, la marca o el ID en el buscador. Por ejemplo, "
            "prueba con «ID 13» para ver el Galaxy S24 Ultra.",
        ),
        (
            "¿Cómo quito los filtros?",
            "Abre «Filtros» y pulsa «Limpiar». Para volver al catálogo completo, "
            "selecciona «Inicio».",
        ),
        (
            "¿Cómo modifico mi carrito?",
            "Pulsa el botón azul del producto para agregarlo. En «Carrito», usa + y − "
            "para cambiar la cantidad o la papelera para quitar un artículo.",
        ),
    ],
    "Envíos y devoluciones": [
        (
            "Gran Área Metropolitana",
            "El envío cuesta ₡2.500 y tarda de 1 a 2 días hábiles.",
        ),
        (
            "Resto de Costa Rica",
            "El envío cuesta ₡4.000 y tarda de 3 a 5 días hábiles.",
        ),
        (
            "¿Cómo solicito una devolución?",
            f"Escribe a {CORREO_SOPORTE} dentro de los 30 días posteriores a la entrega. "
            "Incluye el número de pedido y el motivo. Te indicaremos cómo devolver el producto.",
        ),
    ],
    "Contacto": [
        ("Correo de atención al cliente", CORREO_SOPORTE),
        (
            "Horario de atención",
            "De lunes a viernes de 8 a. m. a 6 p. m. y sábados de 9 a. m. a 1 p. m. "
            "(hora de Costa Rica).",
        ),
        (
            "Tiempo de respuesta",
            "Respondemos en un día hábil. Incluye el ID del producto o el número de "
            "pedido para que podamos ayudarte.",
        ),
    ],
}


def mostrar_informacion(evento):
    page = evento.control.page
    seccion = evento.control.data
    bloques = [
        ft.Column(
            [
                e.texto(subtitulo, 16, e.SEMIBOLD),
                e.texto(
                    texto, 14, e.REGULAR, e.SECUNDARIO, alto=1.45,
                    selectable=True, font_family_fallback=["Inter"],
                ),
            ],
            spacing=5, tight=True,
        )
        for subtitulo, texto in INFORMACION[seccion]
    ]
    page.show_dialog(ft.AlertDialog(
        title=e.texto(seccion, 23, e.BOLD),
        content=ft.Column(bloques, width=440, spacing=18, tight=True),
        scrollable=True, bgcolor=e.BLANCO, inset_padding=ft.Padding.all(16),
        shape=ft.RoundedRectangleBorder(radius=e.RADIO_TARJETA),
        actions=[
            ft.TextButton(
                content=e.texto("Cerrar", 15, e.SEMIBOLD, e.AZUL),
                on_click=lambda evento: page.pop_dialog(),
            ),
        ],
    ))


def crear_pie(ancho, movil):
    marca = logotipo(19, blanco=True)
    enlaces = ft.Row(
        [
            ft.TextButton(
                content=e.texto(nombre, min(14, ancho / 26), e.MEDIUM, e.BLANCO),
                style=ft.ButtonStyle(color=e.BLANCO, padding=0), height=44,
                data=nombre, on_click=mostrar_informacion,
            )
            for nombre in INFORMACION
        ],
        spacing=ancho * 0.04 if movil else 34, tight=True,
    )
    if movil:
        contenido = ft.Column(
            [marca, enlaces], tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
        )
    else:
        contenido = ft.Row([marca, enlaces], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
    return ft.Container(
        bgcolor=e.FONDO_PIE, height=90 if movil else e.ALTO_PIE,
        alignment=ft.Alignment.CENTER,
        content=ft.Container(width=ancho, content=contenido),
    )
