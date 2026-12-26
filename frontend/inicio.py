"""Composición de la página. Cambia VISTA_PREVIA y reinicia para ver otra maqueta."""

import flet as ft

from frontend import estilos as e
from frontend.banner import crear_banner
from frontend.catalogo import CATALOGO_PRODUCTOS
from frontend.categorias import crear_categorias
from frontend.datos_ejemplo import CATEGORIAS, DESTACADOS, PRODUCTOS
from frontend.encabezado import crear_encabezado, crear_navegacion
from frontend.pie_pagina import crear_pie
from frontend.seccion_catalogo import crear_catalogo

# inicio, laptops, celulares, audio, monitores, gaming, relojes o accesorios
VISTA_PREVIA = "inicio"


def crear_inicio(ancho_ventana):
    movil = ancho_ventana < e.TABLET
    escritorio = ancho_ventana >= e.ESCRITORIO
    margen = max(12, ancho_ventana * 0.016)
    ancho = min(e.ANCHO_MAXIMO, ancho_ventana - 2 * margen)
    portada = VISTA_PREVIA == "inicio"

    secciones = []
    if portada:
        titulo = "Todos los productos"
        productos = CATALOGO_PRODUCTOS
        secciones.extend([crear_banner(ancho), crear_categorias(ancho, escritorio)])
        if DESTACADOS:
            secciones.append(
                crear_catalogo(
                    "Productos destacados", DESTACADOS, ancho, escritorio,
                    portada=True, destacados=True,
                )
            )
    else:
        titulo = CATEGORIAS[VISTA_PREVIA]["nombre"]
        productos = PRODUCTOS[VISTA_PREVIA]

    secciones.append(crear_catalogo(titulo, productos, ancho, escritorio, portada))
    cuerpo = ft.Container(
        alignment=ft.Alignment.TOP_CENTER,
        padding=ft.Padding.only(top=18 if movil else 32, bottom=26),
        content=ft.Column(
            secciones, width=ancho, spacing=24 if movil else 36,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        ),
    )
    return ft.Column(
        [
            crear_encabezado(ancho, movil, escritorio),
            crear_navegacion(ancho, movil, escritorio),
            cuerpo,
            crear_pie(ancho, movil),
        ],
        spacing=0, horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )
