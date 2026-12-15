"""
:filename: splics.src.activities.level.py
:author: Brigitte Bigi
:contact: contact@sppas.org
:summary: A difficulty level of spli:cs.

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

from .level_label import splics_level_labels

# ---------------------------------------------------------------------------


class splicsLevel:
    """A difficulty level of spli:cs.

    A difficulty level is one of the five levels of the application, from
    the easiest to the hardest: piece of cake, easy, medium, hard and
    brain-buster. An activity is offered at one or more levels, a pathway
    is of one level, and the preferences of an account hold the level
    proposed by default. A level also measures what a requirement asks for
    in a skill.

    A level is part of the fixed knowledge of spli:cs: it receives all its
    attributes when it is created, and none of them can be changed
    afterwards. The other classes refer to a level by its key.

    The key orders the levels, from the easiest to the hardest, and two
    levels are compared by their keys: an algorithm can then tell which
    level is the easier, check that a level lies between a minimum and a
    maximum, or sort a list of levels. Two levels of the same key are equal.
    A level is ordered with a level only: ordering it with a value of
    another type raises TypeError, and such a value is never equal to it.

    :example:
    >>> level = splicsLevel(2, splics_level_labels.easy)
    >>> level.get_level()
    2
    >>> level.get_label()
    'easy'
    >>> level < splicsLevel(3, splics_level_labels.medium)
    True

    """

    def __init__(self, level: int, label: str):
        """Create a difficulty level from its key and its label.

        Both values are checked before anything is stored: an invalid value
        is refused, and no level is created.

        :example:
        >>> splicsLevel(1, splics_level_labels.piece_of_cake).get_label()
        'piece of cake'
        >>> splicsLevel(-1, splics_level_labels.easy)
        ValueError("Given level must be a positive or zero integer. Got '-1' instead.")
        >>> splicsLevel(1, "very easy")
        ValueError("Given label must be one of the five difficulty levels. Got 'very easy' instead.")

        :param level: (int) The key of the level: a positive or zero integer, which orders the levels
        :param label: (str) The label of the level, one of the five difficulty levels
        :raises: TypeError: The given key is not an integer
        :raises: ValueError: The given key is negative
        :raises: TypeError: The given label is not a string
        :raises: ValueError: The given label is not one of the five difficulty levels

        """
        # The type is compared exactly, so that a boolean, which Python
        # derives from int, is refused as a key.
        if type(level) is not int:
            raise TypeError(f"Given level must be an integer. "
                            f"Got '{type(level)}' instead.")
        if level < 0:
            raise ValueError(f"Given level must be a positive or zero integer. "
                             f"Got '{level}' instead.")
        if type(label) is not str:
            raise TypeError(f"Given label must be a string. "
                            f"Got '{type(label)}' instead.")
        if label not in splics_level_labels:
            raise ValueError(f"Given label must be one of the five difficulty levels. "
                             f"Got '{label}' instead.")

        # The key of the level, by which the other classes refer to it, and
        # which orders the levels from the easiest to the hardest.
        # It is given at the creation, and never changes.
        self.__level = level

        # The label of the level, one of the five difficulty levels.
        # It is given at the creation, and never changes.
        self.__label = label

    # -----------------------------------------------------------------------
    # Public methods
    # -----------------------------------------------------------------------

    def get_level(self) -> int:
        """Return the key of the level.

        :return: (int) The key, a positive or zero integer

        """
        return self.__level

    # -----------------------------------------------------------------------

    def get_label(self) -> str:
        """Return the label of the level.

        :return: (str) The label, one of the five difficulty levels

        """
        return self.__label

    # -----------------------------------------------------------------------
    # Overrides
    # -----------------------------------------------------------------------

    def __lt__(self, other) -> bool:
        """Return True if this level is easier than the other one.

        A value which is not a splicsLevel is not compared: Python then
        raises TypeError.

        :param other: (splicsLevel) The level to compare with
        :raises: TypeError: The other value is not a splicsLevel
        :return: (bool) True if the key of this level is lower than the key of the other one

        """
        if type(other) is not splicsLevel:
            return NotImplemented
            
        return self.__level < other.__level

    # -----------------------------------------------------------------------

    def __le__(self, other) -> bool:
        """Return True if this level is easier than the other one, or as hard.

        A value which is not a splicsLevel is not compared: Python then
        raises TypeError.

        :param other: (splicsLevel) The level to compare with
        :raises: TypeError: The other value is not a splicsLevel
        :return: (bool) True if the key of this level is lower than the key of the other one, or equal

        """
        if type(other) is not splicsLevel:
            return NotImplemented
            
        return self.__level <= other.__level

    # -----------------------------------------------------------------------

    def __gt__(self, other) -> bool:
        """Return True if this level is harder than the other one.

        A value which is not a splicsLevel is not compared: Python then
        raises TypeError.

        :param other: (splicsLevel) The level to compare with
        :raises: TypeError: The other value is not a splicsLevel
        :return: (bool) True if the key of this level is higher than the key of the other one

        """
        if type(other) is not splicsLevel:
            return NotImplemented
            
        return self.__level > other.__level

    # -----------------------------------------------------------------------

    def __ge__(self, other) -> bool:
        """Return True if this level is harder than the other one, or as hard.

        A value which is not a splicsLevel is not compared: Python then
        raises TypeError.

        :param other: (splicsLevel) The level to compare with
        :raises: TypeError: The other value is not a splicsLevel
        :return: (bool) True if the key of this level is higher than the key of the other one, or equal

        """
        if type(other) is not splicsLevel:
            return NotImplemented
            
        return self.__level >= other.__level

    # -----------------------------------------------------------------------

    def __eq__(self, other) -> bool:
        """Return True if this level and the other one have the same key.

        A value which is not a splicsLevel is not compared: Python then
        answers that it is not equal to the level.

        :param other: (splicsLevel) The level to compare with
        :return: (bool) True if the key of this level is equal to the key of the other one

        """
        if type(other) is not splicsLevel:
            return NotImplemented

        return self.__level == other.__level

    # -----------------------------------------------------------------------

    def __hash__(self) -> int:
        """Return the hash of the level, which is the hash of its key.

        Two equal levels have the same hash, so that a level can be an item
        of a set, or a key of a dictionary.

        :return: (int) The hash of the key

        """
        return hash(self.__level)
