.. _how-to-rooms-publish-to-the-node:

Publish a study to the node
===========================

*Prepare the publication of the open study: what goes, who signs it, in which room, under which licence and embargo.*

Publishing is an act of its own, and it has its own flow. It is not a step of
the chip's panel and it is not the save of a file: ``File ▸ Save`` and
``File ▸ Save As…`` put a copy on your disk, and need nothing of what follows.
The flow gathers in one place the three things a publication needs, says what
is still missing where it belongs, and offers the button that does it.

In this version of EMStudio the flow checks everything up to the last step,
and the delivery itself comes with the second phase of StratiGraph. The button
**Publish…** says so in its tooltip: «Publishing to a StratiGraph node arrives
with phase 2: there is nowhere to publish to yet.»

Before you start
----------------

- Open the study you want to publish (see :doc:`/how-to/files/open-save-recent`),
  or enter the room that holds it (see :doc:`enter-and-share-a-room`).
- Nothing else is required to open the flow: what is missing (an author, the
  verification of the ORCID iD, a node, the sign-in, a room) is asked inside it.
  The tooltip of **Publish…** names in advance what is still missing.

Open the flow
-------------

Press **Publish…**, at the top right of the window, beside the chip. The same
button is in the tab **My space** of the chip's panel. The panel **Publish to
the node** opens under the button, in three parts. **✕** or **Cancel** closes
it.

.. image:: /_static/screens/menus/publish-flow.png
   :alt: The panel Publish to the node with its three parts: What, Who signs and where, with the request to sign in on the node, and Licence and embargo; the buttons Publish and Cancel.

What
^^^^

The first part names the study and the number of its units, for example
«Templu Mare 2026 · 412 units». What goes is always the whole study. If a node
is selected when you open the flow, a line says that the whole study goes to
the room, not only that node; when the node has a **Publishable** box of its own,
the line points to it, in its Inspector.

Nodes whose licence is **study use, not publishable** never leave: the line
that begins with the number of nodes **left out** names them. They stay in the
study and in the room, and only the publication leaves them behind.

If no study is open, the part says «No document open: open the study to
publish.»

Who signs, and where
^^^^^^^^^^^^^^^^^^^^

The second part shows the steps in order, each with its button when it is
missing:

#. **The author.** With nobody declared, the part says «Nobody signs yet» and
   offers **Say who signs…**. A declared iD that is not verified offers
   **Verify with ORCID…**: publishing needs the iD verified. Once both are done,
   the line reads **Signed by**, followed by the name. The panel **Who you are**
   is described in :doc:`sign-in`.
#. **The node.** With no node chosen, the node selector opens inside the flow:
   **Use this node** makes the node the active one. A node that does not answer
   is named, with **Try again**. Otherwise the line reads **On**, followed by
   the node.
#. **The sign-in.** If you have not entered the node, press **Enter with
   ORCID** or **Enter with the node's password**. After the sign-in the flow
   opens again by itself, with the choices you had made.
#. **Into which room.** The node lists the rooms you can write in: those where
   you are owner, admin or editor, each with your role. The room you are in
   comes first, marked **you are here**, and is already chosen. With more than
   eight rooms, **Find a room** filters the list. Click a room to choose it.
   If none fits, **Bring into a room…** closes the flow and brings the study
   into a new room (see :doc:`bring-a-file-into-a-room`).

Licence and embargo
^^^^^^^^^^^^^^^^^^^

The third part lists the licences that the study declares. They are changed in
the **Inspector** of the licence nodes, not here; a study with no licence says
so. If the study holds embargo nodes, a line says how many travel with it.

Under **This publication:**, choose **visible at once** or **under embargo
until…**; the second choice asks for a date.

Publish
-------

The button **Publish** at the foot of the panel stays grey while something is
missing, and its tooltip names what, in order, for example «still needs: verify
the ORCID → choose the room». When nothing is missing, pressing it records the
publication in the **Log**, with the node, the room and the embargo, and a
message says that the delivery to StratiGraph comes with phase 2. The nodes left
out as study use are named once more in the same message.

What you get
------------

- A study checked for publication: signed by a verified author, on a node
  where you have entered, in a room you can write in, with its licences and the
  embargo of this publication chosen.
- The room and the embargo you chose are kept while the flow is closed, and
  across a sign-in on the node, until the window is closed. Nothing of them is
  written in the study.

A study published by a node's Catalog is then opened by others to read, and
cannot be changed in place: whoever wants to work on it creates a room from it
(see :doc:`create-a-room`).

See also
--------

- :doc:`sign-in`, for the author, the node and the sign-in.
- :doc:`bring-a-file-into-a-room` and :doc:`enter-and-share-a-room`, for the
  room the study lives in.
- :doc:`/how-to/files/pin-a-version`, to fix the version a citation points at.
- :doc:`/explanation/open-enter-create`, on files, rooms and published studies.
