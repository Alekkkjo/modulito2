# test_ejercicio2.py

import pytest
import builtins

@pytest.mark.parametrize("inputs, expected_outputs", [
    (["guardar", "salir"], ["Guardando archivo...", "Saliendo del programa..."]),
    (["cargar", "salir"], ["Cargando archivo...", "Saliendo del programa..."]),
    (["loquesea", "salir"], ["Comando no válido", "Saliendo del programa..."]),
])
def test_interprete_comandos(monkeypatch, capsys, inputs, expected_outputs):
    input_iter = iter(inputs)
    monkeypatch.setattr(builtins, "input", lambda _: next(input_iter))
    from ejercicio2 import main
    main()
    salida = capsys.readouterr().out
    for esperado in expected_outputs:
        assert esperado in salida
