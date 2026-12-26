"""Categorías y productos de las vistas previas de la tienda."""

from frontend.catalogo import CATALOGO_PRODUCTOS

CATEGORIAS = {
    "laptops": {"nombre": "Laptops", "imagen": "categoria_laptops.png"},
    "celulares": {"nombre": "Celulares", "imagen": "categoria_celulares.png"},
    "audio": {"nombre": "Audio", "imagen": "categoria_audio.png"},
    "monitores": {"nombre": "Monitores", "imagen": "categoria_monitores.png"},
    "gaming": {"nombre": "Gaming", "imagen": "categoria_gaming.png"},
    "relojes": {"nombre": "Relojes", "imagen": "categoria_relojes.png"},
    "accesorios": {"nombre": "Accesorios", "imagen": "categoria_accesorios.png"},
}

# Las vistas comparten las fichas y el orden del catálogo.
PRODUCTOS = {categoria: [] for categoria in CATEGORIAS}
PRODUCTOS_POR_MARCA = {}
DESTACADOS = []
OFERTAS = []
NOVEDADES = []
for producto in CATALOGO_PRODUCTOS:
    PRODUCTOS[producto["categoria"]].append(producto)
    PRODUCTOS_POR_MARCA.setdefault(producto["marca"], []).append(producto)
    if producto["etiqueta"] in ("Nuevo", "Oferta"):
        DESTACADOS.append(producto)
    if producto["etiqueta"] == "Oferta":
        OFERTAS.append(producto)
    elif producto["etiqueta"] == "Nuevo":
        NOVEDADES.append(producto)
