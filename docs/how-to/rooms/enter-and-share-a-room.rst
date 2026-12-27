.. _how-to-rooms-enter-and-share-a-room:

Enter a room and share it
=========================

*Enter a room of your node, work in it with the others, and invite the people of the project.*

A room keeps its study on the node. Entering it attaches you to the room: you receive its graph, and from then on what you edit is written
there, for everyone in the room, under your name. The verbs are explained in
:doc:`/explanation/open-enter-create`.

Before you start
----------------

Log in to your node, as described in :doc:`sign-in`. The rooms of a node are
listed only to someone who is logged in to it.

Enter a room
------------

#. Click the chip at the top right of the window to open its panel, and go to
   the tab **My space**. Under **Rooms on this node**, the node lists
   **Your rooms** and **Shared with you**; each shared room shows the role you
   have in it. With more than eight rooms, a field **Find a room** filters the
   list by name.
#. Click the name of the room. EMStudio enters it and opens its graph.

The status bar now reads **Room**, followed by the name of the room and of the
node. The tab **Where you work** of the chip's panel shows the room with your
role, and the commands described below.

There are other ways into a room:

- ``File ▸ Open Recent`` lists the rooms you entered, beside the files; a room
  reopens on the desktop and on the web alike.
- Under **Mode**, in the tab **Where you work**, **In a room** enters again
  the last room you were in on the active node. If you have not logged in to the node
  yet, the chip's panel opens on the tab **Me**, at the node's line: log in with ORCID or
  with the node's password, and the room opens by itself on the way back. If the
  node does not answer, EMStudio says so and you stay where you were; closing
  the panel changes nothing either.
- A link from the node's own pages, or from EM Tools, opens EMStudio on that
  room. If you are not logged in to that node, EMStudio asks you to log in first and then enters (see :doc:`open-in-the-other-editor`).

Work in the room
----------------

Your **role** decides what you can do. A **viewer** reads and is seen by the
others: the room refuses the edits, and EMStudio says **read-only**. An
**editor** writes. An **admin** also manages the people of the room, and the
**owner** is the one who created it.

What you change reaches everyone in the room and carries your name. The others
are shown as **presence**: in the tab **Where you work**, the line **◍**
followed by the number of people **in the room** lists, when you hover it, who
is there and how many nodes each one has selected; the nodes they select are
marked on your canvas. Another person's selection never moves yours.

When two people change the same field, the room keeps one value. If it keeps the
other person's, EMStudio puts the room's value back in your copy and says whose
change was kept and when.

If the network drops, you stay in the room: the status bar reads **no network**
with the number of changes waiting, and they are sent when the room can be
reached again.

Put back what another person removed
------------------------------------

People who work in the same room can cross each other: you have just drawn a
shape or written a unit, and somebody removes it. When that happens within half a
minute of your last touch, a notice says who removed what, **which you had just
worked on**, with the button **Put it back**. Press it, and the thing returns as
it was, under the name of whoever made it, in one step of ``Edit ▸ Undo``. The
notice stays for about twelve seconds.

In a room, today, the undo of the person who deleted something does not bring it
back. Another person of the room can put it back from this notice.

Invite people
-------------

The owner and the admins of a room manage who is in it.

#. In the tab **Where you work** of the chip's panel, under **Room**, press
   **Share with…** (or **Room settings…**). The room's panel opens inside the
   chip's panel, with the room's name, **yours** or the name of its owner, and **Your
   role**.
#. Under **Members**, the people of the room are listed with their ORCID iD and
   their role; **×** removes a person from the room.
#. Under **Invite by ORCID**, type the person's ORCID iD, choose the role
   (**viewer**, **editor** or **admin**) and press **Add**. The role is written
   at once.
#. Or, under **Invite with a link**, choose the role (**viewer** or **editor**)
   and press **New link**. Press **Copy** and send the link: the node keeps only
   a fingerprint of it and does not show it again.
#. **← Back** returns to the tabs of the chip's panel.

**Share this room…**, under **Room**, opens the node's own page for the room in
the browser (**Open on the node** opens the same page). There the people, the
teams, the invitations and the transfer of the room to another owner are
together in one place.

A member who is not an admin sees, in **Room settings…**, the owner of the room
and their own role.

Leave the room
--------------

**Leave the room**, under **Room**, closes the room's graph in this window. The
room stays on the node, and you can enter it again from the tab **My space** or from
``File ▸ Open Recent``.

To keep a copy of the room's study on your disk, choose ``File ▸ Save as…``
while you are in the room (see :doc:`/how-to/files/open-save-recent`). The copy
is a file of yours; the room goes on as it is.

Delete a room
^^^^^^^^^^^^^

The owner of a room, and the operator of the node, find **Delete room…** at the
foot of the room's panel. The dialog **Delete the room**, followed by the
room's name, lists what goes for
good (the room and its document with its history, its members and their roles,
its invitations, the groups given access to it, the uploads still pending) and
what stays: the files in the node's store. Type the room's identifier to confirm
and press **Delete the room**. If you are in that room, EMStudio leaves it
first. Files that no other room cites remain in the store, where the node's
operator can reuse them or delete them.

.. _how-to-rooms-room-repair:

A room that does not open, a repaired room
------------------------------------------

