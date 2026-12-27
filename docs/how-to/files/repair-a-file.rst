.. _how-to-files-repair-a-file:

Repair a file that does not open
================================

*Read what is wrong with an em.json, choose the cure of each fault, and write a repaired copy beside it.*

A file can be damaged in many ways: cut in half by a full disk or an interrupted
synchronisation, left with the marks of a conflict, written with two nodes under
one identifier, or with an order of time that turns in a circle. EMStudio does
not repair a file by itself. It asks the repairer of s3Dgraphy, the library that
reads and writes the em.json, and shows you what the repairer finds: what is
wrong, the cure of each fault, what is saved and what is lost, by name. The
result is always a new file beside the damaged one, and the original stays as it
is.

Before you start
----------------

The repairer runs in EMStudio's bridge, the local service that carries
s3Dgraphy.

.. tab-set::
   :sync-group: platform

   .. tab-item:: Desktop
      :sync: desktop

      The bridge starts with the application, so the repairer is always there.
      If the bridge is not answering yet, the window says so: wait a moment and
      try again, or restart EMStudio. A bridge older than the repairer says its
      level and asks you to update EMStudio.

   .. tab-item:: Web
      :sync: web

      The repairer works only when a bridge answers beside the page. Without
      one, the window **Repair «…»** says that the file cannot be repaired from
      here and names the ways that remain: open the file in the desktop
      EMStudio, or start the bridge beside the page. Nothing is repaired in the
      browser alone, and the file stays as it is. A node repairs only its own
      rooms (see :ref:`how-to-rooms-room-repair`).

When a file does not open
-------------------------

When an em.json does not open, EMStudio asks the repairer what happened and
says it in one sentence, for example **«Sacello.em.json» does not open: The file
stops in the middle** (line 37). Beside the message there is **Repair the file…**,
which opens the window described below. This happens whichever way the file came
in: ``File ▸ Open…``, ``File ▸ Open Recent``, the **Files** window, a file
dragged onto the window, or a file given by the system. When the repairer does
not answer within a few seconds, the message keeps the reason that the browser
or the system gave, and **Repair the file…** is still there.

A study published on a node that cannot be read is said in a message with the
same button.

When a file opens but loses something
-------------------------------------

A file can open in EMStudio and still hold pieces that another tool (s3Dgraphy,
EM Tools in Blender, the node) would drop or refuse, such as a key written twice
or a relation that points at nothing. After a file opens from the disk, EMStudio
asks the repairer in the background. When it finds such pieces, a message says
how many, for example **«Sacello.em.json» opened, but 1 piece of it does not read
as written (another tool would drop it or refuse it).**, with **Repair the
file…**. The **Log** gives the repairer's sentences.

When the repairer only finds things to look at, such as a cycle in the order of
time, nothing is lost: a line in the **Log** says how many there are, and points
to ``File ▸ Check and repair…``.

Check any file
--------------

#. Choose ``File ▸ Check and repair…``. EMStudio asks **What do you want to
   check?**:

   - **The file in front, as it is on disk**, followed by its name: the file of
     the active graph, read again from the disk (*desktop only*, for a file
     that has a path);
   - **A file…**, to choose an em.json in the system's dialog or the browser's;
   - **A room on the node…**, to check a room of the node you are logged in to
     (see :ref:`how-to-rooms-room-repair`).

#. The window **Repair «…»** opens on the file, with the repairer's verdict at
   the top: the file reads whole, it opens but loses a number of pieces on the
   way, or it does not open.

Read the window
---------------

.. image:: /_static/screens/dialogs/repair-file.png
   :alt: The repair window of a file cut in the middle: what is wrong, a good copy beside it, what is saved and what is lost, and the button that writes the repaired file.

The window has four parts.

**What is wrong, the worst first** lists the faults in order of gravity: **does
not open**, then **opens, losing**, then **to look at**. Each fault has a title
in words, the place where it is (the line, the graph, the identifier) and the
repairer's own sentence. Under each fault, its cure:

- **Cure, already chosen (it changes nothing of what was written)**: a safe
  cure, such as reading a file written in UTF-16 instead of UTF-8. It is
  applied without asking.
- **This touches the content — your choice:** the cure changes what the study
  says, so you choose among the options with the round buttons. The first
  option is always **Leave it as it is**, and it is the one already chosen. For
  two different nodes that share one identifier, for example, the options are **Keep the
  first, set the others aside** and **Keep the last, set the others aside**; for
  the marks of a conflict, **Keep the first version (ours)** and **Keep the
  second version (theirs)**. When a fault that stops the file from opening
  waits for your choice, the window says **Without a choice the file cannot be
  made to open.**
- **Nothing is changed: an archaeologist's decision, to look at in the graph.**:
  a fault of this kind, such as a cycle in the order of time, is a question of
  interpretation, and the repairer does not decide it.
- **No cure: the repairer cannot rebuild this.**

**A good copy beside** proposes an earlier copy of the same file. A copy gives
back what this file can no longer give, such as what came after a cut. Only what
is unreadable is taken from the copy, each piece marked; where the two differ,
the damaged file wins. The window proposes:

