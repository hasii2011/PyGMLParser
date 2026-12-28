
"""
Graph container holding parsed GML nodes and edges.
"""

from typing import Dict
from typing import List
from typing import NewType

from dataclasses import field
from dataclasses import dataclass

from pygmlparser.Edge import Edge
from pygmlparser.Node import Node

from pygmlparser.exceptions.GMLParseException import GMLParseException


@dataclass
class Graph:
    """
    Container for the nodes and edges parsed from a GML file.
    """

    Edges = NewType('Edges', List[Edge])
    Nodes = NewType('Nodes', Dict[str, Node])

    graphNodes: Dict[str, Node] = field(default_factory=dict)
    """
    Map of node IDs to Nodes
    """
    graphEdges: List[Edge] = field(default_factory=list)
    """
    List of Edges
    """

    def validate(self, rawIdx: int, nodeId: str):
        """
        Ensure ``nodeId`` is not already defined in ``self.graphNodes``.

        Args:
            rawIdx: Token index into the parser input (used for error reporting).
            nodeId: Candidate node identifier to check.

        Raises:
            GMLParseException: If a node with ``nodeId`` already exists.
        """
        if nodeId in self.graphNodes:
            raise GMLParseException(f'[pos {rawIdx}] redefinition of node id: {nodeId}')

    def __repr__(self):
        retStr: str = ''
        for nodeKey in self.graphNodes.keys():
            retStr = f'{retStr} node: {nodeKey} - {self.graphNodes[nodeKey]}'

        for edge in self.graphEdges:
            retStr = f'{retStr} --- {edge}'
        return retStr
