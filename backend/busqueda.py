"""Búsqueda, filtros y orden de los productos del catálogo."""

import re
import unicodedata


def _normalizar(texto):
    texto = " ".join(texto.casefold().split())
    return "".join(c for c in unicodedata.normalize("NFD", texto) if not unicodedata.combining(c))


def buscar_productos(productos, consulta):
    texto = _normalizar(consulta)
    if not texto:
        return productos

    # Un número solo o escrito como «ID 13» identifica una ficha exacta.
    identificador = re.fullmatch(r"(?:id\s*:?\s*|#\s*)?([0-9]+)", texto)
    if identificador:
        numero = identificador.group(1).lstrip("0") or "0"
        return [producto for producto in productos if str(producto["id"]) == numero]

    coincidencias = []
    for producto in productos:
        nombre = _normalizar(producto["nombre"])
        nombre_completo = _normalizar(producto["marca"]) + " " + nombre
        # Por ejemplo, «iPhone 15» debe mostrar solo ese modelo.
        if texto == nombre or texto == nombre_completo:
            return [producto]
        if texto in nombre_completo:
            coincidencias.append(producto)
    return coincidencias


def leer_rango_precios(minimo, maximo):
    """Acepta colones enteros con o sin puntos de millares y límites opcionales."""
    limites = {}
    for campo, texto in (("minimo", minimo), ("maximo", maximo)):
        texto = texto.strip()
        if not texto:
            continue
        if not re.fullmatch(r"[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+", texto):
            raise ValueError("Escribe precios enteros en colones, por ejemplo 25.000.")
        limites[campo] = int(texto.replace(".", ""))
    if "maximo" in limites and limites.get("minimo", 0) > limites["maximo"]:
        raise ValueError("El precio mínimo no puede superar el máximo.")
    return limites


def filtrar_y_ordenar(productos, filtros, orden):
    """Combina los filtros sin modificar las listas originales del catálogo."""
    for campo in ("categoria", "marca", "etiqueta"):
        if campo in filtros:
            productos = [p for p in productos if p[campo] == filtros[campo]]
    if "minimo" in filtros:
        productos = [p for p in productos if p["precio"] >= filtros["minimo"]]
    if "maximo" in filtros:
        productos = [p for p in productos if p["precio"] <= filtros["maximo"]]

    # Un signo menos delante del campo indica orden descendente.
    campo_orden = orden.removeprefix("-")

    def clave(producto):
        valor = producto[campo_orden]
        return _normalizar(valor) if campo_orden == "nombre" else valor

    return sorted(productos, key=clave, reverse=orden.startswith("-"))
