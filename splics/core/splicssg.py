"""
:filename: splics.core.splicssg.py
:author: Brigitte Bigi
:contact: contact@sppas.org
:summary: The global settings of spli:cs.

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

from __future__ import annotations

# ---------------------------------------------------------------------------


class splicsPathSettings:
    """Immutable class to manage the statics paths of spli:cs.

    The statics of spli:cs are all gathered into its "statics/" folder.

    :Example:
    >>> with splicsPathSettings() as paths:
    >>>     print(paths.css)
    >>>     # Outputs the relative path to the CSS of spli:cs

    """

    def __init__(self):
        """Create the splicsPathSettings dictionary.

        """
        # Temporarily mutable
        self._is_frozen = False
        # Where the statics of spli:cs are served from
        statics = "statics/"

        # Define the relative paths
        self.__dict__ = dict(
            statics=statics,
            css=statics + "css/",
            js=statics + "js/",
            logos=statics + "logos/",
            images=statics + "images/"
        )

        # Freeze the instance
        self._is_frozen = True

    # -----------------------------------------------------------------------
    # Overloads
    # -----------------------------------------------------------------------

    def __enter__(self):
        return self

    # -----------------------------------------------------------------------

    def __exit__(self, exc_type, exc_value, traceback):
        pass

    # -----------------------------------------------------------------------

    def __setattr__(self, key, value):
        """Override to prevent any attribute setter."""
        if getattr(self, "_is_frozen", False):
            raise AttributeError(f"{self.__class__.__name__} object is immutable")
        super().__setattr__(key, value)

    # -----------------------------------------------------------------------

    def __delattr__(self, key):
        """Override to prevent any attribute deletion."""
        if getattr(self, "_is_frozen", False):
            raise AttributeError(f"{self.__class__.__name__} object is immutable")
        super().__delattr__(key)

# ---------------------------------------------------------------------------


class splicsModuleSettings:
    """Immutable class of the modules of spli:cs.

    The applications of spli:cs are sorted into the four modules of the
    application. Each application declares its module by setting its MODULE
    member to one of the members of this class:

    >>> MODULE = splics_modules.discovery

    The `ordered` member gives the modules in their display order, for the
    home page to show one module after the other.

    :Example:
    >>> with splicsModuleSettings() as modules:
    >>>     print(modules.discovery)

    """

    def __init__(self):
        """Create the splicsModuleSettings dictionary.

        """
        # Temporarily mutable
        self._is_frozen = False
        self.__dict__ = dict(
            # The module dedicated to learning.
            discovery="discovery",
            # The module dedicated to self-tests.
            exploration="exploration",
            # The module dedicated to consolidating what has been learned.
            recreation="recreation",
            # The module dedicated to curiosity.
            curiosity="curiosity"
        )
        # The four modules, in display order.
        self.ordered = (self.discovery, self.exploration, self.recreation, self.curiosity)
        # Freeze the instance
        self._is_frozen = True

    # -----------------------------------------------------------------------
    # Overloads
    # -----------------------------------------------------------------------

    def __enter__(self):
        return self

    # -----------------------------------------------------------------------

    def __exit__(self, exc_type, exc_value, traceback):
        pass

    # -----------------------------------------------------------------------

    def __setattr__(self, key, value):
        """Override to prevent any attribute setter."""
        if getattr(self, "_is_frozen", False):
            raise AttributeError(f"{self.__class__.__name__} object is immutable")
        super().__setattr__(key, value)

    # -----------------------------------------------------------------------

    def __delattr__(self, key):
        """Override to prevent any attribute deletion."""
        if getattr(self, "_is_frozen", False):
            raise AttributeError(f"{self.__class__.__name__} object is immutable")
        super().__delattr__(key)

# ---------------------------------------------------------------------------


# Instantiate the global paths of spli:cs
splics_paths = splicsPathSettings()

# Instantiate the modules of spli:cs
splics_modules = splicsModuleSettings()
