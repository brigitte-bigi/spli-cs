"""
:filename: splics.src.activities.level_label.py
:author: Brigitte Bigi
:contact: contact@sppas.org
:summary: The labels of the five difficulty levels of spli:cs.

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

# ---------------------------------------------------------------------------


class splicsLevelLabel:
    """Immutable class of the labels of the five difficulty levels of spli:cs.

    Each member is the label of a difficulty level, which names the level in
    English. A label carries no order: the levels are ordered by their keys
    (splicsLevel). The labels are read by their names, and none of them can
    be set, changed or deleted.

    The single instance splics_level_labels is created by this file: the
    other classes use it to read a label, and to check that a value is one
    of the five labels.

    :example:
    >>> with splicsLevelLabel() as labels:
    >>>     print(labels.easy)
    easy
    >>> "brain-buster" in splics_level_labels
    True
    >>> "very easy" in splics_level_labels
    False
    >>> splics_level_labels.easy = "very easy"
    AttributeError("splicsLevelLabel object is immutable")

    """

    def __init__(self):
        """Create the labels of the five difficulty levels.

        """
        # Whether the labels can no longer be set: False while they are
        # created, True as soon as they are.
        self._is_frozen = False

        # TODO: The name of a level is to be shown in the language of the
        #       interface: it is to be taken from the translation of its value,
        #       in a .po file, with gettext.
        self.__dict__ = dict(
            piece_of_cake="piece of cake",
            easy="easy",
            medium="medium",
            hard="hard",
            brain_buster="brain-buster"
        )

        # Freeze the instance
        self._is_frozen = True

    # -----------------------------------------------------------------------
    # Overrides
    # -----------------------------------------------------------------------

    def __enter__(self):
        """Return the instance, for a with statement.

        :return: (splicsLevelLabel) This instance

        """
        return self

    # -----------------------------------------------------------------------

    def __exit__(self, exc_type, exc_value, traceback):
        """Leave the with statement: nothing is to be released.

        """
        pass

    # -----------------------------------------------------------------------

    def __contains__(self, value) -> bool:
        """Return True if the given value is one of the five labels.

        :example:
        >>> "medium" in splics_level_labels
        True
        >>> "Medium" in splics_level_labels
        False

        :param value: (any) The value to check
        :return: (bool) True if the value is equal to one of the labels

        """
        # The dictionary also holds the boolean _is_frozen, which is not a
        # label: a value which is not a string is never a label.
        if type(value) is not str:
            return False

        return value in self.__dict__.values()

    # -----------------------------------------------------------------------

    def __setattr__(self, key, value):
        """Set an attribute while the instance is created, and never after.

        :param key: (str) The name of the attribute
        :param value: (any) The value of the attribute
        :raises: AttributeError: The instance is frozen

        """
        if getattr(self, "_is_frozen", False):
            raise AttributeError(f"{self.__class__.__name__} object is immutable")

        super().__setattr__(key, value)

    # -----------------------------------------------------------------------

    def __delattr__(self, key):
        """Never delete an attribute of the frozen instance.

        :param key: (str) The name of the attribute
        :raises: AttributeError: The instance is frozen

        """
        if getattr(self, "_is_frozen", False):
            raise AttributeError(f"{self.__class__.__name__} object is immutable")

        super().__delattr__(key)

# ---------------------------------------------------------------------------


# Instantiate the labels of the difficulty levels of spli:cs
splics_level_labels = splicsLevelLabel()
