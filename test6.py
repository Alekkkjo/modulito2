# test6.py
import pytest
from ejercicio6 import suma_lista

def test6_suma_lista():
    assert suma_lista([1,2,3]) == 6

def test6_lista_vacia():
    assert suma_lista([]) == 0
