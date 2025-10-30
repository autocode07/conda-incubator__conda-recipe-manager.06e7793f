"""
File:           enums.py
Description:    Provides enumerated types used by the parser.
"""

from __future__ import annotations

from enum import Enum


class SelectorConflictMode(Enum):
    """
    Defines how to handle the addition of a selector if one already exists.
    """
    AND = 1
    OR = 2
    REPLACE = 3
