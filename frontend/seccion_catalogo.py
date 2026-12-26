"""Filtros, orden y distribución de los productos."""

import flet as ft

from backend.busqueda import leer_rango_precios
from frontend import estilos as e
from frontend.datos_ejemplo import CATEGORIAS
from frontend.encabezado import menu_desplegable
from frontend.tarjeta_producto import tarjeta_producto

ORDENES = {
    "id": "ID ascendente",
    "-id": "ID descendente",
    "precio": "Menor precio",
    "-precio": "Mayor precio",
    "nombre": "Nombre A-Z",
    "-nombre": "Nombre Z-A",
}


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


def abrir_filtros(page, productos, filtros, cambiar_opcion):
    selectores = {}
    for campo, nombre in (("categoria", "Categoría"), ("marca", "Marca"), ("etiqueta", "Etiqueta")):
        valores = {p[campo] for p in productos}
        # No pedir al usuario que vuelva a elegir la marca o categoría de la vista.
        if len(valores) < 2:
            continue
        opciones = [ft.DropdownOption(key="*", text="Todas")]
        for valor in sorted(valores - {None}, key=str.casefold):
            texto = CATEGORIAS[valor]["nombre"] if campo == "categoria" else valor
            opciones.append(ft.DropdownOption(key=valor, text=texto))
        selectores[campo] = ft.Dropdown(
            label=nombre, options=opciones, value=filtros.get(campo, "*"),
            menu_height=280, border_radius=e.RADIO_BOTON, focused_border_color=e.AZUL,
        )

    def campo_precio(clave, nombre):
        return ft.TextField(
            label=nombre, value=str(filtros.get(clave, "")), expand=True,
            keyboard_type=ft.KeyboardType.NUMBER, text_size=15,
            border_radius=e.RADIO_BOTON, focused_border_color=e.AZUL,
        )

    minimo = campo_precio("minimo", "Mínimo")
    maximo = campo_precio("maximo", "Máximo")
    error = e.texto("", 14, e.MEDIUM, "#B42318", visible=False)

    def guardar(nuevos):
        page.pop_dialog()
        cambiar_opcion("filtros", nuevos)

    def aplicar(evento):
        try:
            nuevos = leer_rango_precios(minimo.value, maximo.value)
        except ValueError as exc:
            error.value = str(exc)
            error.visible = True
            error.update()
            return
        for campo, selector in selectores.items():
            if selector.value != "*":
                nuevos[campo] = selector.value
        guardar(nuevos)

    page.show_dialog(ft.AlertDialog(
        title=e.texto("Filtros", 23, e.BOLD),
        scrollable=True, bgcolor=e.BLANCO, inset_padding=ft.Padding.all(16),
        shape=ft.RoundedRectangleBorder(radius=e.RADIO_TARJETA),
        content=ft.Column(
            [
                *selectores.values(),
                e.texto("Precio en colones", 15, e.SEMIBOLD),
                ft.Row([minimo, maximo], spacing=12),
                error,
            ],
            width=360, tight=True, spacing=16, horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        ),
        actions=[
            ft.TextButton(content=e.texto("Limpiar", 15, e.SEMIBOLD, e.AZUL), on_click=lambda evento: guardar({})),
            ft.FilledButton(content="Aplicar", bgcolor=e.AZUL_BOTON, color=e.BLANCO, on_click=aplicar),
        ],
        actions_alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    ))


def controles_catalogo(ancho, productos, opciones, cambiar_opcion):
    filtros = opciones.get("filtros", {})
    orden = opciones.get("orden", "id")
    escala = min(1, ancho / 340)
    texto = f"Filtros ({len(filtros)})" if filtros else "Filtros"
    boton = boton_borde(texto, 124 * escala, ft.Icons.TUNE, izquierda=True, tamano=16 * escala)
    boton.on_click = lambda evento: abrir_filtros(evento.control.page, productos, filtros, cambiar_opcion)
    ordenar = menu_desplegable(
        boton_borde(ORDENES[orden], 195 * escala, ft.Icons.KEYBOARD_ARROW_DOWN, tamano=16 * escala),
        ORDENES.items(), orden, lambda evento: cambiar_opcion("orden", evento.control.data),
    )
    return ft.Row([boton, ordenar], spacing=18 * escala, alignment=ft.MainAxisAlignment.END)


def cabecera_catalogo(titulo, ancho, productos_categoria, controles):
    nombre = e.titulo_seccion(titulo, ancho)
    if productos_categoria is not None:
        cantidad = len(productos_categoria)
        resumen = "1 producto" if cantidad == 1 else f"{cantidad} productos"
        nombre = ft.Column([nombre, e.texto(resumen, 15, e.MEDIUM, e.SECUNDARIO)], spacing=4, tight=True)
    if controles is None:
        return nombre
    if ancho < 650:
        return ft.Column([nombre, controles], spacing=14, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    # El título puede ocupar dos líneas sin desplazar los botones.
    nombre.expand = True
    controles.tight = True
    return ft.Row([nombre, controles], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)


def crear_cuadricula(productos, ancho, escritorio, destacados, agregar_al_carrito):
    if not productos:
        return e.texto("No hay productos disponibles.", 16, e.MEDIUM, e.SECUNDARIO)

    # Ajusta aquí las columnas según el ancho disponible para las tarjetas.
    if escritorio:
        columnas = 5 if destacados else 4
    elif ancho >= 735:
        columnas = 3
    else:
        columnas = 2 if ancho >= 336 else 1

    espacio = e.ESPACIO_PRODUCTOS if ancho >= 500 else 8
    ancho_tarjeta = (ancho - espacio * (columnas - 1)) / columnas
    return ft.ResponsiveRow(
        [tarjeta_producto(producto, ancho_tarjeta, agregar_al_carrito) for producto in productos],
        columns=columnas, spacing=espacio, run_spacing=18,
    )


def crear_catalogo(
    titulo, productos, ancho, escritorio, *, agregar_al_carrito,
    destacados=False, mostrar_cantidad=False, controles=None,
):
    cabecera = cabecera_catalogo(titulo, ancho, productos if mostrar_cantidad else None, controles)
    return ft.Column(
        [cabecera, crear_cuadricula(productos, ancho, escritorio, destacados, agregar_al_carrito)],
        spacing=20, horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )
