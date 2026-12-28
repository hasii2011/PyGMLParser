
"""
Node representation for parsed GML graphs.
"""

from typing import Any
from typing import List

from dataclasses import field
from dataclasses import dataclass

from pygmlparser.exceptions.GMLParseException import GMLParseException
from pygmlparser.graphics.NodeGraphics import NodeGraphics


@dataclass
class Node:
    """
    Represents a node in a GML graph.

    Nodes referenced by an edge without an explicit ``node`` block in the input
    are created automatically with ``isAnonymous`` set to ``True``.
    """

    id: str
    """
    The unique Node ID
    """
    isAnonymous: bool = False
    """
    If `True` the node is anonymous
    """
    forwardEdges: List[Any] = field(default_factory=list, repr=False, compare=False)
    """
    edges where this node is the source
    """
    backwardEdges: List[Any] = field(default_factory=list, repr=False, compare=False)
    """
    edges where this node is the target
    """
    graphics: NodeGraphics = field(default_factory=NodeGraphics)
    """
    The Tulip ``graphics`` extension attributes
    """

    def validate(self, rawIdx: int):
        """
        Tests for the mandatory attribute id from GML

        Args:
            rawIdx: Index into the source input

        Raises:
            GMLParseException: If mandatory properties are not valid.
        """

        if not isinstance(self.id, str) or len(self.id) == 0:
            raise GMLParseException(f'[pos {rawIdx}] node has invalid id: {self.id}')

    def __str__(self):
        meStr: str = f'Node[id: {self.id} anonymous: {self.isAnonymous}] {self.graphics.__str__()}'
        return meStr

    def __repr__(self):
        return self.__str__()
