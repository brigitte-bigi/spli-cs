"""
:filename: tests.test_level_label.py
:author: Brigitte Bigi
:contact: contact@sppas.org
:summary: Tests of the labels of the difficulty levels of spli:cs.

.. _This file is part of spli:cs: https://github.com/brigitte-bigi/spli-cs
..
    -------------------------------------------------------------------------

    Copyright (C) 2026  Brigitte Bigi, CNRS
    Laboratoire Parole et Langage, Aix-en-Provence, France

    This program is free software: you can redistribute it and/or modify
    it under the terms of the GNU Affero General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU Affero General Public License for more details.

    You should have received a copy of the GNU Affero General Public License
    along with this program.  If not, see <https://www.gnu.org/licenses/>.

    This banner notice must not be removed.

    -------------------------------------------------------------------------

"""

import unittest

from splics.src.activities.level_label import splicsLevelLabel

# ---------------------------------------------------------------------------


class TestLevelLabel(unittest.TestCase):
    """Test the labels of the difficulty levels of spli:cs."""

    def test_members(self):
        """The five difficulty levels are declared, and nothing else."""
        # The values of the ENUM of the table LEVEL.
        expected = {"piece of cake", "easy", "medium", "hard", "brain-buster"}
        self.assertEqual({label.value for label in splicsLevelLabel}, expected)
        self.assertEqual(len(splicsLevelLabel), 5)

        # Each label is found from its value.
        self.assertIs(splicsLevelLabel("piece of cake"), splicsLevelLabel.PIECE_OF_CAKE)
        self.assertIs(splicsLevelLabel("brain-buster"), splicsLevelLabel.BRAIN_BUSTER)

        # A value which is not one of the five difficulty levels has no label.
        for value in ("", "Easy", " easy", "very easy", "piece-of-cake"):
            with self.assertRaises(ValueError):
                splicsLevelLabel(value)

        # A label carries no order: two labels are not compared.
        with self.assertRaises(TypeError):
            splicsLevelLabel.EASY < splicsLevelLabel.MEDIUM


if __name__ == "__main__":
    unittest.main()
