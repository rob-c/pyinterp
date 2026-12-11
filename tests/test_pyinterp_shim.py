"""Verify pyinterp forwards cleanly to pymaths.interp."""

import importlib

def test_shim_forwards() -> None:
    assert importlib.import_module("pyinterp") is importlib.import_module("pymaths.interp")
