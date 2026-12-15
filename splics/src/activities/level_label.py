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

from enum import Enum

# ---------------------------------------------------------------------------


class splicsLevelLabel(Enum):
    """The labels of the five difficulty levels of spli:cs.

    The value of each label names the level in English. A label carries no
    order: the levels are ordered by their keys (splicsLevel).

    :example:
    >>> splicsLevelLabel.EASY.value
    'easy'
    >>> splicsLevelLabel("brain-buster")
    <splicsLevelLabel.BRAIN_BUSTER: 'brain-buster'>
    >>> splicsLevelLabel("very easy")
    ValueError("'very easy' is not a valid splicsLevelLabel")

    """

    # TODO: The name of a level is to be shown in the language of the
    #       interface: it is to be taken from the translation of its value,
    #       in a .po file, with gettext.
    PIECE_OF_CAKE = "piece of cake"
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"
    BRAIN_BUSTER = "brain-buster"
