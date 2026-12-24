.. _reference-api-bridge:

The REST API of the bridge
==========================

*The local helper of EMStudio desktop: what it is, who may call it, how it says
its version, and every route it answers, grouped by what it serves.*

The **bridge** is the program that EMStudio desktop starts beside its window
and stops with it. It does what a page in a browser cannot do by itself: it
reads and writes the files of this computer, runs s3Dgraphy on the study the
page holds (checks, imports, exports, the changes computed by the library),
prepares models and tilesets, talks to Blender, keeps the keys of the language
models, and hosts EM Python. The page talks to it over HTTP on
``http://localhost``; on the desktop the port is the application's own
(``8765``, or the next free one).

The bridge holds no study of its own. The page sends the study (its em.json)
with each request that needs it, and a route that changes the graph answers
with the change, which the page applies as one undo step. The Python session is
the only exception: it keeps a copy of the study tied to the page's revision
(see :doc:`em-python`).

Desktop and web
---------------

.. tab-set::
   :sync-group: platform

   .. tab-item:: Desktop
      :sync: desktop

      The application starts its own bridge, gives it the secret of the Python
      routes, and finds it on its port. When the bridge is not there yet, the
      functions that need it wait for it while it starts.

   .. tab-item:: Web
      :sync: web

      The page looks for a bridge at the address given to it by whoever serves
      it, or by the ``bridge`` parameter of its address, and otherwise at
      ``http://localhost:8765``. The functions that need the files of the
      computer, or Python, work only when a bridge answers; the Python routes
      stay closed without the secret that only the desktop application gives.

The gates
---------

Three gates stand in front of the routes. The column *Gate* of the tables says
which one applies.

``origin``
   The bridge answers only EMStudio: a page served from ``http://localhost`` or
   the desktop application. A request from another site is refused with 403.
   A local program that sends no ``Origin`` (``curl``, a script) is let through.
``files``
   The routes that read or write the disk ask more: the origin of EMStudio, or
   a browser's own statement that the request comes from the same site. A
   request without either, ``curl`` included, is refused. They reach only the
   folders the bridge serves (those granted on this computer, and the folders
   of the studies opened in this session), unless the bridge was started on the
   whole disk; ``/health`` says which.
``secret``
   The Python routes (``/py/…``) execute code: every request carries
   ``Authorization: Bearer`` with the secret the desktop application gave the
   bridge when it started. A bridge started without a secret keeps them
   closed (503). The person's yes to a third party's service reaches the bridge
   only with the same secret.

The version of the bridge
-------------------------

``GET /health`` says who answers: ``service`` (``em_bridge``), its level
``bridge_level``, the s3Dgraphy it imported (``s3dgraphy``: version and folder),
since when it runs (``started_at``) and its process (``pid``), whether it is
the desktop's own (``sidecar``), the scope of the files it serves
(``fs_scope``: ``roots`` or ``whole-disk``), and whether its Python routes are
open (``py.secret``).

The **level** is a whole number that grows each time the routes change.
The page knows the level it expects; when the bridge that answers has another,
it writes it in the Log with the bridge's address, process and start, and shows
a notice: **The bridge that answers is of a different version ({have} instead
of {wanted}): close the em-bridge processes and reopen EMStudio**. A script
that calls the bridge can read the same field and refuse to go on. The column
*Since level* of the tables gives the level each route came with, where the
code records it.

Requests and answers
--------------------

- ``GET`` routes take their values in the query string; ``POST`` routes take a
  JSON body, and the study, when they need it, as ``doc``.
- Every answer is JSON (pictures, thumbnails and files excepted). A success
  says ``"ok": true`` with the fields of the route; a refusal says
  ``"ok": false`` and ``error``, the sentence to show, with an HTTP status:
  400 for a request that lacks something, 403 for a gate, 404 for what is not
  there, 409 for a conflict, 501 when the s3Dgraphy in use lacks the function.
- A 409 from a route of the language models carries, as ``consent``, the
  question to put to the person before a service of a third party is asked.
- A route that changes the graph answers with ``delta``: the nodes and edges
  to add, change and remove, which the page applies as one step, with the
  provenance node the library wrote for the act.

.. code-block:: sh

   curl -s http://localhost:8765/health
   curl -s -X POST -H "Content-Type: application/json" \
        -d '{"doc": '"$(cat study.em.json)"'}' http://localhost:8765/validate

The routes
----------

The tables list the routes of this version, grouped by what they serve. *What
the code says* is the first sentence of the note the code keeps beside each
route.

.. include:: /reference/_generated/api/bridge-routes.rst

See also
--------

- :doc:`em-python`, for the Python session behind ``/py/…``.
- :doc:`node-endpoints`, for the calls the bridge makes to a node.
- :doc:`/reference/desktop-and-web`, for what changes between the desktop and
  the web.
- :doc:`/reference/file-locations`, for what the bridge keeps on this computer.
