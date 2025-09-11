# test9.py
import pytest
from ejercicio9 import es_primo

def test9_primo():
    assert es_primo(7) is True

def test9_no_primo():
    assert es_primo(9) is False
