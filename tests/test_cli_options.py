"""Option mix-ups that used to run nothing, or everything."""
import pytest

from agentcheck.cli import main

@pytest.mark.parametrize("given", ["", ",", " , "])
def test_an_empty_only_is_refused(given, tmp_path, capsys):
    with pytest.raises(SystemExit) as e:
        main([str(tmp_path), "--only", given])
    assert e.value.code == 2
    assert "name at least one tool" in capsys.readouterr().err

def test_only_and_skip_that_cancel_out_are_refused(tmp_path, capsys):
    assert main([str(tmp_path), "--only", "leash", "--skip", "leash"]) == 2
    err = capsys.readouterr().err
    assert "no tool left to run" in err
