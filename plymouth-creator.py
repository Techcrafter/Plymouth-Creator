#!/usr/bin/env python3
"""Launcher for the Plymouth Creator PySide6 application.

Run with: uv run plymouth-creator
(or: uv run python plymouth-creator.py)
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))

from plymouth_creator import main

if __name__ == "__main__":
    main()