The document of a room can be damaged on the node, as a file can on a disk. The
node does not lose its records of it, and the room can be repaired from
EMStudio by whoever manages it: its owner, its admins and the node's operator.

When a room does not open
^^^^^^^^^^^^^^^^^^^^^^^^^

If the document of a room does not read, entering it opens the window **The room
does not open**: **The room «…» does not open: its document does not read, and
it needs a repair. Nothing has been lost from the node's records of it.**

- If you may repair it, the window says so and offers **Repair the room…**,
  which opens the repair window described below, and **Not now**.
- Otherwise it says that repairing the room is for its owner or the node's
  operator, and where they will find **Repair the room…**. **Understood** closes
  the window.

A room can also open with a fault noted on it: some of its rights do not read
(the node then keeps the files they concern closed until the room is repaired),
the node could not read its store at the last attempt, or its document has a
fault the node has noted. A message says it once, with **Repair the room…** for
whoever may repair it.

Repair a room
^^^^^^^^^^^^^

#. Press **Repair the room…** in one of the messages above, or choose
   ``File ▸ Check and repair…``, then **A room on the node…**, and type the name
   of the room.
#. The window **Repair the room «…»** lists what is wrong, the worst first, as
   the window for a file does (see :doc:`/how-to/files/repair-a-file`). Under
   **The ways back** it proposes the ways that the node offers:

   - **The copy open on the node (the most recent state)**;
   - **The last revision that reads, with the work done since replayed on it**;
   - **The repairer on the damaged document, with the last revision that reads
     beside it**.

   Each way says what it saves, what it loses, by name, and how many files stay
   closed to everyone until a person reopens them, because their rights went
   with what was lost. A way that is not available says why, and one way is
   marked **recommended**.
#. Choose a way and press **Repair the room this way…**. EMStudio shows what the
   repair will give, then asks you to type the room's name to confirm.

The room's document is replaced by a new revision, and the node keeps the
damaged one. Whoever is in the room is asked to open it again, as described
below.

Whoever may not repair the room reads, in the same window, whom to write to: the
owner of the room, with their ORCID iD, or the node's operator, who will find the
same window in the same menu. A node whose s3Dgraphy is older than the repairer
says that it has no repairer yet, and that its operator has to update it.

When the room you are in has been repaired
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When someone repairs a room while you are in it, or brings it back to an earlier
revision, the node closes the room's connection. EMStudio does not reconnect by
itself, and opens the window **The room has been repaired**: what the window
shows is no longer the room.

The changes you had made that had not reached the room yet are not lost, and
they are not sent onto the repaired room. The window says how many they are, and
lists them in words, up to eight and then **…and … more**: for example **add
US99**, **remove US14**, **change the name · US1**, **add the relation US12 →
US13**, followed by the name of the relation. When everything had arrived, it
says so: nothing is lost.

EMStudio saves these changes apart, never over a file that exists: a copy of the
room as the window showed it, with your changes in it, named after the room,
the word ``not-arrived`` and the date and time. It opens like any em.json.

.. tab-set::
   :sync-group: platform

   .. tab-item:: Desktop
      :sync: desktop

      The copy goes into a folder of EMStudio's own, with the list of the
      changes beside it in a file ending in ``.ops.json``. The window says where
      (see :doc:`/reference/file-locations`).

   .. tab-item:: Web
      :sync: web

      The copy is downloaded into the browser's downloads folder.

Then choose:

- **Open the room again** closes the old copy and enters the room afresh: what
  arrives is the repaired document, and nothing is replayed on it.
- **Not now** leaves the old copy on the screen, out of the room, so that you can
  still look at it. What you change in it no longer reaches the room. Enter the
  room again from the tab **My space** or from ``File ▸ Open Recent`` when you
  are ready.

If the changes could not be saved apart, the window says so and offers **Save a
copy…** before you open the room again.

Files that other tools put in the room
--------------------------------------

A room also holds files that other programs uploaded to it, for example the
photographs of a unit sent by a database of the excavation, or the plans of a
GIS. Such a file has no extension in its address, so EMStudio reads what it is
from the graph: the type of media declared on its node, otherwise the extension
of the node's name or of one of its addresses. A photograph of the room is
therefore shown as a picture in the **Inspector** and in the **Viewer & card**
window, as a photograph on the disk would be. A GeoJSON plan of the room is
drawn in the **Space** workspace, reprojected into the study's reference system like
any plan. EMStudio's bridge keeps a copy of it by its digest, so a
second opening sends no bytes again.

What you get
------------

You work on the room's copy of the study together with the others, each change
signed by its author, and you decide who else comes in and with which role.

See also
--------

- :doc:`create-a-room` and :doc:`bring-a-file-into-a-room`, to make a room.
- :doc:`open-in-the-other-editor`, to open the same room elsewhere.
- :doc:`/how-to/files/repair-a-file`, the repair window for a file.
- :doc:`report-errors-to-the-node`, EMStudio's errors and the node's case numbers.
- :doc:`/reference/menus`, for the chip's panel.
- :doc:`/explanation/open-enter-create`, on the three verbs.
- The `REST door of a room <https://docs.stratigraph-eccch.eu/projects/node/en/latest/REST-API.html>`__, in the StratiGraph Server manual, for
  whoever connects another tool to a room.
