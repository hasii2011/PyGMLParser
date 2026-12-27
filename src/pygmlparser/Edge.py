
"""
Directed edge representation for parsed GML graphs.
"""

from typing import cast
from typing import Optional

from pygmlparser.exceptions.GMLParseException import GMLParseException
from pygmlparser.graphics.EdgeGraphics import EdgeGraphics


class Edge:
    """
    Represents a directed edge connecting two nodes in a GML graph.

    After parsing, ``source_node`` and ``target_node`` reference the
    corresponding :class:`pygmlparser.Node.Node` objects.
    """
    def __init__(self):

        self.id:     int = cast(int, None)
        """
        The unique edge id
        """
        self.source: Optional[int] = None
        """
        The source node id for this edge
        """
        self.target: Optional[int] = None
        """
        The target node id for this edge
        """

        self.label: int = cast(int, None)
        """
        Optional label for this edge
        """
        self.source_node = None
        """
        The actual source node
        """
        self.target_node = None
        """
        The actual target node
        """
        self.graphics: EdgeGraphics = cast(EdgeGraphics, None)
        """
        The Tulip graphics extension attributes
        """

    def validate(self, rawIdx: int):
        """
        Tests for the mandatory attributes id, source, and target from GML

        Args:
            rawIdx: Index into the source input
        Raises:
            GMLParseException: If mandatory properties are not valid.
        """

        if self.source is None:
            raise GMLParseException(f'[pos {rawIdx}] edge has no source')
        if self.target is None:
            raise GMLParseException(f'[pos {rawIdx}] edge has no target')

        if not isinstance(self.source, int):
            raise GMLParseException(f'[pos {rawIdx}] edge has non-int source: {self.source}')
        if not isinstance(self.target, int):
            raise GMLParseException(f'[pos {rawIdx}] edge has non-int target: {self.target}')

    def __str__(self):
        meStr: str = f'Edge[id: {self.id} label: {self.label} source: {self.source} target: {self.target}] {self.graphics.__str__()}'

        return meStr

    def __repr__(self):
        return self.__str__()
