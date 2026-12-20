"""Option mix-ups that used to run nothing, or everything."""
import contextlib
import io
import tempfile
import unittest

from agentcheck.cli import main


def run(*args):
    err = io.StringIO()
    with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stderr(err):
        try:
            code = main([folder, *args])
        except SystemExit as e:
            code = e.code
    return code, err.getvalue()


class OptionTests(unittest.TestCase):
    def test_an_empty_only_is_refused(self):
        for given in ("", ",", " , "):
            with self.subTest(given=given):
                code, err = run("--only", given)
                self.assertEqual(code, 2)
                self.assertIn("name at least one tool", err)

    def test_only_and_skip_that_cancel_out_are_refused(self):
        code, err = run("--only", "leash", "--skip", "leash")
        self.assertEqual(code, 2)
        self.assertIn("no tool left to run", err)


if __name__ == "__main__":
    unittest.main()
