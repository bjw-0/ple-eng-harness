"""Public entry points for tools that import the harness as a Python module.

The competition process still starts serve.py. There is one implementation.
"""
from serve import Agent, solve

__all__ = ["Agent", "solve"]
