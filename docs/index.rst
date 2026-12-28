Welcome to PyGMLParser Documentation
======================================

``pygmlparser`` is a standalone Graph Modeling Language (GML) parser for Python,
including optional graphics extensions (``graphics``, ``Line``, and ``point``) for storing graphical layout information.

Installation
------------

.. code-block:: bash

   pip install pygmlparser

Quick Example
-------------

.. code-block:: python

   from pygmlparser.Parser import Parser
   from pygmlparser.Graph import Graph

   parser: Parser = Parser()
   parser.loadGML('/path/to/aGraph.gml')
   parser.parse()

   graph: Graph = parser.graph
   nodes = graph.graphNodes
   edges = graph.graphEdges

.. toctree::
   :maxdepth: 2
   :caption: API Reference

   autoapi/index

Indices and tables
==================

* :ref:`search`
