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

# Las categorías y los destacados comparten las fichas y el orden del catálogo.
PRODUCTOS = {categoria: [] for categoria in CATEGORIAS}
DESTACADOS = []
for producto in CATALOGO_PRODUCTOS:
    PRODUCTOS[producto["categoria"]].append(producto)
    if producto["destacado"]:
        DESTACADOS.append(producto)
