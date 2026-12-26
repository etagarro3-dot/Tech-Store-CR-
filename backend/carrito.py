"""Operaciones sobre el diccionario {id: cantidad} de una sola sesión."""

from decimal import Decimal

from frontend.catalogo import CATALOGO_PRODUCTOS


def obtener_producto_por_id(producto_id):
    """Solo admite IDs enteros y productos con un precio de venta válido."""
    if type(producto_id) is not int:
        return None

    for producto in CATALOGO_PRODUCTOS:
        if producto["id"] == producto_id:
            precio = producto.get("precio")
            if type(precio) not in (int, float, Decimal):
                return None
            if not Decimal(str(precio)).is_finite() or precio < 0:
                return None
            return producto
    return None


def agregar_producto(carrito, producto_id, cantidad=1):
    if type(cantidad) is not int or cantidad < 1:
        return False
    if obtener_producto_por_id(producto_id) is None:
        return False
    carrito[producto_id] = carrito.get(producto_id, 0) + cantidad
    return True


def ajustar_cantidad(carrito, producto_id, paso):
    """Los botones + y − cambian una unidad sin eliminar el artículo."""
    if type(paso) is not int or paso not in (-1, 1):
        return False
    if obtener_producto_por_id(producto_id) is None or producto_id not in carrito:
        return False
    nueva_cantidad = carrito[producto_id] + paso
    if nueva_cantidad < 1:
        return False
    carrito[producto_id] = nueva_cantidad
    return True


def eliminar_producto(carrito, producto_id):
    if obtener_producto_por_id(producto_id) is None or producto_id not in carrito:
        return False
    del carrito[producto_id]
    return True


def resumen_carrito(carrito):
    """Consulta los precios actuales. El catálogo ya incluye los descuentos."""
    articulos = []
    total = Decimal("0.00")
    for producto_id, cantidad in carrito.items():
        producto = obtener_producto_por_id(producto_id)
        if producto is None or type(cantidad) is not int or cantidad < 1:
            return None
        precio = Decimal(str(producto["precio"]))
        subtotal = precio * cantidad
        articulos.append({
            "producto": producto,
            "cantidad": cantidad,
            "precio": precio,
            "subtotal": subtotal,
        })
        total += subtotal
    return articulos, sum(carrito.values()), total
