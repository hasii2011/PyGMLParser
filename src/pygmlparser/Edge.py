
"""
Directed edge representation for parsed GML graphs.
"""

from typing import Optional

from dataclasses import field
from dataclasses import dataclass

from pygmlparser.Node import Node
from pygmlparser.exceptions.GMLParseException import GMLParseException
from pygmlparser.graphics.EdgeGraphics import EdgeGraphics


@dataclass
class Edge:
    """
    Represents a directed edge connecting two nodes in a GML graph.

    After parsing, ``sourceNode`` and ``targetNode`` reference the
    corresponding :class:`pygmlparser.Node.Node` objects.
    """

    id: str
    """
    The unique edge id
    """
    source: Optional[str] = None
    """
    The source node id for this edge
    """
    target: Optional[str] = None
    """
    The target node id for this edge
    """
    label: Optional[str] = None
    """
    Optional label for this edge
    """
    sourceNode: Optional[Node] = field(default=None, repr=False, compare=False)
    """
    The actual source node
    """
    targetNode: Optional[Node] = field(default=None, repr=False, compare=False)
    """
    The actual target node
    """
    graphics: Optional[EdgeGraphics] = None
    """
    The Tulip ``graphics`` extension attributes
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

        if not isinstance(self.source, str) or len(self.source) == 0:
            raise GMLParseException(f'[pos {rawIdx}] edge has invalid source: {self.source}')
        if not isinstance(self.target, str) or len(self.target) == 0:
            raise GMLParseException(f'[pos {rawIdx}] edge has invalid target: {self.target}')

    def __str__(self):
        meStr: str = f'Edge[id: {self.id} label: {self.label} source: {self.source} target: {self.target}] {self.graphics.__str__()}'

        return meStr

    def __repr__(self):
        return self.__str__()
