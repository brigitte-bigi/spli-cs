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
from splics.src.activities.level_label import splics_level_labels

# ---------------------------------------------------------------------------


class TestLevelLabel(unittest.TestCase):
    """Test the labels of the difficulty levels of spli:cs."""

    def test_init(self):
        """The five difficulty levels are created, with their values."""
        # The values of the ENUM of the table LEVEL.
        self.assertEqual(splics_level_labels.piece_of_cake, "piece of cake")
        self.assertEqual(splics_level_labels.easy, "easy")
        self.assertEqual(splics_level_labels.medium, "medium")
        self.assertEqual(splics_level_labels.hard, "hard")
        self.assertEqual(splics_level_labels.brain_buster, "brain-buster")

        # The instance is frozen as soon as it is created.
        labels = splicsLevelLabel()
        with self.assertRaises(AttributeError):
            labels.easy = "very easy"

    # -----------------------------------------------------------------------

    def test_enter(self):
        """A with statement gives the instance itself."""
        labels = splicsLevelLabel()
        with labels as entered:
            self.assertIs(entered, labels)
            self.assertEqual(entered.medium, "medium")

    # -----------------------------------------------------------------------

    def test_exit(self):
        """Leaving a with statement leaves the labels as they were."""
        with splicsLevelLabel() as labels:
            pass
        self.assertEqual(labels.hard, "hard")
        self.assertTrue("hard" in labels)

    # -----------------------------------------------------------------------

    def test_contains(self):
        """A value is one of the labels only if it is equal to one of the five."""
        for value in ("piece of cake", "easy", "medium", "hard", "brain-buster"):
            self.assertTrue(value in splics_level_labels)

        # A string which is not one of the five difficulty levels is not a label,
        # the name of a member included.
        for value in ("", "Easy", " easy", "very easy", "piece-of-cake", "piece_of_cake"):
            self.assertFalse(value in splics_level_labels)

        # A value which is not a string is not a label, the frozen flag included.
        for value in (True, False, 1, None, ["easy"], b"easy"):
            self.assertFalse(value in splics_level_labels)

    # -----------------------------------------------------------------------

    def test_setattr(self):
        """No label can be changed, and no attribute can be added."""
        with self.assertRaises(AttributeError):
            splics_level_labels.easy = "very easy"
        with self.assertRaises(AttributeError):
            splics_level_labels.very_easy = "very easy"
        with self.assertRaises(AttributeError):
            splics_level_labels._is_frozen = False
        self.assertEqual(splics_level_labels.easy, "easy")
        self.assertFalse("very easy" in splics_level_labels)

    # -----------------------------------------------------------------------

    def test_delattr(self):
        """No label can be deleted."""
        with self.assertRaises(AttributeError):
            del splics_level_labels.easy
        with self.assertRaises(AttributeError):
            del splics_level_labels._is_frozen
        self.assertEqual(splics_level_labels.easy, "easy")


if __name__ == "__main__":
    unittest.main()
