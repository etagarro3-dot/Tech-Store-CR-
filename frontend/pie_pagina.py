"""Franja inferior a todo el ancho de la ventana."""

import flet as ft

from frontend import estilos as e
from frontend.encabezado import logotipo


def crear_pie(ancho, movil):
    marca = logotipo(19, blanco=True)
    enlaces = ft.Row(
        [
            e.texto(nombre, min(14, ancho / 26), e.MEDIUM, e.BLANCO)
            for nombre in ["Ayuda", "Envíos y devoluciones", "Contacto"]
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
