# test4.py
import pytest
import ejercicio4

def test4_case1(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "4")
    with pytest.raises(SystemExit):
        ejercicio4
    captured = capsys.readouterr()
    assert captured.out.strip() != ""

def test4_case2(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "8")
    with pytest.raises(SystemExit):
        ejercicio4
    captured = capsys.readouterr()
    assert captured.out.strip() != ""
