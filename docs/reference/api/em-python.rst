.. _reference-api-em-python:

EM Python
=========

*The em module in EMStudio: where it runs, how a script reads the study and
writes it, and the reference of its public names.*

**EM Python** is Python with the ``em`` module of s3Dgraphy imported, working
on the study open in EMStudio. The same module runs in EM Tools for Blender
and in a script on the command line: the half that reads and writes the graph
is the same everywhere, and only the half that reaches the application
(``em.app``) changes with the program that hosts the code. The version of the
module is ``em.API_VERSION``; an extension declares the lowest version it needs
with ``em_api_min`` (see :doc:`/extending/envelope`).

Where it runs
-------------

**The Python console** and **the Script Editor**
   Two windows of EMStudio desktop, both marked *beta*. They share one session:
   a name defined in the console is there for the next script, and the other
   way round. The **Scripting** workspace has both ready. The console starts
   with ``em`` imported, ``g`` set to ``em.graph`` and ``sel`` to the
   selection.

**A plugin**
   A command of an extension, called from a menu, the command search, the
   Inspector or a tool of the Space. Its code receives the context of the
   plugin and writes as the plugin, with the capabilities and the permissions
   its envelope declares (see :doc:`/extending/em-api`).

**A script on the command line**
   ``python -m s3dgraphy.em run script.py --file study.em.json`` runs a script
   with no application: ``em.graph`` is the file's active graph, ``em.app``
   answers *no application*, and ``--save`` writes the file back. It needs
   s3Dgraphy, and not EMStudio.

EM Python runs in the bridge of EMStudio desktop. The web version has no
Python: the bridge opens its Python routes only with a secret that the desktop
application gives it when it starts.

Read, write, undo
-----------------

A script reads freely and writes only through an act.

.. code-block:: python

   units = em.graph.nodes(type="US")
   empty = [u for u in units if not u.description]
   with em.write("Description of the units without one") as tx:
       for u in empty:
           tx.update(u, "description", "to be described")

- **Reading** goes through views: ``em.graph``, its nodes, edges and
  properties are read only, and read again at every use, so they always show
  the study as it is now.
- **Writing** is a block ``with em.write(label) as tx:``. Everything the block
  does on ``tx`` is applied together when the block ends; an error inside the
  block applies nothing.
- **One act is one step**: one line in the Log with its label, one step of
  ``Edit ▸ Undo``, and a node of provenance (DTC) in the graph that records the
  act. The code that ran is kept in that node up to 4 kB; a longer script is
  recorded by its fingerprint and a copy on this computer. A plugin's act
  names the plugin, its version and the command.
- **Try** (in the console and in the Script Editor) runs the same code with
  every ``em.write`` turned into a proof: the console says what the act would
  write, and nothing is applied. ``em.write(label, dry_run=True)`` does the
  same from code.
- **In a room**, ``em.write(label, volatile=True)`` writes a proposal: it is
  drawn, kept out of the saved file, and waits for a person to accept it.

Who writes is never an argument: the act is attributed to the person who is
working in EMStudio, and to the plugin when a plugin wrote it.

How a run talks to the page
---------------------------

A script runs in the bridge, in a thread of its own, while the page keeps the
study. Each ``em.write`` comes back to the page as a change that the page
applies as one undo step; each call of ``em.app`` is a request that the page
executes in order. A call that needs an answer from the person, such as a
point picked in the Space, makes the script wait until the answer comes (up to
ten minutes). One script runs at a time; a second one is refused while the
first is running. If the study changed in the meantime (an edit, an undo, the
operation of a room), the page sends the study again before the script goes
on, so the script never works on an old copy.

What the run prints is kept up to 256 kB. The console's history is kept on
this computer, in ``~/.s3dgraphy/console_history``.

Errors
------

A refusal is an ``em.EmError`` with its sentence in English and in Italian: the
console shows the one of the interface's language. A write that the rules of
the Extended Matrix refuse raises ``em.Refused`` and applies nothing; a
function the application lacks raises ``em.NotAvailable``; a node not found
raises ``em.NodeNotFound``.

The page also guards time. When the change of an ``em.write``, or an act of a
plugin or of the s3Dgraphy library, would close a cycle in time, for example a
unit made to come after a unit that already comes after it, the page takes the
whole step back and applies nothing of it. The message names the units and the
reason, as for a gesture (see
:doc:`/how-to/stratigraphy/add-and-connect-units`), and stays in the **Log**,
where the step reads **refused, nothing written**. A step of which only a part
could be written reads **applied in part**.
The page then sends the study again to the session, so the script goes on
reading the study as it is, without the refused change.

Reference
---------

The names below, their calls and their documentation are taken from the
s3Dgraphy release that this version of EMStudio installs. ``em.app`` and
``em.ai`` have pages of their own: :doc:`em-app` and :doc:`em-ai`.

.. include:: /reference/_generated/api/em.rst

See also
--------

- :doc:`/how-to/extensions/python-console`, the console step by step.
- :doc:`/extending/em-api`, the essentials of ``em`` for a plugin.
- `EMStudio Python API
  <https://docs.extendedmatrix.org/projects/emstudio-python-api/en/latest/>`__,
  the complete reference of every module of ``em``, on its own site.
