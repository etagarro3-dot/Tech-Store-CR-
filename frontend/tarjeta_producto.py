"""Tarjeta compartida por la portada y las siete vistas de categoría."""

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


def precio_y_carrito(precio, compacta):
    precio_formateado = f"₡{precio:,.0f}".replace(",", ".")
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
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN, spacing=0,
    )


def tarjeta_producto(producto, ancho):
    compacta = ancho < e.ANCHO_COMPACTO
    tamano_marca_id = 11 if compacta else 13
    tamano = max(14, min(e.TAM_PRODUCTO, ancho / 12.8))
    nombre = e.texto(
        producto["nombre"], tamano, e.BOLD, alto=1.15,
        letras=-0.3, max_lines=2,
    )
    # La imagen ocupa el espacio flexible. El bloque de datos conserva su altura.
    return ft.Container(
        col=1, height=e.ALTO_TARJETA_COMPACTA if compacta else e.ALTO_TARJETA,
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
                ft.Container(content=nombre, height=39 if compacta else 30, margin=ft.Margin.only(top=5)),
                valoracion(producto, compacta),
                ft.Container(
                    content=precio_y_carrito(producto["precio"], compacta),
                    margin=ft.Margin.only(top=12 if compacta else 16),
                ),
            ],
            spacing=0, horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        ),
    )
