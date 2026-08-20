# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 lknsfos

import sys
import os

__version__ = "0.1.0"

APP_ID = "terminal.microthongssh"

def resource_path(relative_path):
    """
    Get absolute path to resource, works for dev and for PyInstaller.
    """
    # PyInstaller creates a temp folder and stores path in _MEIPASS
    if hasattr(sys, '_MEIPASS'):
        # When bundled, the 'thongssh_gtk' folder is at the root.
        return os.path.join(sys._MEIPASS, 'thongssh_gtk', relative_path)

    # In development, the path is relative to the thongssh_gtk directory
    return os.path.join(os.path.dirname(__file__), relative_path)

# TreeStore columns: name, type, icon, data object (config/node)
(
    COL_NAME,
    COL_TYPE,
    COL_ICON,
    COL_DATA
) = range(4)

# The terminal watermark's 9 anchor points (id, display label) — id is what's
# stored in interface.watermark_position; window.py maps id -> a
# (Gtk.Align, Gtk.Align) pair for actually positioning the overlay label.
WATERMARK_POSITIONS = [
    ("top-left", "Top Left"), ("top-center", "Top Center"), ("top-right", "Top Right"),
    ("center-left", "Center Left"), ("center", "Center"), ("center-right", "Center Right"),
    ("bottom-left", "Bottom Left"), ("bottom-center", "Bottom Center"), ("bottom-right", "Bottom Right"),
]