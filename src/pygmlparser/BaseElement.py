
"""
Shared base dataclass for GML graph elements.
"""

from dataclasses import dataclass


@dataclass
class BaseElement:
    """
    Base dataclass providing the required ``id`` attribute shared by
    :class:`pygmlparser.Node.Node` and :class:`pygmlparser.Edge.Edge`.
    """

    id: str
    """
    The unique element ID
    """
