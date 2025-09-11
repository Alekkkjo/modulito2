# test15.py
import pytest
from ejercicio15 import contar_palabras

def test15_contar():
    assert contar_palabras("hola mundo hola") == {"hola":2, "mundo":1}

def test15_vacio():
    assert contar_palabras("") == {}
