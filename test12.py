# test12.py
import pytest
from ejercicio12 import es_palindromo

def test12_palindromo():
    assert es_palindromo("oso") is True

def test12_no_palindromo():
    assert es_palindromo("python") is False
