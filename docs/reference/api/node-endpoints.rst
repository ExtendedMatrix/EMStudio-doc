.. _reference-api-node:

Node endpoints used by EMStudio
===============================

*The routes of a StratiGraph node that EMStudio calls, from the page or from
its bridge, grouped by what they serve.*

A StratiGraph node is the server of the rooms: it knows who the person is,
keeps the rooms and their documents, stores the files of a room, and offers
the language models of its project. EMStudio reaches it in two ways.

- **The page** calls the node directly, with the person's token, for the
  identity, the rooms, the live editing and the files of a room. This is the
  same on the desktop and on the web.
- **The bridge** calls the node for the language models, so that the token and
  the keys never pass through a script or a plugin: ``em.ai``, the drafts of
  the Narrative, StratiMiner and the translations all go this way when
  EMStudio is connected to a node. The bridge also fetches a file of a room
  by its fingerprint when the work needs it on this computer, checking that
  the bytes are the ones the graph names.

Every call carries ``Authorization: Bearer`` with the person's token, given by
the node at sign-in. The routes below start from the node's address (for
example ``https://node.example.org/em``).

What the calls serve
--------------------

**The node and the person**
   ``/v1/health`` answers whether a node is there; ``/v1/node`` describes it;
   ``/v1/auth-config`` says how to sign in; ``/v1/whoami`` says who the token
   is; ``/v1/handoff/redeem`` turns the link from another editor into a session
   (see :doc:`/how-to/rooms/open-in-the-other-editor`).

**The rooms**
   ``/v1/rooms`` lists the rooms of the person and creates one;
   ``/v1/rooms/{room}/open`` and ``/v1/rooms/{room}/document`` give a room's
   study; ``/v1/rooms/{room}/ws`` is the live connection of the people editing
   together; ``/v1/join``, ``/v1/rooms/{room}/groups/{gid}`` and the deletion of
   a room serve the members and the room itself.

**The files of a room**
   ``/v1/rooms/{room}/objects`` is the door of the deposits: the provenance
   record first, then the file. ``/v1/rooms/{room}/asset``,
   ``/v1/rooms/{room}/asset/{digest}`` and ``/v1/rooms/{room}/uploads`` store
   and read the files by their fingerprint, a large file in pieces;
   ``/v1/corpus`` and ``/v1/dtc/profile/…`` serve the provenance of what is
   deposited.

**The language models** (through the bridge)
   ``/v1/models`` lists the models of the node with their roles and their
   standing; ``/v1/ask`` asks by role, in the name of a room when the session
   belongs to one; ``/v1/ask/jobs`` opens a round with a ceiling and
   ``/v1/ask/jobs/{id}`` reads what it has spent; ``/v1/ask/usage`` counts what
   the person asked. Before a call that would leave the ecosystem, ``/v1/ask``
   answers 409 with a question for the person; the bridge sends the call again
   only with the person's yes (see :doc:`/explanation/models-in-emstudio`).

**The extensions of a room**
   ``/v1/rooms/{room}/plugins`` lists the plugins that the node's administrator
   installed and that the node runs for a room, on the web, where the person
   has no Python of their own; ``/v1/vocabularies/catalog.json`` lists the
   vocabularies the node offers.

The routes
----------

The table is generated from the code of this version: every route of a node
that the page or the bridge builds, with the method where the code names it.
The routes themselves, their bodies and their answers are described by the
node's own documentation.

.. include:: /reference/_generated/api/node-calls.rst

See also
--------

- :doc:`bridge-rest`, the routes of the bridge.
- :doc:`em-ai`, the models from a script.
- :doc:`/how-to/rooms/index`, the rooms step by step.
