# SPDX-License-Identifier: GPL-3.0-or-later

"""Tests for the BASIC string functions.

Run from the project folder with: python -m unittest discover tests -t .
"""

import io
import unittest
from contextlib import redirect_stdout

from lexer import Lexer
from program import Program


def run_basic(*lines):
    """Runs the numbered BASIC lines and returns what they print"""
    lexer = Lexer()
    program = Program()
    for line in lines:
        program.add_stmt(lexer.tokenize(line))

    output = io.StringIO()
    with redirect_stdout(output):
        program.execute()
    return output.getvalue()


class TestRight(unittest.TestCase):

    def right(self, count):
        return run_basic('10 PRINT "[" + RIGHT$("HELLO", ' + count + ') + "]"').strip()

    def test_returns_rightmost_characters(self):
        self.assertEqual(self.right('2'), '[LO]')

    def test_zero_characters_is_an_empty_string(self):
        self.assertEqual(self.right('0'), '[]')

    def test_count_longer_than_the_string(self):
        self.assertEqual(self.right('9'), '[HELLO]')


if __name__ == '__main__':
    unittest.main()
