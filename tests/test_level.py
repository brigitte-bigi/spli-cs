"""
:filename: tests.test_level.py
:author: Brigitte Bigi
:contact: contact@sppas.org
:summary: Tests of a difficulty level of spli:cs.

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
from splics.src.activities.level import splicsLevel

# ---------------------------------------------------------------------------


class TestLevel(unittest.TestCase):
    """Test a difficulty level of spli:cs."""

    def test_init(self):
        """A level is created from a valid key and label, and refuses any other."""
        # Each of the five difficulty levels is created, and keeps what it was given.
        for key, label in enumerate(splicsLevelLabel, start=1):
            level = splicsLevel(key, label)
            self.assertEqual(level.get_level(), key)
            self.assertIs(level.get_label(), label)

        # Zero is a valid key.
        level = splicsLevel(0, splicsLevelLabel.EASY)
        self.assertEqual(level.get_level(), 0)

        # The attributes are private: nothing but the two get functions is public.
        public_names = [name for name in dir(level) if name.startswith("_") is False]
        self.assertEqual(public_names, ["get_label", "get_level"])
        self.assertFalse(hasattr(level, "level"))
        self.assertFalse(hasattr(level, "label"))
        self.assertFalse(hasattr(level, "__level"))
        self.assertFalse(hasattr(level, "__label"))

        # A key which is not an integer is refused, a boolean included.
        for key in (1.0, True, False, "1", None, [1]):
            with self.assertRaises(TypeError):
                splicsLevel(key, splicsLevelLabel.EASY)

        # A negative key is refused.
        for key in (-1, -100):
            with self.assertRaises(ValueError):
                splicsLevel(key, splicsLevelLabel.EASY)

        # A label which is not a splicsLevelLabel is refused, its value included.
        for label in ("easy", "very easy", None, 1, ["easy"]):
            with self.assertRaises(TypeError):
                splicsLevel(1, label)

        # The type of the key is checked before its value, and before the label.
        with self.assertRaises(TypeError):
            splicsLevel(-1.0, "very easy")

    # -----------------------------------------------------------------------

    def test_get_level(self):
        """The key of the level is returned, as an integer."""
        level = splicsLevel(3, splicsLevelLabel.MEDIUM)
        self.assertEqual(level.get_level(), 3)
        self.assertIs(type(level.get_level()), int)

        level = splicsLevel(0, splicsLevelLabel.MEDIUM)
        self.assertEqual(level.get_level(), 0)

    # -----------------------------------------------------------------------

    def test_get_label(self):
        """The label of the level is returned, as a splicsLevelLabel."""
        level = splicsLevel(5, splicsLevelLabel.BRAIN_BUSTER)
        self.assertIs(level.get_label(), splicsLevelLabel.BRAIN_BUSTER)
        self.assertIs(type(level.get_label()), splicsLevelLabel)

        level = splicsLevel(1, splicsLevelLabel.PIECE_OF_CAKE)
        self.assertIs(level.get_label(), splicsLevelLabel.PIECE_OF_CAKE)

    # -----------------------------------------------------------------------

    def test_lt(self):
        """A level is easier than another one if its key is lower."""
        levels = self.__levels()
        for i in range(len(levels)):
            for j in range(len(levels)):
                self.assertEqual(levels[i] < levels[j], i < j)

        # A level is compared with a level only.
        with self.assertRaises(TypeError):
            levels[0] < splicsLevelLabel.EASY
        with self.assertRaises(TypeError):
            levels[0] < 0

    # -----------------------------------------------------------------------

    def test_le(self):
        """A level is easier than another one, or as hard, if its key is lower, or equal."""
        levels = self.__levels()
        for i in range(len(levels)):
            for j in range(len(levels)):
                self.assertEqual(levels[i] <= levels[j], i <= j)

        # Two levels of the same key are as hard.
        self.assertTrue(splicsLevel(4, splicsLevelLabel.HARD) <= splicsLevel(4, splicsLevelLabel.HARD))

        # A level is compared with a level only.
        with self.assertRaises(TypeError):
            levels[0] <= splicsLevelLabel.EASY
        with self.assertRaises(TypeError):
            levels[0] <= 0

    # -----------------------------------------------------------------------

    def test_gt(self):
        """A level is harder than another one if its key is higher."""
        levels = self.__levels()
        for i in range(len(levels)):
            for j in range(len(levels)):
                self.assertEqual(levels[i] > levels[j], i > j)

        # A level is compared with a level only.
        with self.assertRaises(TypeError):
            levels[0] > splicsLevelLabel.EASY
        with self.assertRaises(TypeError):
            levels[0] > 0

    # -----------------------------------------------------------------------

    def test_ge(self):
        """A level is harder than another one, or as hard, if its key is higher, or equal."""
        levels = self.__levels()
        for i in range(len(levels)):
            for j in range(len(levels)):
                self.assertEqual(levels[i] >= levels[j], i >= j)

        # Two levels of the same key are as hard.
        self.assertTrue(splicsLevel(4, splicsLevelLabel.HARD) >= splicsLevel(4, splicsLevelLabel.HARD))

        # A level is compared with a level only.
        with self.assertRaises(TypeError):
            levels[0] >= splicsLevelLabel.EASY
        with self.assertRaises(TypeError):
            levels[0] >= 0

    # -----------------------------------------------------------------------

    def test_eq(self):
        """Two levels are equal if they have the same key."""
        levels = self.__levels()
        for i in range(len(levels)):
            for j in range(len(levels)):
                self.assertEqual(levels[i] == levels[j], i == j)
                self.assertEqual(levels[i] != levels[j], i != j)

        # Two distinct objects of the same key are equal.
        self.assertTrue(splicsLevel(2, splicsLevelLabel.EASY) == splicsLevel(2, splicsLevelLabel.EASY))

        # A value which is not a level is never equal to a level, its key and its label included.
        self.assertFalse(levels[1] == 2)
        self.assertFalse(levels[1] == splicsLevelLabel.EASY)
        self.assertFalse(levels[1] == None)
        self.assertTrue(levels[1] != 2)

    # -----------------------------------------------------------------------

    def test_hash(self):
        """Two equal levels have the same hash, and a level can be an item of a set."""
        first = splicsLevel(2, splicsLevelLabel.EASY)
        second = splicsLevel(2, splicsLevelLabel.EASY)
        self.assertEqual(hash(first), hash(second))

        # Two equal levels are one item of a set, and one key of a dictionary.
        self.assertEqual(len({first, second}), 1)
        self.assertEqual(len({first: "a", second: "b"}), 1)

        # The five levels are five items of a set.
        self.assertEqual(len(set(self.__levels())), 5)

    # -----------------------------------------------------------------------

    def __levels(self) -> list:
        """Return the five levels, from the easiest to the hardest.

        :return: (list) The five splicsLevel, of keys 1 to 5

        """
        return [splicsLevel(1, splicsLevelLabel.PIECE_OF_CAKE),
                splicsLevel(2, splicsLevelLabel.EASY),
                splicsLevel(3, splicsLevelLabel.MEDIUM),
                splicsLevel(4, splicsLevelLabel.HARD),
                splicsLevel(5, splicsLevelLabel.BRAIN_BUSTER)]


if __name__ == "__main__":
    unittest.main()
