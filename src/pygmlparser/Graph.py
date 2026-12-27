
"""
Graph container holding parsed GML nodes and edges.
"""

from typing import cast
from typing import Dict
from typing import List
from typing import NewType

from pygmlparser.Edge import Edge
from pygmlparser.Node import Node

from pygmlparser.exceptions.GMLParseException import GMLParseException


class Graph:
    """
    Container for the nodes and edges parsed from a GML file.
    """

    Edges = NewType('Edges', List[Edge])
    Nodes = NewType('Nodes', Dict[int, Node])

    def __init__(self):
        self.graphNodes: Graph.Nodes = cast(Graph.Nodes, {})
        """
        Map of node IDs to Nodes
        """
        self.graphEdges: Graph.Edges = cast(Graph.Edges, [])
        """
        List of Edges
        """
    def validate(self, rawIdx: int, nodeId: int):
        """
        Ensure nodeId is not already defined in ``self.graphNodes``.

        Args:
            rawIdx: Token index into the parser input (used for error reporting).
            nodeId: Candidate node identifier to check.

        Raises:
            GMLParseException: If a node with nodeId already exists.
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
