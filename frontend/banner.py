"""Carrusel de portada con enlaces a las fichas del catálogo."""

import asyncio

import flet as ft

from backend.carrito import obtener_producto_por_id
from frontend import estilos as e

# Tiempo entre cambios automáticos de producto.
INTERVALO_CARRUSEL = 5

# El orden de la lista define el carrusel. Las fotos están en assets/images/banners/.
BANNERS = [
    {"id": 24, "imagen": "banner_sony.png", "titulo": "Tu música,\nsin distracciones."},
    {"id": 13, "imagen": "banner_galaxy_s24_ultra.png", "titulo": "Cada detalle,\nuna historia."},
    {"id": 48, "imagen": "banner_dualsense.png", "titulo": "Siente cada\nmovimiento."},
]


async def mostrar_diapositiva(carrusel, indice):
    await carrusel.go_to_page(
        indice, animation_duration=300, animation_curve=ft.AnimationCurve.EASE_IN_OUT,
    )


def activar_rotacion(page, carrusel):
    """Mantiene un solo temporizador por sesión, incluso al redimensionar."""
    tarea = None

    async def rotar():
        reloj = asyncio.get_running_loop()
        siguiente = reloj.time() + INTERVALO_CARRUSEL
        while True:
            await asyncio.sleep(max(0, siguiente - reloj.time()))
            siguiente = reloj.time() + INTERVALO_CARRUSEL
            # Al buscar o ver un producto, el carrusel sale de la página.
            cantidad = len(carrusel.controls)
            if cantidad > 1 and page.get_control(carrusel._i) is carrusel:
                indice = (carrusel.selected_index + 1) % cantidad
                await mostrar_diapositiva(carrusel, indice)

    def iniciar(evento=None):
        nonlocal tarea
        if tarea is None or tarea.done():
            tarea = page.run_task(rotar)

    def detener(evento):
        if tarea is not None:
            tarea.cancel()

    page.on_connect = iniciar
    page.on_disconnect = detener
    page.on_close = detener
    iniciar()


def crear_diapositiva(ancho, banner, producto, ver_producto):
    tamano = min(e.TAM_BANNER, ancho * 0.060)
    escala = min(1, ancho / 790)
    modelo = f'{producto["marca"]}  /  {producto["nombre"]}'.upper()
    boton = ft.Container(
        width=max(106, 215 * escala), height=max(28, 54 * escala),
        bgcolor=e.BLANCO, border_radius=max(6, 10 * escala),
        data=producto["id"], on_click=ver_producto,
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
            e.texto(modelo, max(9, 18 * escala), e.SEMIBOLD, e.BLANCO, letras=4 * escala),
            e.texto(
                banner["titulo"], tamano, e.EXTRABOLD, e.BLANCO,
                alto=1.06, letras=-tamano * 0.037, no_wrap=True,
            ),
            ft.Container(content=boton, margin=ft.Margin.only(top=12 * escala)),
        ],
        left=ancho * 0.05, width=ancho * 0.55, top=0, bottom=0,
        alignment=ft.MainAxisAlignment.CENTER, spacing=18 * escala,
    )
    return ft.Container(
        gradient=ft.LinearGradient(
            begin=ft.Alignment.CENTER_LEFT, end=ft.Alignment.CENTER_RIGHT,
            colors=e.DEGRADADO_BANNER,
        ),
        image=ft.DecorationImage(src="/images/banners/" + banner["imagen"], fit=ft.BoxFit.COVER),
        content=ft.Stack([mensaje]),
    )


def crear_banner(ancho, carrusel, ver_producto):
    punto = max(5, 10 * min(1, ancho / 790))
    indicadores = ft.Row(
        bottom=max(0, ancho * 0.021 - 10), left=0, right=0, spacing=0,
        alignment=ft.MainAxisAlignment.CENTER,
    )

    async def seleccionar(evento):
        await mostrar_diapositiva(carrusel, evento.control.data)

    def marcar_activo(indice):
        for posicion, indicador in enumerate(indicadores.controls):
            activo = posicion == indice
            indicador.content.width = punto * 2.8 if activo else punto
            indicador.content.bgcolor = e.BLANCO if activo else e.AZUL_CLARO

    def al_deslizar(evento):
        carrusel.selected_index = int(evento.data)
        marcar_activo(carrusel.selected_index)
        indicadores.update()

    diapositivas = []
    for banner in BANNERS:
        producto = obtener_producto_por_id(banner["id"])
        if producto is None:
            continue
        # La zona de clic es mayor que el punto visible.
        indicadores.controls.append(
            ft.Container(
                data=len(diapositivas), on_click=seleccionar, tooltip=producto["nombre"],
                alignment=ft.Alignment.CENTER, width=32, height=30,
                content=ft.Container(height=punto, border_radius=punto),
            )
        )
        diapositivas.append(crear_diapositiva(ancho, banner, producto, ver_producto))

    if not diapositivas:
        return ft.Container(height=0)
    carrusel.controls = diapositivas
    carrusel.selected_index = min(carrusel.selected_index, len(diapositivas) - 1)
    carrusel.on_change = al_deslizar
    marcar_activo(carrusel.selected_index)
    return ft.Container(
        height=ancho / e.PROPORCION_BANNER,
        border_radius=min(e.RADIO_BANNER, ancho * 0.035),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Stack([carrusel, indicadores], fit=ft.StackFit.EXPAND),
    )
