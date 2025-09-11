# test3.py
import pytest
import ejercicio3

def test3_case1(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "3")
    with pytest.raises(SystemExit):
        ejercicio3
    captured = capsys.readouterr()
    assert captured.out.strip() != ""

def test3_case2(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "7")
    with pytest.raises(SystemExit):
        ejercicio3
    captured = capsys.readouterr()
    assert captured.out.strip() != ""
