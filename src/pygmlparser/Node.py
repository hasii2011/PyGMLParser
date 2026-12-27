
"""
Node representation for parsed GML graphs.
"""

from typing import cast

from pygmlparser.exceptions.GMLParseException import GMLParseException
from pygmlparser.graphics.NodeGraphics import NodeGraphics


class Node:
    """
    Represents a node in a GML graph.

    Nodes referenced by an edge without an explicit node block in the input
    are created automatically with ``isAnonymous`` set to True.
    """
    def __init__(self):

        self.id: int = cast(int, None)
        """
        The unique Node ID
        """
        self.isAnonymous = False
        """
        If `True` the node is anonymous
        """
        self.forwardEdges  = []
        """
        edges where this node is the source
        """
        self.backwardEdges = []
        """
        edges where this node is the target
        """
        self.graphics: NodeGraphics = NodeGraphics()
        """
        The Tulip graphics extension attributes
        """

    def validate(self, rawIdx: int):
        """
        Tests for the mandatory attribute id from GML

        Args:
            rawIdx: Index into the source input

        Raises:
            GMLParseException: If mandatory properties are not valid.
        """

        if not isinstance(self.id, int):
            raise GMLParseException(f'[pos {rawIdx}] node has non-int id: {self.id}')

    def __str__(self):
        meStr: str = f'Node[id: {self.id} anonymous: {self.isAnonymous}] {self.graphics.__str__()}'
        return meStr

    def __repr__(self):
        return self.__str__()
