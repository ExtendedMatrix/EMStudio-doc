:orphan:

.. _reference:

Reference
=========

The parts of EMStudio described one by one: the workspaces and the windows, the
menus and the keys, the settings and the Inspector, what differs between desktop
and web, and the files EMStudio reads and writes.

What a script, a plugin or another program can ask of EMStudio (EM Python,
``em.app``, ``em.ai``, the REST routes of the bridge and the routes of a node
that EMStudio calls) is in :doc:`api/index`. The complete reference of every
module of ``em`` is on its own site: the `EMStudio Python API
<https://docs.extendedmatrix.org/projects/emstudio-python-api/en/latest/>`__.
:doc:`/extending/index` tells how a package or a plugin uses it.

.. toctree::
   :maxdepth: 1
   :caption: Interface

   workspaces
   windows
   study-window
   inspect
   doors
   menus
   settings
   inspector
   shortcuts
   desktop-and-web
   em-legend

.. toctree::
   :maxdepth: 1
   :caption: Data and files

   emjson
   export-formats
   file-locations
   geofisica

.. toctree::
   :maxdepth: 2
   :caption: Python and the APIs

   api/index

.. toctree::
   :maxdepth: 1
   :caption: Appendix

   changelog
