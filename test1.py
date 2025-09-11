# test_ejercicio1.py
import pytest
from unittest import mock
from io import StringIO
import builtins

@pytest.mark.parametrize("edad_input, estudiante_input, expected_output", [
    ("10", "no", "El precio de la entrada es: $10000\n"),
    ("15", "no", "El precio de la entrada es: $15000\n"),
    ("18", "no", "El precio de la entrada es: $20000\n"),
    ("10", "si", "El precio de la entrada es: $9000.0\n"),
    ("17", "si", "El precio de la entrada es: $13500.0\n"),
    ("25", "si", "El precio de la entrada es: $18000.0\n"),
])
def test_precio_entrada(monkeypatch, capsys, edad_input, estudiante_input, expected_output):
    inputs = iter([edad_input, estudiante_input])
    monkeypatch.setattr(builtins, 'input', lambda _: next(inputs))
    from ejercicio1 import main
    main()
    captured = capsys.readouterr()
    assert captured.out == expected_output
