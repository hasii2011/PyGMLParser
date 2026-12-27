
"""
Coordinate point dataclass for GML edge line bend points.
"""

from dataclasses import dataclass


@dataclass
class Point:
    """
    Represents a 2-D or 3-D coordinate point in a Tulip GML Line definition.
    """
    x: int = 0
    """
    The x-coordinate
    """
    y: int = 0
    """
    The y-coordinate
    """
    z: int = 0
    """
    Valid for 3D graphics
    """
