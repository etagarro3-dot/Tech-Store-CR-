"""La fotografía es el fondo. Los textos y el botón se pueden cambiar por separado."""

import flet as ft

from frontend import estilos as e

# Guarda la foto principal en assets/images/banners/ y actualiza IMAGEN.
# Los puntos son decorativos. Si se añaden banners secundarios, define sus rutas aquí.
IMAGEN = "/images/banners/banner_sony.png"
MODELO = "SONY  /  WH-1000XM5"
TITULO = "Tu música,\nsin distracciones."


def crear_banner(ancho):
    tamano = min(e.TAM_BANNER, ancho * 0.060)
    escala = min(1, ancho / 790)
    punto = max(5, 10 * escala)
    boton = ft.Container(
        width=max(106, 215 * escala), height=max(28, 54 * escala),
        bgcolor=e.BLANCO, border_radius=max(6, 10 * escala),
        content=ft.Row(
            [
                e.texto("Ver producto", max(10, 20 * escala), e.BOLD),
                ft.Icon(ft.Icons.ARROW_FORWARD, color=e.TEXTO, size=max(13, 24 * escala)),
            ],
            alignment=ft.MainAxisAlignment.CENTER, spacing=10 * escala,
        ),
    )
    mensaje = ft.Column(
        [
            e.texto(MODELO, max(9, 18 * escala), e.SEMIBOLD, e.BLANCO, letras=4 * escala),
            e.texto(
                TITULO, tamano, e.EXTRABOLD, e.BLANCO,
                alto=1.06, letras=-tamano * 0.037, no_wrap=True,
            ),
            ft.Container(content=boton, margin=ft.Margin.only(top=12 * escala)),
        ],
        left=ancho * 0.05, width=ancho * 0.55, top=0, bottom=0,
        alignment=ft.MainAxisAlignment.CENTER, spacing=18 * escala,
    )
    indicadores = ft.Row(
        [
            ft.Container(width=punto * 2.8, height=punto, bgcolor=e.BLANCO, border_radius=punto),
            ft.Container(width=punto, height=punto, bgcolor=e.AZUL_CLARO, border_radius=punto),
            ft.Container(width=punto, height=punto, bgcolor=e.AZUL_CLARO, border_radius=punto),
        ],
        bottom=ancho * 0.021, left=0, right=0, spacing=punto * 0.7,
        alignment=ft.MainAxisAlignment.CENTER,
    )
    return ft.Container(
        height=ancho / e.PROPORCION_BANNER,
        border_radius=min(e.RADIO_BANNER, ancho * 0.035),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        gradient=ft.LinearGradient(
            begin=ft.Alignment.CENTER_LEFT, end=ft.Alignment.CENTER_RIGHT,
            colors=e.DEGRADADO_BANNER,
        ),
        image=ft.DecorationImage(src=IMAGEN, fit=ft.BoxFit.COVER),
        content=ft.Stack([mensaje, indicadores]),
    )
