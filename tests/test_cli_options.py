"""Option mix-ups that used to run nothing, or everything."""
import pytest

from agentcheck.cli import main

@pytest.mark.parametrize("given", ["", ",", " , "])
def test_an_empty_only_is_refused(given, tmp_path, capsys):
    with pytest.raises(SystemExit) as e:
        main([str(tmp_path), "--only", given])
    assert e.value.code == 2
    assert "name at least one tool" in capsys.readouterr().err
