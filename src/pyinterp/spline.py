"""Compatibility shim forwarding to ``pymaths.interp.spline``."""

import importlib as _importlib
import sys as _sys

_sys.modules[__name__] = _importlib.import_module("pymaths.interp.spline")
