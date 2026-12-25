"""Paleta, tipografía y medidas compartidas de TechStore."""

import flet as ft

# Identidad y fondos
AZUL = "#003BFF"
AZUL_BOTON = "#023AED"
DEGRADADO_BANNER = ["#001C78", "#00258E", "#004BD6", "#1676FF"]
FONDO_PIE = "#0A1638"
TEXTO = "#0B1028"
TITULO = "#090E24"
SECUNDARIO = "#555B6C"
AUXILIAR = "#6B7280"
BLANCO = "#FFFFFF"
FONDO = BLANCO
FONDO_BUSCADOR = "#EBEEF3"
FONDO_CATEGORIA = "#F0F3F6"
FONDO_TARJETA = BLANCO
BORDE_TARJETA = "#D1D5DB"
SEPARADOR = "#D9DEE7"
ESTRELLA = "#FFB800"
CONTADOR = AZUL
AZUL_CLARO = "#BFE1FF"
SOMBRA = "#090A1638"
ETIQUETAS = {
    "Nuevo": (AZUL_CLARO, "#003BDB"),
    "Oferta": ("#FF4141", BLANCO),
}

# Cada peso se carga desde su propio archivo local.
REGULAR = "Poppins"
MEDIUM = "PoppinsMedium"
SEMIBOLD = "PoppinsSemiBold"
BOLD = "PoppinsBold"
EXTRABOLD = "PoppinsExtraBold"
FUENTES = {
    REGULAR: "/fonts/Poppins-Regular.ttf",
    MEDIUM: "/fonts/Poppins-Medium.ttf",
    SEMIBOLD: "/fonts/Poppins-SemiBold.ttf",
    BOLD: "/fonts/Poppins-Bold.ttf",
    EXTRABOLD: "/fonts/Poppins-ExtraBold.ttf",
    "Inter": "/fonts/Inter.ttf",  # Poppins no contiene el símbolo ₡.
}

# Medidas de escritorio en píxeles. Los componentes reducen estas medidas en móvil.
ANCHO_MAXIMO = 1440
ESCRITORIO = 1000
TABLET = 700
ALTO_ENCABEZADO = 106
ALTO_NAVEGACION = 52
ALTO_BUSCADOR = 50
ALTO_PIE = 56
RADIO_BOTON = 8
RADIO_TARJETA = 12
RADIO_BANNER = 24
PROPORCION_BANNER = 2.2
ESPACIO_CATEGORIAS = 8
ESPACIO_PRODUCTOS = 12
ALTO_TARJETA = 396
ALTO_TARJETA_COMPACTA = 322
ANCHO_COMPACTO = 212
TAM_LOGO = 40
TAM_MENU = 18
TAM_BANNER = 66
TAM_TITULO = 38
TAM_CATEGORIA = 19
TAM_PRODUCTO = 19
TAM_PRECIO = 25


def texto(valor, tamano, fuente=MEDIUM, color=TEXTO, *, alto=1.2, letras=0, **opciones):
    return ft.Text(
        valor,
        size=tamano,
        font_family=fuente,
        color=color,
        style=ft.TextStyle(height=alto, letter_spacing=letras),
        **opciones,
    )


def titulo_seccion(titulo, ancho):
    tamano = TAM_TITULO if ancho >= 968 else min(32, max(21, ancho * 0.061))
    return texto(titulo, tamano, EXTRABOLD, TITULO, letras=-tamano * 0.035)
