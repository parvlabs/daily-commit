"""Unit tests for scripts/cli.py."""

import io
from contextlib import redirect_stdout
import unittest

from scripts.cli import COMMANDS, main


class TestCli(unittest.TestCase):
    def test_help_lists_commands(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(["--help"])
        self.assertEqual(code, 0)
        self.assertIn("stats", buf.getvalue())
        self.assertIn("milestones", buf.getvalue())

    def test_unknown_command_returns_nonzero(self) -> None:
        self.assertEqual(main(["does-not-exist"]), 1)

    def test_expected_commands_registered(self) -> None:
        for name in (
            "stats",
            "weekly",
            "monthly",
            "yearly",
            "recent",
            "history",
            "repair",
            "ics",
            "check",
            "milestones",
            "markdown",
        ):
            self.assertIn(name, COMMANDS)


if __name__ == "__main__":
    unittest.main()
