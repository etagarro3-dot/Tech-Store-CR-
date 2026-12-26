"""Tarjeta compartida por la portada y las siete vistas de categoría."""

from math import ceil

import flet as ft

from frontend import estilos as e


def imagen_producto(producto, compacta):
    elementos = [
        ft.Image(
            src="/" + producto["imagen"],
            semantics_label=producto["nombre"], fit=ft.BoxFit.CONTAIN,
            error_content=ft.Icon(ft.Icons.BROKEN_IMAGE_OUTLINED, color=e.SECUNDARIO, size=40),
            top=25 if compacta else 29, bottom=10, left=0, right=0,
        ),
        ft.Icon(ft.Icons.FAVORITE_BORDER, color=e.TEXTO, size=20 if compacta else 24, top=0, right=0),
    ]
    etiqueta = producto["etiqueta"]
    if etiqueta:
        fondo, color = e.ETIQUETAS[etiqueta]
        elementos.append(
            ft.Container(
                top=0, left=0, height=22 if compacta else 25, bgcolor=fondo,
                border_radius=7, padding=ft.Padding.symmetric(horizontal=10),
                alignment=ft.Alignment.CENTER,
                content=e.texto(etiqueta, 11 if compacta else 13, e.BOLD, color),
            )
        )
    return ft.Stack(elementos, expand=True)


def valoracion(producto, compacta):
    estrellas = [
        ft.Icon(
            ft.Icons.STAR_ROUNDED if i < producto["estrellas"] else ft.Icons.STAR_OUTLINE_ROUNDED,
            size=15 if compacta else 18, color=e.ESTRELLA,
        )
        for i in range(5)
    ]
    cantidad = e.texto(f'({producto["valoraciones"]})', 12 if compacta else 14, e.REGULAR, e.SECUNDARIO)
    return ft.Row([ft.Row(estrellas, tight=True, spacing=0), cantidad], spacing=6)


def precio_y_carrito(producto, compacta, agregar_al_carrito):
    precio_formateado = f'₡{producto["precio"]:,.0f}'.replace(",", ".")
    return ft.Row(
        [
            e.texto(
                precio_formateado, 18 if compacta else e.TAM_PRECIO, e.EXTRABOLD,
                letras=-0.6, font_family_fallback=["Inter"], weight=ft.FontWeight.W_800,
            ),
            ft.Container(
                width=38 if compacta else 54, height=34 if compacta else 40,
                bgcolor=e.AZUL_BOTON, border_radius=e.RADIO_BOTON, alignment=ft.Alignment.CENTER,
                content=ft.Icon(ft.Icons.ADD_SHOPPING_CART, size=20 if compacta else 24, color=e.BLANCO),
                tooltip="Agregar al carrito",
                on_click=lambda evento: agregar_al_carrito(producto["id"]),
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN, spacing=0,
    )


def tarjeta_producto(producto, ancho, agregar_al_carrito):
    compacta = ancho < e.ANCHO_COMPACTO
    tamano_marca_id = 11 if compacta else 13
    tamano = max(14, min(e.TAM_PRODUCTO, ancho / 12.8))
    # Todas las tarjetas de la fila reservan el mismo espacio para cada texto.
    lineas_nombre = 2 if ancho < 176 else 1
    interlineado_nombre = 1.15
    alto_nombre = lineas_nombre * ceil(tamano * interlineado_nombre)
    nombre = e.texto(
        producto["nombre"], tamano, e.BOLD, alto=interlineado_nombre,
        letras=-0.3, max_lines=lineas_nombre,
    )
    tamano_descripcion = 12 if compacta else 14
    interlineado = 1.3
    lineas_descripcion = 4 if ancho < 240 else (3 if ancho < 278 else 2)
    alto_descripcion = lineas_descripcion * ceil(tamano_descripcion * interlineado)
    descripcion = e.texto(
        producto["descripcion"], tamano_descripcion, e.REGULAR, e.SECUNDARIO, alto=interlineado,
        max_lines=lineas_descripcion,
    )
    alto_base = e.ALTO_TARJETA_COMPACTA if compacta else e.ALTO_TARJETA
    return ft.Container(
        col=1, height=alto_base + alto_descripcion + 6,
        bgcolor=e.FONDO_TARJETA, border=ft.Border.all(1, e.BORDE_TARJETA),
        border_radius=e.RADIO_TARJETA, padding=10 if compacta else 13,
        shadow=ft.BoxShadow(blur_radius=7, offset=(0, 3), color=e.SOMBRA),
        content=ft.Column(
            [
                imagen_producto(producto, compacta),
                ft.Row(
                    [
                        e.texto(
                            producto["marca"].upper(), tamano_marca_id, e.MEDIUM, e.SECUNDARIO,
                            expand=True, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS,
                        ),
                        e.texto(f'ID {producto["id"]}', tamano_marca_id, e.MEDIUM, e.SECUNDARIO),
                    ],
                    spacing=6,
                ),
                ft.Container(
                    content=nombre, height=alto_nombre, alignment=ft.Alignment.TOP_LEFT,
                    margin=ft.Margin.only(top=5),
                ),
                ft.Container(
                    content=descripcion, height=alto_descripcion, alignment=ft.Alignment.TOP_LEFT,
                    margin=ft.Margin.only(top=4, bottom=8),
                ),
                valoracion(producto, compacta),
                ft.Container(
                    content=precio_y_carrito(producto, compacta, agregar_al_carrito),
                    margin=ft.Margin.only(top=12 if compacta else 16),
                ),
            ],
            spacing=0, horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        ),
    )
