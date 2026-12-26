"""Composición de la página. Cambia VISTA_PREVIA y reinicia para ver otra maqueta."""

import flet as ft

from backend.busqueda import buscar_productos, filtrar_y_ordenar
from frontend import estilos as e
from frontend.banner import crear_banner
from frontend.catalogo import CATALOGO_PRODUCTOS
from frontend.categorias import crear_categorias
from frontend.datos_ejemplo import (
    CATEGORIAS, DESTACADOS, NOVEDADES, OFERTAS, PRODUCTOS, PRODUCTOS_POR_MARCA,
)
from frontend.encabezado import crear_encabezado, crear_navegacion
from frontend.pie_pagina import crear_pie
from frontend.seccion_catalogo import controles_catalogo, crear_catalogo, crear_cuadricula

# inicio, ofertas, laptops, celulares, audio, monitores, gaming, relojes o accesorios
VISTA_PREVIA = "inicio"


def crear_secciones(
    ancho, escritorio, agregar_al_carrito, consulta, banner, vista, navegar, opciones, cambiar_opcion,
):
    if vista == "ofertas":
        titulo, productos = "Ofertas", OFERTAS
    elif vista == "novedades":
        titulo, productos = "Novedades", NOVEDADES
    elif vista.startswith("marca:"):
        titulo = vista.removeprefix("marca:")
        productos = PRODUCTOS_POR_MARCA[titulo]
    elif vista in CATEGORIAS:
        titulo = CATEGORIAS[vista]["nombre"]
        productos = PRODUCTOS[vista]
    else:
        titulo, productos = "Todos los productos", CATALOGO_PRODUCTOS

    controles = controles_catalogo(ancho, productos, opciones, cambiar_opcion)
    filtros = opciones.get("filtros", {})
    orden = opciones.get("orden", "id")
    productos = filtrar_y_ordenar(productos, filtros, orden)
    if consulta.strip():
        resultados = buscar_productos(productos, consulta)
        if not resultados:
            return [controles, e.texto("No se encontraron productos.", 16, e.MEDIUM, e.SECUNDARIO)]
        return [controles, crear_cuadricula(resultados, ancho, escritorio, False, agregar_al_carrito)]

    portada = vista == "inicio"
    secciones = []
    if portada:
        secciones.extend([banner, controles])
        if filtros:
            titulo = "Productos filtrados"

    # Al filtrar u ordenar, mostrar directamente la lista sin repetir los destacados.
    if portada and not filtros and orden == "id":
        secciones.append(crear_categorias(ancho, escritorio, navegar))
        if DESTACADOS:
            secciones.append(
                crear_catalogo(
                    "Productos destacados", DESTACADOS, ancho, escritorio,
                    destacados=True, agregar_al_carrito=agregar_al_carrito,
                )
            )

    secciones.append(
        crear_catalogo(
            titulo, productos, ancho, escritorio, agregar_al_carrito=agregar_al_carrito,
            mostrar_cantidad=not portada or bool(filtros), controles=None if portada else controles,
        )
    )
    return secciones


def crear_inicio(
    ancho_ventana, contador, abrir_carrito, agregar_al_carrito, campo_busqueda, carrusel,
    vista, navegar, opciones, cambiar_opcion,
):
    movil = ancho_ventana < e.TABLET
    escritorio = ancho_ventana >= e.ESCRITORIO
    margen = max(12, ancho_ventana * 0.016)
    ancho = min(e.ANCHO_MAXIMO, ancho_ventana - 2 * margen)

    async def ver_producto(evento):
        # La búsqueda por ID muestra la tarjeta exacta, con el mismo carrito.
        opciones.clear()
        campo_busqueda.value = f"ID {evento.control.data}"
        campo_busqueda.update()
        buscar(evento)
        await campo_busqueda.page.scroll_to(offset=0)

    banner = crear_banner(ancho, carrusel, ver_producto)

    def contenido_actual():
        return crear_secciones(
            ancho, escritorio, agregar_al_carrito, campo_busqueda.value or "", banner, vista, navegar,
            opciones, cambiar_opcion,
        )

    contenido = ft.Column(
        contenido_actual(), width=ancho, spacing=24 if movil else 36,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )

    # Actualiza solo la parte inferior para conservar el foco del buscador.
    def buscar(evento):
        contenido.controls = contenido_actual()
        contenido.update()

    campo_busqueda.on_change = buscar
    campo_busqueda.on_submit = buscar
    cuerpo = ft.Container(
        alignment=ft.Alignment.TOP_CENTER,
        padding=ft.Padding.only(top=18 if movil else 32, bottom=26),
        content=contenido,
    )
    return ft.Column(
        [
            crear_encabezado(ancho, movil, escritorio, contador, abrir_carrito, campo_busqueda),
            crear_navegacion(ancho, movil, escritorio, vista, navegar),
            cuerpo,
            crear_pie(ancho, movil),
        ],
        spacing=0, horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )
