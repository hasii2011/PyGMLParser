
"""
Standalone Graph Modeling Language (GML) parser for Python 3.

Provides a lightweight parser and data model for GML graph files, including
optional graphics extensions (``graphics``, ``Line``, and ``point``) for storing graphical layout information.

Primary classes:
    - :class:`pygmlparser.Parser.Parser`: Loads and parses ``.gml`` files.
    - :class:`pygmlparser.Graph.Graph`: Container for parsed nodes and edges.
    - :class:`pygmlparser.Node.Node`: Represents a graph node.
    - :class:`pygmlparser.Edge.Edge`: Represents a directed edge between nodes.
"""
from pygmlparser._version import __version__
