# test11.py
import pytest
from ejercicio11 import celsius_a_fahrenheit

def test11_conversion():
    assert celsius_a_fahrenheit(0) == 32
    assert celsius_a_fahrenheit(100) == 212
