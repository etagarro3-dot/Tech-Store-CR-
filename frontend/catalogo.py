"""Controles decorativos y distribución de los productos."""

import flet as ft

from frontend import estilos as e
from frontend.tarjeta_producto import tarjeta_producto


def boton_borde(texto, ancho, icono, *, izquierda=False, alto=44, tamano=16):
    elementos = [
        e.texto(texto, tamano, e.SEMIBOLD),
        ft.Icon(icono, size=tamano + 6, color=e.TEXTO),
    ]
    if izquierda:
        elementos.reverse()
    return ft.Container(
        width=ancho, height=alto, bgcolor=e.BLANCO,
        border=ft.Border.all(1, e.SECUNDARIO), border_radius=e.RADIO_BOTON,
        content=ft.Row(elementos, spacing=9, alignment=ft.MainAxisAlignment.CENTER),
    )


def cabecera_catalogo(titulo, ancho, cantidad):
    nombre = e.titulo_seccion(titulo, ancho)
    if cantidad is not None:
        nombre = ft.Column(
            [nombre, e.texto(f"{cantidad} productos", 15, e.MEDIUM, e.SECUNDARIO)],
            spacing=4, tight=True,
        )
    escala = min(1, ancho / 340)
    opciones = ft.Row(
        [
            boton_borde("Filtros", 124 * escala, ft.Icons.TUNE, izquierda=True, tamano=16 * escala),
            boton_borde("Más populares", 195 * escala, ft.Icons.KEYBOARD_ARROW_DOWN, tamano=16 * escala),
        ],
        spacing=18 * escala, tight=True,
    )
    if ancho < 650:
        return ft.Column([nombre, opciones], spacing=14)
    return ft.Row([nombre, opciones], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)


def crear_catalogo(titulo, productos, ancho, escritorio, portada):
    if escritorio:
        columnas = 4
    elif ancho >= 735:
        columnas = 3
    else:
        columnas = 2 if ancho >= 336 else 1

    espacio = e.ESPACIO_PRODUCTOS if ancho >= 500 else 8
    ancho_tarjeta = (ancho - espacio * (columnas - 1)) / columnas
    elementos = [
        cabecera_catalogo(titulo, ancho, None if portada else len(productos)),
        ft.ResponsiveRow(
            [tarjeta_producto(producto, ancho_tarjeta) for producto in productos],
            columns=columnas, spacing=espacio, run_spacing=18,
        ),
    ]
    if portada:
        elementos.append(
            ft.Container(
                alignment=ft.Alignment.CENTER,
                content=boton_borde("Ver más productos", 230, ft.Icons.KEYBOARD_ARROW_DOWN, alto=40),
            )
        )
    return ft.Column(elementos, spacing=20, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
