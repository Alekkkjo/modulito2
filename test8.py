# test8.py
import pytest
from ejercicio8 import contar_vocales

def test8_vocales():
    assert contar_vocales("hola") == 2

def test8_sin_vocales():
    assert contar_vocales("rhythm") == 0
