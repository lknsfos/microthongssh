# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 lknsfos

import json
import logging
import sys
from pathlib import Path

# Default config storage location — used unless overridden below.
_DEFAULT_CONFIG_DIR = Path.home() / ".config" / "microthongssh"

# Cache storage — regenerable/lower-stakes data that doesn't belong next to
# hosts.json/settings.json. Not currently used by anything in this stripped-
# down build, but kept as general-purpose infrastructure (deliberately not
# affected by the .config_path pointer, and not platform-specific, same as
# CONFIG_DIR) in case a future feature needs a plain on-disk cache dir.
CACHE_DIR = Path.home() / ".cache" / "microthongssh"


def _app_root_dir():
    """Where the pointer file itself lives. Deliberately NOT inside
    _DEFAULT_CONFIG_DIR: the whole point of the pointer is to let a git
    checkout keep its configs separate from ~/.config/microthongssh (e.g. a
    personal checkout vs. a work one on the same machine) — if the pointer
    lived inside the one shared ~/.config/microthongssh, every checkout would
    read the same override and there'd be nothing to separate them. Instead
    it sits next to the app itself, so each checkout/install carries its
    own independent pointer."""
    if hasattr(sys, '_MEIPASS'):
        # Frozen (PyInstaller) build: next to the actual executable, not the
        # temp extraction dir — that's recreated every run and a user could
        # never find or edit it there.
        return Path(sys.executable).resolve().parent
    # Dev / git checkout: the project root, one level up from this
    # package's own directory (microthongssh_gtk/).
    return Path(__file__).resolve().parent.parent


CONFIG_PATH_FILE = _app_root_dir() / ".config_path"


def _default_pointer_content():
    # Written with a literal "~" (expanded on read) rather than the
    # fully-resolved path to *this* machine's home directory — this file is
    # meant to be committed to the repo as a discoverable, ready-to-edit
    # template, so it has to resolve correctly for whoever else clones it
    # too, not just whoever's machine first generated it.
    default_dir = "~/.config/microthongssh"
    return {
        "config_path": default_dir,
    }


def _read_pointer():
    """Reads .config_path once. Returns the parsed dict, or None if it's
    missing/unreadable (a packaged install's app dir is normally read-only,
    so failing to even create it there is expected and silent, not an
    error)."""
    if not CONFIG_PATH_FILE.exists():
        try:
            content = _default_pointer_content()
            with open(CONFIG_PATH_FILE, 'w', encoding='utf-8') as f:
                json.dump(content, f, indent=4)
            return content
        except OSError as e:
            logging.debug(f"Not creating {CONFIG_PATH_FILE} (likely a read-only/packaged install): {e}")
            return None

    try:
        with open(CONFIG_PATH_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        logging.error(f"Failed to read {CONFIG_PATH_FILE}: {e}. Using defaults.")
        return None


_POINTER = _read_pointer()


def _resolve_config_dir():
    """Where hosts.json/settings.json/etc. actually live. Normally that's
    _DEFAULT_CONFIG_DIR, unless .config_path exists (next to the app, see
    _app_root_dir) and points elsewhere. The pointer file is never
    overwritten once it exists, so an existing customization is always
    respected."""
    if _POINTER is None:
        return _DEFAULT_CONFIG_DIR

    configured = (_POINTER.get("config_path") or "").strip()
    if not configured:
        return _DEFAULT_CONFIG_DIR

    resolved = Path(configured).expanduser()
    try:
        resolved.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        logging.error(f"Configured config_path '{resolved}' isn't usable ({e}); falling back to default.")
        return _DEFAULT_CONFIG_DIR

    if resolved != _DEFAULT_CONFIG_DIR:
        logging.info(f"Using redirected config directory: {resolved}")
    return resolved


CONFIG_DIR = _resolve_config_dir()
