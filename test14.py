# test14.py
import pytest
from ejercicio14 import ordenar_lista

def test14_ordenar():
    assert ordenar_lista([3,1,2]) == [1,2,3]

def test14_ordenar_vacia():
    assert ordenar_lista([]) == []
