"""Angle measurement mode for trigonometric operations."""
from enum import Enum


class AngleMode(Enum):
    """Represents the angle measurement mode for trigonometric operations.
    
    Degrees: Common unit (360° in a circle)
    Radians: Mathematical unit (2π radians in a circle)
    """
    DEGREES = "degrees"
    RADIANS = "radians"

