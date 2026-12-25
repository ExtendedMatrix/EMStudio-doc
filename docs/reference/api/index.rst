.. _reference-api:

Python and the APIs
===================

*What a script, a plugin or another program can ask of EMStudio: EM Python and
its em module, language models through em.ai, the REST routes of the
bridge, and the routes of a StratiGraph node that EMStudio calls.*

This part of the reference is written for whoever writes scripts and
extensions. It describes version |version| of EMStudio and the s3Dgraphy
release that version installs. Each page has two halves: a few paragraphs that
say what the piece is and how it behaves, then the reference itself, generated
from the code of that version (signatures, docstrings, routes) and never typed
by hand. When EMStudio moves to a new version, the generated half is written
again by ``docs/_tools/api_reference.py``.

EMStudio has three layers that a program can reach:

- **EM Python**: the ``em`` module of s3Dgraphy, run inside EMStudio desktop in
  the **Python console**, the **Script Editor** and the plugins. It reads the
  open study and writes it through ``em.write``, one undo step at a time.
  ``em.app`` reaches the application (selection, views, the Space, the
  workspaces), ``em.ai`` the language models.
- **The bridge**: the local helper of EMStudio desktop. The page talks to it
  through REST routes on ``http://localhost``; EM Python itself runs inside it.
- **A StratiGraph node**: the server of the rooms. EMStudio calls its routes for
  the identity, the rooms, the files of a room and the language models.

.. toctree::
   :maxdepth: 1

   em-python
   em-app
   em-ai
   bridge-rest
   node-endpoints

The concepts behind the language models, and who may write what they produce,
are explained in :doc:`/explanation/models-in-emstudio`. The step-by-step use of
the console is in :doc:`/how-to/extensions/python-console`, and how a package
or a plugin is built is in :doc:`/extending/index`.

What the community build has
----------------------------

This reference describes the public build of EMStudio. Some functions of the
code are kept in the laboratory build until they are published; their Python
interfaces and their routes are not listed here. A function that the public
build offers as *experimental* is listed, and marked as such.
