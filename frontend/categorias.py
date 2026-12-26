"""Imágenes y nombres de las siete categorías de la portada."""

import flet as ft

from frontend import estilos as e
from frontend.datos_ejemplo import CATEGORIAS


def tarjeta_categoria(categoria, ancho):
    return ft.Column(
        [
            ft.Container(
                bgcolor=e.FONDO_CATEGORIA, border_radius=e.RADIO_TARJETA,
                height=min(188, ancho * 1.14), padding=ancho * 0.055,
                content=ft.Image(
                    src="/images/categorias/" + categoria["imagen"],
                    fit=ft.BoxFit.CONTAIN, semantics_label=categoria["nombre"],
                    color=e.FONDO_CATEGORIA, color_blend_mode=ft.BlendMode.MODULATE,
                ),
            ),
            e.texto(
                categoria["nombre"], min(e.TAM_CATEGORIA, ancho / 6.3),
                e.BOLD, text_align=ft.TextAlign.CENTER,
            ),
        ],
        spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )


def crear_categorias(ancho, escritorio, navegar):
    if escritorio:
        columnas = 7
    elif ancho >= 520:
        columnas = 4
    else:
        columnas = 3 if ancho >= 310 else 2

    espacio = e.ESPACIO_CATEGORIAS
    ancho_celda = (ancho - espacio * (columnas - 1)) / columnas
    return ft.Column(
        [
            e.titulo_seccion("Explora por categoría", ancho),
            ft.ResponsiveRow(
                [
                    ft.Container(
                        col=1, data=clave, on_click=navegar,
                        content=tarjeta_categoria(categoria, ancho_celda),
                    )
                    for clave, categoria in CATEGORIAS.items()
                ],
                columns=columnas, spacing=espacio, run_spacing=16,
                alignment=ft.MainAxisAlignment.CENTER,
            ),
        ],
        spacing=20 if escritorio else 14,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )
