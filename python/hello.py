# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Smoke test: confirms `uv run https://tools.mannino.dev/python/...` works.

Usage: uv run https://tools.mannino.dev/python/hello.py [name]
"""
import sys
print(f"hello, {sys.argv[1] if len(sys.argv) > 1 else 'world'}, from tools.mannino.dev")
