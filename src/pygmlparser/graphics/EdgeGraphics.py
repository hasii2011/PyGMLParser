
"""
Edge graphics dataclass for optional GML graphics blocks.
"""

from typing import Tuple

from dataclasses import dataclass

from pygmlparser.graphics.Point import Point
from pygmlparser.graphics.BaseGraphics import BaseGraphics


@dataclass
class EdgeGraphics(BaseGraphics):
    """
    Styling and bend-point attributes for a GML :class:`pygmlparser.Edge.Edge`.
    """

    arrow: str = ''
    """
    The type of arrow at the end of the line
    """
    line:  Tuple[Point, ...] = ()
    """
    Variable-length tuple (zero or more) of :class:`pygmlparser.graphics.Point.Point` instances defining bends along the edge.
    """

    def __str__(self) -> str:
        return f'EdgeGraphics[{self.__repr__()}] {super().__str__()}'
