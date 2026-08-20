# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 lknsfos

import sys
import os

__version__ = "0.1.0"

APP_ID = "terminal.microthongssh"

# Single bundled app icon (microthongssh_gtk/icons/microthongssh.png). There used
# to be a user-facing choice between two icon variants ("Safe"/"Original");
# now that only one icon ships, this is the one name every icon-name lookup
# (window icon, About dialog, macOS Dock icon) uses.
APP_ICON_NAME = "microthongssh"

def resource_path(relative_path):
    """
    Get absolute path to resource, works for dev and for PyInstaller.
    """
    # PyInstaller creates a temp folder and stores path in _MEIPASS
    if hasattr(sys, '_MEIPASS'):
        # When bundled, the 'microthongssh_gtk' folder is at the root.
        return os.path.join(sys._MEIPASS, 'microthongssh_gtk', relative_path)

    # In development, the path is relative to the microthongssh_gtk directory
    return os.path.join(os.path.dirname(__file__), relative_path)

# TreeStore columns: name, type, icon, data object (config/node)
(
    COL_NAME,
    COL_TYPE,
    COL_ICON,
    COL_DATA
) = range(4)