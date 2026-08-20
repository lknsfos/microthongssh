# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 lknsfos

"""MicroThongSSH ships English-only — no gettext catalogs, no forced-
language setting, no RTL handling. This stub exists purely so every module
can still do `from .i18n import _` unmodified; `_` is just the identity
function, exactly like the original per-file placeholders this whole
module used to replace."""


def _(s):
    return s


def ngettext(singular, plural, n):
    return singular if n == 1 else plural
