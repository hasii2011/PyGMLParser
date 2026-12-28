
"""
Node representation for parsed GML graphs.
"""

from typing import List
from typing import TYPE_CHECKING

from dataclasses import field
from dataclasses import dataclass

from pygmlparser.BaseElement import BaseElement
from pygmlparser.exceptions.GMLParseException import GMLParseException
from pygmlparser.graphics.NodeGraphics import NodeGraphics

if TYPE_CHECKING:
    from pygmlparser.Edge import Edge


@dataclass
class Node(BaseElement):
    """
    Represents a node in a GML graph.

    Nodes referenced by an edge without an explicit ``node`` block in the input
    are created automatically with ``isAnonymous`` set to ``True``.
    """

    isAnonymous: bool = False
    """
    If `True` the node is anonymous
    """
    forwardEdges: List['Edge'] = field(default_factory=list, repr=False, compare=False)
    """
    edges where this node is the source
    """
    backwardEdges: List['Edge'] = field(default_factory=list, repr=False, compare=False)
    """
    edges where this node is the target
    """
    graphics: NodeGraphics = field(default_factory=NodeGraphics)
    """
    Graphics extension attributes for storing graphical layout information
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
