import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ventas import calcular_total, aplicar_descuento, formatear_precio
import pytest


def test_calcular_total_basico():
    assert calcular_total(100, 3) == 300


def test_calcular_total_cero_cantidad():
    assert calcular_total(100, 0) == 0


def test_aplicar_descuento_diez_por_ciento():
    assert aplicar_descuento(1000, 10) == 900


def test_aplicar_descuento_cero():
    assert aplicar_descuento(1000, 0) == 1000


def test_aplicar_descuento_total():
    assert aplicar_descuento(1000, 100) == 0


def test_aplicar_descuento_invalido():
    with pytest.raises(ValueError):
        aplicar_descuento(1000, -5)

    with pytest.raises(ValueError):
        aplicar_descuento(1000, 101)


def test_formatear_precio():
    assert formatear_precio(1500) == "$1,500.00"
    assert formatear_precio(0) == "$0.00"


def test_calcular_iva_defecto():
    from ventas import calcular_iva
    assert calcular_iva(1000) == 210.0


def test_calcular_iva_tasa_personalizada():
    from ventas import calcular_iva
    assert calcular_iva(1000, 0.10) == 100.0


def test_calcular_iva_tasa_invalida():
    from ventas import calcular_iva
    with pytest.raises(ValueError):
        calcular_iva(1000, -0.5)
