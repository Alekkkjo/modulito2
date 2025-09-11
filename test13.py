# test13.py
import pytest
from ejercicio13 import suma_digitos

def test13_suma_digitos():
    assert suma_digitos(123) == 6

def test13_numero_unico():
    assert suma_digitos(7) == 7
