def calcular_total(precio, cantidad):
    """Calcula el total de una venta."""
    return precio * cantidad


def aplicar_descuento(total, porcentaje):
    """Aplica un descuento porcentual al total."""
    if porcentaje < 0 or porcentaje > 100:
        raise ValueError("El porcentaje debe estar entre 0 y 100")
    return total * (1 - porcentaje / 100)


def formatear_precio(monto):
    """Formatea un monto como string de precio."""
    return f"${monto:,.2f}"


def calcular_iva(total, tasa=0.21):
    """Calcula el IVA sobre un total."""
    if tasa < 0:
        raise ValueError("La tasa de IVA no puede ser negativa")
    return round(total * tasa, 2)


if __name__ == "__main__":
    precio = 1500.0
    cantidad = 3
    total = calcular_total(precio, cantidad)
    total_con_descuento = aplicar_descuento(total, 10)
    print(f"Total: {formatear_precio(total)}")
    print(f"Con 10% de descuento: {formatear_precio(total_con_descuento)}")