- **No copy: repair with what the file has**, the choice at the start;
- **The version before the last save (kept by EMStudio)**, with its date and
  size, first of the copies when EMStudio has kept one (see
  :ref:`how-to-files-repair-kept-copy`; *desktop only*);
- the files of the same folder with the same name, such as a ``.bak``, an
  earlier version or a conflict copy made by OneDrive, with their date and size
  (*desktop only*);
- **The room «…» on the node, as it is now**, when you are in a room, and
  **Another room on the node…**, when you are logged in to a node;
- **Choose a file…**, to point at a copy yourself.

When EMStudio finds no copy, the window says so. In the browser a save is a
download, so the earlier versions of the file are in your downloads folder:
choose one from there.

When a copy is chosen, the window says how many pieces come from it, and
compares how many nodes and relations the copy holds with how many the repaired
file holds.

**What is saved** gives, for each graph, the number of nodes and relations that
come into the new file. Units that have no number in the damaged file stay
without one: the window says how many they are, and neither the repairer nor
EMStudio gives them a number.

**What is lost, by name** lists every piece that does not come into the new
file, with its line and its identifier, or says **Nothing is lost.** The pieces
set aside are kept word for word in the report beside the new file.

Every choice is sent to the repairer again, and the last two parts change with
it. The titles of the faults and the choices are in the language of the
interface. The sentence of detail under each fault and the list of what is lost
are written by the repairer, which names lines and identifiers, and they are in
English.

Write the repaired file
-----------------------

#. Choose the cures and, if you have one, a good copy.
#. Read the sentence above the buttons. It says the name of the new file, where
   it goes, and that the original stays as it is, for example **The result is a
   new file, «Sacello_repaired.em.json», beside it, in …, and it opens at once.
   «Sacello.em.json» stays as it is.**
#. Press **Write the repaired file and open it**. **Cancel** closes the window
   and writes nothing.

.. tab-set::
   :sync-group: platform

   .. tab-item:: Desktop
      :sync: desktop

      The new file is written beside the original. The box **and the report
      beside it (.repair.json: every action, every loss, the pieces set
      aside)** is ticked: the report is written with it, under the name of the
      new file followed by ``.repair.json``.

   .. tab-item:: Web
      :sync: web

      The new file is downloaded, because a page cannot write beside a file it
      was given, and it opens at once. The box of the report is not ticked, so
      that there is one download only.

The new file is named after the original with ``_repaired`` before
``.em.json``. When a file of that name is already there, the new one becomes
``_repaired_2``, ``_repaired_3`` and so on: a file that exists is never written
over. The bytes written are the ones that the window showed. A message and the
**Log** confirm the name and the folder.

The note of the repair
----------------------

A repaired file remembers its repair. When it opens, the **Log** writes one line
for each repair it has had, for example **«Sacello_repaired.em.json» is a
repaired file. Repaired on … with s3Dgraphy … (safe cures): 1 piece lost, 0
recovered from the good copy, 1 set aside.** The **Study** window shows the same
lines in the section **Repairs** of the graph's properties; hovering a line shows
the repairer's own note, in English. The note is read, not edited, and it stays
in the file at the next save.

.. _how-to-files-repair-kept-copy:

The copy kept at each save
--------------------------

On the desktop, before a save writes over a file, EMStudio puts away the version
that was on the disk. It keeps one copy per file, in a folder of its own and
never beside the file, so that a OneDrive folder does not synchronise it. Each
save replaces the copy with the version that came just before. A file on the
disk that does not read never replaces a good copy: the copy of the last good
version stays, and the **Log** says so. This is the copy that the repair window
proposes first, as **The version before the last save (kept by EMStudio)**.

The copy is made first, and the file is written after it. If the copy cannot be
made, for example because the folder cannot be written or the disk is full, the
window **The copy before saving** says why and asks: **Save without the copy**
writes the file and keeps the earlier copy as it was; **Do not save** leaves the
file on the disk as it was and your work in the window.

The copies are listed in ``Settings… ▸ General``, under **Copies kept at each
save**: each with its file, its folder, when it was made and its size, and the
space they take in all. **Delete** removes one copy at once; **Delete them all**
asks for a confirmation first. The files themselves are never touched. Where the
folder is on each system is said in :doc:`/reference/file-locations`.

In the browser a save is a download and writes over nothing, so EMStudio keeps no
copy there: the earlier versions stay in your downloads folder, and the section
of the Settings says so.

What you get
------------

A new file, ``…_repaired.em.json``, that opens, with a report of every action and
every loss beside it and a note of the repair inside it. The damaged file stays
as it was, for a second attempt or for a closer look.

See also
--------

* :doc:`open-save-recent`, opening and saving files.
* :ref:`how-to-rooms-room-repair`, a room that does not open and a repaired room.
* :doc:`/reference/settings`, section **Copies kept at each save**.
* :doc:`/reference/file-locations`, where the copies are kept.
* :doc:`/reference/emjson`, what an ``.em.json`` holds.
