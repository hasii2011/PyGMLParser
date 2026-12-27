
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/hasii2011/PyGMLParser/graphs/commit-activity)
[![CI](https://github.com/hasii2011/PyGMLParser/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/hasii2011/PyGMLParser/actions/workflows/ci.yml)
[![PyPI version](https://badge.fury.io/py/pygmlparser.svg)](https://badge.fury.io/py/pygmlparser)
[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](LICENSE)
[![Made with Python](https://img.shields.io/badge/Made%20with-Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![GitHub Copilot: No](https://img.shields.io/badge/GitHub_Copilot-No-red?logo=github&style=flat-square)](https://github.com/hasii2011/code-ally-basic/wiki/GitHub-Copilot)

`PyGMLParser` is a [Graph Modeling Language (GML)](https://en.wikipedia.org/wiki/Graph_Modelling_Language) standalone parser for Python 3.

It is a fork of: [icasdri/gml.py](https://github.com/icasdri/gml.py)

----------
Get it from PyPi by doing:

`pip install pygmlparser`


The class documentation is [here](https://hasii2011.github.io/PyGMLParser/)

----------

The specific updates are:

* Updated to Python 3
* Use f-strings
* Separate files for each class
* Use packages instead of single file
* Updated GML format from Tulip .gml files to include the following keywords keyword used by the 
[Python Tulip](https://tulip.labri.fr/Documentation/current/tulip-python/html) gml exporter ('GML Export')
    * `graphics`
    * `Line`
    * `point`
* Use dataclasses for graphics and points
* Use type hinting and custom typing for readability and maintainability
* Use Python logging for debugging
* Introduced a set of small unit tests


### The fast and the dirty
```python
from typing import Tuple

from pygmlparser.Parser import Parser
from pygmlparser.Graph import Graph
from pygmlparser.Edge import Edge
from pygmlparser.Node import Node
from pygmlparser.graphics.NodeGraphics import NodeGraphics
from pygmlparser.graphics.EdgeGraphics import EdgeGraphics
from pygmlparser.graphics.Point import Point




# Instantiate a parser, load a file, and parse it!
parser: Parser = Parser()
parser.loadGML('/path/to/aGraph.gml')
parser.parse()

# Retrieve the parsed graph
graph: Graph = parser.graph

# Retrieve the graph nodes 
nodes: Graph.Nodes = graph.graphNodes  # a map of id -> Node objects

# Retrieve the graph edges
edges: Graph.Edges = graph.graphEdges  # list of Edge objects

# Directly access the node or edge attributes
node: Node = graph.graphNodes[0]
edge: Edge = graph.graphEdges[0]

node.id      # the id of this node
edge.source  # the source id of this edge

node.is_anon  # whether or not this node actually appeared as a node block
              # in the input GML (or if it was inferred, via edge source/targets)
              # _True_ if inferred, False if actually appeared

node.forward_edges   # List of Edge instances whose source is this node
node.backward_edges  # List of Edge instances whose target is this node

# Special attributes on Edges
edge.source_node  # Node object corresponding to edge.source (which is an id)
edge.target_node  # Node object corresponding to edge.target (which is an id)

# Get the Tulip extensions
edgeGraphics: EdgeGraphics = edge.graphics
nodeGraphics: NodeGraphics = node.graphics

# Get the edge line drawing description
line: Tuple[Point, ...] = edgeGraphics.line

```

