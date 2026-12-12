"""
:filename: tests.test_splicssg.py
:author: Brigitte Bigi
:contact: contact@sppas.org
:summary: Tests of the global settings of spli:cs.

..
    This file is part of spli:cs: <https://github.com/brigitte-bigi/spli-cs>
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

from splics.core.splicssg import splicsPathSettings
from splics.core.splicssg import splicsModuleSettings
from splics.core.splicssg import splics_paths
from splics.core.splicssg import splics_modules

# ---------------------------------------------------------------------------


class TestPathSettings(unittest.TestCase):
    """Test the statics paths of spli:cs."""

    def test_paths(self):
        """The statics are all gathered into the 'statics/' folder."""
        self.assertEqual(splics_paths.statics, "statics/")
        self.assertEqual(splics_paths.css, "statics/css/")
        self.assertEqual(splics_paths.js, "statics/js/")
        self.assertEqual(splics_paths.logos, "statics/logos/")
        self.assertEqual(splics_paths.images, "statics/images/")

    # -----------------------------------------------------------------------

    def test_with(self):
        """The 'with' statement gives the instance itself."""
        paths = splicsPathSettings()
        with paths as given:
            self.assertIs(given, paths)

    # -----------------------------------------------------------------------

    def test_immutable(self):
        """No attribute can be set, added or deleted."""
        paths = splicsPathSettings()
        with self.assertRaises(AttributeError):
            paths.css = "css/"
        with self.assertRaises(AttributeError):
            paths.fonts = "statics/fonts/"
        with self.assertRaises(AttributeError):
            del paths.css
        self.assertEqual(paths.css, "statics/css/")

# ---------------------------------------------------------------------------


class TestModuleSettings(unittest.TestCase):
    """Test the modules of spli:cs."""

    def test_modules(self):
        """The four modules of the application are declared."""
        self.assertEqual(splics_modules.discovery, "discovery")
        self.assertEqual(splics_modules.exploration, "exploration")
        self.assertEqual(splics_modules.recreation, "recreation")
        self.assertEqual(splics_modules.curiosity, "curiosity")

    # -----------------------------------------------------------------------

    def test_ordered(self):
        """The modules are given in their display order."""
        self.assertEqual(splics_modules.ordered, ("discovery", "exploration", "recreation", "curiosity"))

    # -----------------------------------------------------------------------

    def test_with(self):
        """The 'with' statement gives the instance itself."""
        modules = splicsModuleSettings()
        with modules as given:
            self.assertIs(given, modules)

    # -----------------------------------------------------------------------

    def test_immutable(self):
        """No attribute can be set, added or deleted."""
        modules = splicsModuleSettings()
        with self.assertRaises(AttributeError):
            modules.discovery = "learning"
        with self.assertRaises(AttributeError):
            modules.games = "games"
        with self.assertRaises(AttributeError):
            del modules.ordered
        self.assertEqual(modules.discovery, "discovery")
        self.assertEqual(len(modules.ordered), 4)


if __name__ == "__main__":
    unittest.main()
