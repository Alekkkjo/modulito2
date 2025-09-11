# test10.py
import pytest
from ejercicio10 import fibonacci

def test10_fibo_base():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1

def test10_fibo_numero():
    assert fibonacci(6) == 8
