API Reference
=============

PyGMLParser is a `Graph Modeling Language (GML) <https://en.wikipedia.org/wiki/Graph_Modelling_Language>`_ parser for Python with no external dependencies. It is type annotated for the developer's convenience.

.. toctree::
   :titlesonly:

   {% for page in pages|selectattr("is_top_level_object") %}
   {{ page.include_path }}
   {% endfor %}
