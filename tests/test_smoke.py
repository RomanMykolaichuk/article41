from article41 import __version__
from article41.__main__ import main


def test_version():
    assert __version__ == "0.1.0"


def test_cli(capsys):
    main()
    assert "no experimental results" in capsys.readouterr().out
