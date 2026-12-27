.. _how-to-archive-the-nodes-files:

Find your files on the node
===========================

*Search the files a StratiGraph node keeps for you, correct their words, and
bring them into the study.*

A StratiGraph node keeps the files of its rooms once, by their fingerprint, with
the words that describe them: a title, a description, the units and the
documents that cite them, the site, the authors, the software. The **Files**
window of the **Archive** workspace reads that list from the node. Its three
tabs, at the top of the window, say where to look: **Disk** is a folder of this
computer, **In the room** is every file the room you are in cites, and
**All mine** is every file of the node that you may read, whatever its room.
No byte is copied when you look, search or choose: the files stay on the node
until a study really uses them.

.. image:: /_static/screens/windows/files-tabs.png
   :alt: The Files window with its three tabs, Disk, In the room and All mine, open on a folder of the project.

Before you start
----------------

- Switch to the **Archive** workspace. The **Files** window is at the centre,
  with the **Shelf** under it.
- Log in to the node (see :doc:`/how-to/rooms/sign-in`). For **In the room**,
  enter a room too (see :doc:`/how-to/rooms/enter-and-share-a-room`);
  **All mine** needs only the login.
- The node must be StratiGraph Server with the search of the files. An older
  node says that it does not list files yet, and which server it needs.

Search the files
----------------

#. At the top of the **Files** window, click **In the room** or **All mine**.
#. Write in the search field (**Search the files of this room…** or
   **Search every file you may read on this node…**). Every word must be
   found, in the title, the description, the file name, the units, the
   documents, the site, the study, the authors, the software or the technique;
   accents and capitals do not count, and a word may be the start of a longer
   one. The search starts when you stop typing, or at once with :kbd:`Enter`.
#. Narrow the list with the menus beside the field: the kind (**Every kind**,
   **3D model**, **Picture**, **Document**, **Data**, **Other**), the site
   (**Every site**), and in **All mine** the room (**Every room**). Write an
   ORCID iD or words of a name in **Author…** to keep the files of one person,
   and tick **without a description** to find the files that still lack their
   words.
#. Choose the order: **Order: the node's**, **By relevance**, **By date**,
   **By name** or **By size**; the arrow beside the menu turns it round. In
   **Group the rows**, choose **No groups**, **By kind**, **By site** or
   **By unit**. **⟳** asks the node again.

Each row says where the words were found, for example **found in: title,
unit**, and carries its marks: **closed** or **closed until** a date for a file
under embargo, **not on this node** for a file that is cited and whose bytes the
node does not hold, **of another site:** followed by the name of the site, and
**stamps that contradict each other**. The line at the foot says how many files
are shown, of how many, and how many are closed; **Show more** brings the next
ones.

When there is no list, one sentence says what to do instead: no node is
configured, this computer is offline, the node does not answer, no room is
open, you have no role in the room, your access has expired. **Disk** works in
every case.

Read and correct the words of a file
------------------------------------

#. Click a row. Its preview opens beside the list, or under it when the window
   is narrow.
#. The preview shows the **Title** and the **Description**, who wrote them and
   when (**Words by** followed by the person and the date), then the file's
   facts: **File**, **Kind**, **Date**, **Lives in** (the room that is the
   file's home), **Site**, **Units**, **Documents**, **Licence**, **Made with**
   and **Digest**.
#. To correct the words, change the title or the description and click
   **Save the words**. The node keeps them for the file, and whoever reads the
   file reads these words.
#. Under the facts, the stamps of the file: **One stamp (never changed here).**,
   or several, said in agreement or listed with what contradicts what. When the
   node's current words differ from the stamp's, a line says so, with who wrote
   them and when.

The stamp is never changed: it is a dated statement, and the words saved here
sit beside it. These words belong to the file, for everyone who reads it; a
study that wants words of its own writes them in its own graph, in the
**Inspector** of the resource. The fields can be read but not changed when the
file is closed (**A closed file: its words are read only.**), when you are not
logged in, or when the node refuses you, and then the node's own reason is
shown.

Put files on the shelf
----------------------

#. Choose one or more rows: a click, :kbd:`⌘`-click (:kbd:`Ctrl`-click on
   Windows and Linux) for more, :kbd:`⇧`-click for a run.
#. Click **Add to the shelf** at the foot of the list (**Add 3 to the shelf**
   for three files). The **＋** at the end of each row, or **Add to the shelf**
   in the preview, does the same for one file, also with a finger on a tablet.
   You can also drag the rows onto the **Shelf**.

The shelf keeps the digest, the title, the description and the node's address
of each file: no byte is copied, and the entry is recorded as a reference. An
entry that comes from the room of the open study is marked **from this
excavation**; one from another site is marked **for comparison**, with the
mark **Of another site:** followed by the site's name. The shelf is described in
:doc:`the-shelf`.

Bring a file into the scene
---------------------------

#. Drag the entry from the **Shelf** onto the **3D scene** of the **Space**. A
   row dragged straight from the **Files** window onto the scene goes onto the
   shelf first, then into the scene.
#. A 3D model becomes a resource of the graph, cited by the node's address, in
   one step of the history; when the graph already has a resource for the same
   bytes, that one is used. The bar **Place** followed by the model's name then
   opens below the scene and asks for its scale, its levelling, its orientation,
   its position and its epoch, starting from the point where you dropped it (see
   :doc:`/how-to/space/place-objects`).
#. Any other file opens the window **Bring in…** with its address, as described
   in :doc:`/how-to/bring-in/porta-dentro`.

A model of another site goes in without a question. The shelf entry and the
**Inspector** of the resource say **Of another site:** followed by the name of
the site, the **Log** records it, and the message that appears has **Undo**.

When the file's home is another room, EMStudio asks the node who will not see
it, and says for example **3 people of this room will not be able to open it:
the file lives in «Survey 2015»**. When you may move the file's home, the message
has **Move here**, and the file then lives in this room. Neither message stops
the file from entering.

Replace an old address with the node's
--------------------------------------

A graph made before the node listed its files may cite a file by an ``s3://``
address of the object store. When you are in a room and the resource records
its digest, its **Inspector** offers **Replace the address with the node's**:
the graph would cite the node's address instead. Nothing changes until you
press it, the change is one step of the history, and the message has **Undo**.
When the graph cites a file and the node does not hold its bytes, the
**Inspector** says **Cited by the graph, not on this node**.

What you get
------------

- Every file you may read on the node, found by its words rather than by
  folders, with the place where the words were found.
- Titles and descriptions corrected once on the node, for everyone who reads
  the file, with who wrote them and when; the stamps untouched.
- Files on the shelf without a copy of their bytes, and from the shelf into the
  scene: a model as a placed resource of the graph, any other file through
  **Bring in…**.

See also
--------

- :doc:`storage`, for the tab **Disk** and for depositing files in the room.
- :doc:`the-shelf`, for the entries on the shelf.
- :doc:`/how-to/rooms/bring-a-file-into-a-room`, to put a whole study in a
  room.
- :doc:`/reference/windows`, for the **Files** window and its modes.
