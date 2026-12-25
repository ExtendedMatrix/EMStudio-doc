.. _explanation-open-enter-create:

Open, enter, create
===================

*The file, the room and the published study: where the copy you are editing lives, and the three verbs that reach it.*

Before starting to work, one question decides everything else: **where does the
copy you are editing live?** It has two answers. Either it lives on your disk,
and it is a file of yours; or it lives on a StratiGraph node, and then it is a
room. EMStudio names the gesture that reaches each place with a verb.

The three verbs
---------------

**Open** a file from the disk.
   ``File ▸ Open…`` reads an ``em.json`` of yours. Your computer is all it
   needs: you are the keeper of the file, and saving writes it back where it
   came from. This is how EMStudio works on its own.

**Enter** a room.
   A room is a study that lives on a node. Entering it attaches you to the
   room where the study already is: you receive its graph, and from then on what you
   write is written there, for every member, under your name. The rooms of a
   node are listed in the chip's panel, under **My space**.

**Create** a room.
   ``File ▸ Room ▸ Create a room…`` makes a new, empty room on your node;
   ``File ▸ Room ▸ Bring this into a new room…`` makes a room from the study you have
   open, with its files. Whoever creates a room is its owner: ownership is born
   from the gesture.

A study that lives on the node is always a room, even when you are its only
member. A room with one member is your own table on the node, and it can welcome
the others later. Working online therefore always means working in a room. The
web version of EMStudio can also open an ``em.json`` from your computer and give
it back as a download, which is the verb *open* carried into the browser.

Three keepers, three words
--------------------------

**The file is an object, the room is a place, the published study is a
citation.**

- A **file** on your disk is yours. You open it, change it, save it, copy it.
- A **room** is a place where a study is kept and worked on by its members, each
  with a role: a *viewer* reads, an *editor* writes, an *admin* also manages
  the people, the *owner* created it.
- A **published study** is a version that a node's Catalog has fixed and that
  others can cite. EMStudio opens it from the Catalog **to read**: a change is
  taken back, **Save** says there is nothing to save, and the published version stays exactly
  as it was cited. New work on it continues in a room, with **Create a room
  from here**, or, on the desktop, in a copy of your own made with **Save as…**;
  it may become a new published version in its turn.

One passes from one keeper to another only with an explicit gesture:
**Bring this into a new room…** turns a file into a room; ``File ▸ Save as…``,
inside a room, makes a copy of the room's study on your disk; a node publishes a
room's study in its Catalog. Each gesture is named, so that there are never two
copies that both believe they are the original.

One room, one living graph
--------------------------

A room is the living copy of its study. Two groups who work on the same study
work in the same room, as members; a project that divides its work divides it
by graphs inside the same study, not by parallel rooms. Two rooms can share
files: the node keeps each file once, under the fingerprint of its content, and
both rooms cite it.

The gestures that move units from one graph of a file to another (moving them,
extracting them to a parallel graph, gathering two graphs) act on the file, and
a room refuses them for now: its changes travel one node at a time, and a link
between two graphs has no change of its own yet. You make such a gesture on the
file, then bring the file into a room (see :doc:`one-file-many-studies`).

What travels, and how far
-------------------------

Three kinds of thing travel between the people of a room and between your own
programs, and each has its own reach.

**The study** (the graph, the documents, the provenance of the files) reaches
the whole room. A unit you add is there for every member, with your name on it.
When two people change the same field, the room keeps one value and EMStudio
says whose change was kept.

**Presence** reaches the room as information. You see who is in the room and
which nodes each one has selected, marked on your canvas. Another person's
selection never moves yours, and yours never moves theirs.

**The live link between your own programs** reaches only you. With the mode
**With an app**, a unit selected in EMStudio is selected in Blender and the
other way round (see :doc:`/how-to/extensions/live-sync-with-em-tools`). This
tight link belongs to one person's tools, on the same computer or the same
network; it can stay on while you are in a room.

Where you work
--------------

The chip at the top right of the window shows the place you are working in
beside your name, with its sign: the computer, the application by its name, or
the room with the faces of who is in it. Its tab **Where you work** offers the
three places as one choice:

- **On this computer**: the files of your disk, the verb *open*;
- **With an app**: the live link with EM Tools in Blender;
- **In a room**: the last room you were in on your node, the verb *enter*.

The status bar repeats the place in short, and a click on it opens the same
tab: **Room** followed by the name of the room and
of the node, when you are in one. Earlier versions of EMStudio called these
ways of working *Standalone*, *Sidecar* and *Hub*.

See also
--------

- :doc:`/how-to/files/open-save-recent`, to open and save files.
- :doc:`/how-to/rooms/sign-in`, :doc:`/how-to/rooms/create-a-room`,
  :doc:`/how-to/rooms/bring-a-file-into-a-room` and
  :doc:`/how-to/rooms/enter-and-share-a-room`, for the rooms.
- :doc:`/how-to/files/pin-a-version`, to freeze a version of a project that the
  Catalog can cite.
