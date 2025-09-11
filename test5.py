# test5.py
import pytest
import ejercicio5

def test5_case1(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "hola")
    with pytest.raises(SystemExit):
        ejercicio5
    captured = capsys.readouterr()
    assert captured.out.strip() != ""

def test5_case2(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "python")
    with pytest.raises(SystemExit):
        ejercicio5
    captured = capsys.readouterr()
    assert captured.out.strip() != ""
