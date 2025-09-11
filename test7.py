# test7.py
import pytest
from ejercicio7 import mayor

def test7_mayor():
    assert mayor(5, 10) == 10

def test7_iguales():
    assert mayor(7, 7) == 7
