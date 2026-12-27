.. _how-to-rooms-bring-a-file-into-a-room:

Bring a file into a room
========================

*Bring the file you are working on into a new room.*

A study you have on your disk can become a room: EMStudio creates the room, sends
the files the graph cites, puts the graph in the room and enters it. From that
moment the live copy of the study is the room's. Your file stays where it was,
unchanged, and keeping a copy on the disk later is a separate gesture.

Before you start
----------------

- Open the study from its ``.em.json`` (see :doc:`/how-to/files/open-save-recent`).
  The files the graph cites with a relative path are looked for in the folder of
  the ``.em.json``, and in the DosCo folders the file declares.
- Do the three steps of the chip's panel at the top right: an **Author**, a
  **Node** that answers, and **Log in** to it (see :doc:`sign-in`). If one is
  missing, the gesture opens the panel at that step and goes on by itself once it
  is done.
- The files are read where they are on your computer, by EMStudio's local
  service, the bridge. The desktop application starts its own. In the web
  version, the page needs a bridge running on your computer: without one, the
  window below stops with **The room importer stopped:** and the reason.

Create the room with the study in it
------------------------------------

#. Choose ``File ▸ Room ▸ Bring this into a new room…``. The same command is **Bring into
   a room…** in the tab **My space** of the chip's panel.
#. The dialog **Bring this into a new room** asks for the room's name, for
   example «Templu Mare 2026». Press **Create and put it there**.
#. The window **Resources of the graph → room**, followed by the name, opens and
   says **Creating the room and reading what the graph cites…**. Then it shows
   the files of the study in five groups, each with the number of files and
   their size:

   **Found on this computer**
      The files that will be sent. For each one choose **Upload** (the default),
      **Leave as a reference** or **Skip**. **All of them:** sets the choice for
      the whole group, and the line that ends in **files, one by one** opens the
      list file by file. A folder of tiles (a 3D Tiles tileset) goes up as one
      ``.3tz`` file.
   **Already in the room's storage**
      Files the node already holds with the same content: nothing is sent again.
   **At home in another room**
      Files already on the node, kept by another room. By default this room hosts
      them as they are (**Host it here (its home stays)**). **Move here** brings
      them under this room, and their rights become this room's; **Leave as a
      reference** keeps them as a reference to the other room.
   **External references (NAS, URL)**
      Addresses that are not files of this computer: counted and left as they
      are.
   **Missing**
      Paths that cannot be found: counted, named and left. To find them first,
      see :doc:`/how-to/files/find-missing-files`.

   Photographs taken in one session appear as a **Proposed lot**. Tick **one lot
   (one acquisition)** to record them as a single acquisition.

#. Read the line **To upload:**, with the number of files and their size, and
   press **Upload**. If you chose **Move here** for some files, a confirmation
   lists the rooms they leave and the rooms whose graphs will cite them as a
   reference; answer **Move here** or **Leave them as references**.
#. The window shows the progress (**Sending ·** the bytes sent of the total).
   **Pause** stops the upload between two pieces and **Resume** takes it up
   again.

To stop before anything is sent, press **Later**: the room exists and is empty,
and the graph is not in it. Choosing ``File ▸ Room ▸ Bring this into a new room…`` again
with the same name takes it up again.

What you get
------------

- A new room on the node with the graph in it and you as its **owner**. The
  window ends with one line, **Uploaded** … **already in the storage** …
  **references** … **missing** …, and the link to the room on the node.
- EMStudio enters the room: the status bar reads **Room**, followed by the name
  of the room and of the node, and the graph you see is the room's copy.
- What goes up is visible only to the room's participants, unless its resource
  node (or its lot) says otherwise.
- Your ``.em.json`` on the disk is unchanged. To keep a copy of the room's
  study on your disk, use ``File ▸ Save as…``.

If a room with that name already exists on the node, it is taken up again only
when you are its owner or an admin, as after **Later**. For anybody else the
window stops and says that only its owner takes it up again: enter that room
instead, or choose another name.

Send more files later
---------------------

Inside a room, **Resources of the room…**, under **Room** in the tab **Where you work** of the chip's panel, opens the same window for the room you are in, for
its owner and its admins: the files the graph cites that the room already holds
appear under **Already in the room's storage**, and the others can be sent as
above.

For a study with many files, or large ones, ``File ▸ Room ▸ Upload the cited
files to the room's bucket…`` opens the window **Where the files are**, from which
the files the study cites go to the room's bucket, each one with its record (a DTC: who made it, how it came here, under
which licence), which you confirm once before anything goes. EMStudio measures the
time the sending takes, sends the masters first, and keeps a queue that can be
paused and resumes where it stopped, also after EMStudio has been closed. The
window and its steps are described in :doc:`/how-to/archive/bucket-data`.

Files can also be deposited in the room by hand, as one lot with its licence and
its author: in the **Archive** workspace, click the tab **In the room** of the
**Files** window and, under the list of the room's files, open
**Bring files into the room…**; there, fill in **Source of the files (DTC)**,
sign the delivery and drop the files (see :doc:`/how-to/archive/storage`). No
file enters the room's bucket without its record. The same tab lists the files
the room already holds, searched by their words (see
:doc:`/how-to/archive/the-nodes-files`).

Files on their way from another node
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When a room is shared by two nodes, a file that has not arrived yet says **On its
way from** the other node: it arrives with the next full delivery. See
:doc:`/how-to/archive/where-the-files-are`.

.. _how-to-rooms-declare-a-derivation:

Declare a derivation
^^^^^^^^^^^^^^^^^^^^

The form **Declare a derivation** records that a resource came out of others: an
orthophoto out of a flight of photographs, a mesh out of a lot. Nothing is
guessed from dates or names: the derivation is what you declare. The form is in
two places: at the foot of the window **Where the files are**, behind the button
**Declare a derivation…**, for any study, in a room or not; and, inside a room, in
the panel **Bring files into the room…**. It appears once the study has
documentation (lots or resources).

#. In **Output**, pick the resource that resulted.
#. In **Inputs**, pick what it came from: the lots first (marked ▣), then single
   resources. Several can be picked together.
#. In **Tool**, write the name of the program, for example Metashape, Blender or
   QGIS. The name is enough.
#. Press **Declare**. A line says that the output is declared as
   derived from its inputs.

See also
--------

- :doc:`create-a-room`, to create an empty room.
- :doc:`enter-and-share-a-room`, to invite the people of the project.
- :doc:`/how-to/archive/bucket-data`, to send every file the study cites to
  the room's bucket.
- :doc:`/how-to/sources/declare-provenance`, for stamps and the transformation
  chain of the files on disk.
- :doc:`/explanation/open-enter-create`, on where the copy you edit lives.
- The `REST door of a room <https://docs.stratigraph-eccch.eu/projects/node/en/latest/REST-API.html>`__, in the StratiGraph Server manual, for
  whoever connects another tool to a room.
