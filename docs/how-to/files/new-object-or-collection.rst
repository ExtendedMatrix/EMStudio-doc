.. _how-to-files-new-object-or-collection:

Start an object or a collection
===============================

*Start a file for a movable thing, or for several, and reshape the graphs of a file as the study goes on.*

A site is one graph. A block, a statue or a find studied on its own is an
**object**: a file with one graph of kind element, whose study is the main study
of the file. A **collection** keeps several movable things in one file: the study
of the collection, and one graph for each piece, each piece a sub-study of the
collection. Why EMStudio arranges them so is explained in
:doc:`/explanation/one-file-many-studies`.

Start an object
---------------

#. Choose ``File ▸ New project ▸ New object…``.
#. In the dialog **New object**, write the **Name** of the thing (EMStudio
   proposes *Object*) and click **Create**.

EMStudio opens a new file with one graph, named as you wrote, which holds the
principal unit of the thing and its study, the main study of the file. The Log
says **New object** followed by the name.

Start a collection
------------------

#. Choose ``File ▸ New project ▸ New collection…``.
#. In the dialog **New collection**, write the **Name** of the collection
   (EMStudio proposes *Collection*) and click **Create**.

EMStudio opens a new file that holds the study of the collection in its shelf
and a first graph, **Piece 1**, the sub-study of the first piece. The Log says
**New collection** followed by the name.

Add a piece
~~~~~~~~~~~

#. Open the **Study** window. Under **Studies of this file** it lists the main
   study and, for each graph, the study it carries.
#. Click **+ piece**.
#. Write the **Name** of the piece (EMStudio proposes the next number, for
   example *Piece 2*) and click **Add**.

The new graph opens in front. The message **New piece** names it and offers
**Undo**. The button **+ piece** is there in a collection, and in a file whose
graphs include an element.

A new object or a new collection has no place on the disk yet: save it to give
it one (see :doc:`open-save-recent`). To keep it in an EM project folder, save it
in the folder ``EM`` of the project (see :doc:`project-folder`).

Move units between the graphs of a file
---------------------------------------

The parts of a study are not always clear from the start: a group of units may
turn out to be a thing with a history of its own, or two graphs may turn out to
describe one sequence. Three gestures reshape the file.

**Move to another graph…** and **Extract to a parallel graph…** act on the
selected units. Select them in the Matrix, in the Graph or in the Outliner, then
open the menu of the selection: right-click on the canvas, or **⋯** on a row of
the Outliner.

* **Move to another graph…** takes the selection into another graph of the
  file, chosen in **Into the graph**. It is offered when the file holds more than
  one graph.
* **Extract to a parallel graph…** makes a new graph from the selection. Write
  its **Name** and, under **The graph is**, say what it records, for example an
  **element**, or leave it **(not said)**.

**Gather with…** brings another graph of the file into this one. Find it in the
menu **⋯** of the graph's row in the Outliner, and choose the graph to bring in
under **Gather into this graph**. When the gathered graph carried a study of its
own, that study stays in this graph as a specific study, a part of the main one;
the **Study** window lists it under the graph.

Each dialog first says what the gesture will do: which nodes pass to the other
graph, which are reached from both parts and go to the shelf with the same
identity, which edges are cut and become links between the graphs. Read it, then
click **Move**, **Extract** or **Gather**. The identities of the nodes do not
change, and the frame of a graph (its own node and its position) does not move.

The message that follows says how many nodes moved and how many edges became
links, and offers **Undo**: one step puts everything back. The file now has
unsaved changes; save it to keep the new arrangement.

To let the graphs of the file use the same epochs, select the epochs and choose
**Share with the other graphs…** in the same menu: a shared epoch goes to the
shelf with the same identity for all the graphs you tick.

Where the gestures are refused
------------------------------

The gestures between graphs act on the graphs of one ``.em.json``:

* a graph with no file yet is refused, with the message that asks you to save it
  first;
* in a room the gestures are not available yet, and EMStudio says why: a link
  between two graphs has no operation of its own in a room. Make the change on
  the file, then bring the file into a room (see
  :doc:`/how-to/rooms/bring-a-file-into-a-room`).

What you get
------------

A file whose graphs follow the things you study: one object, the pieces of a
collection, or the parts of a monument, each with its own study and its own
history, tied to the main study of the file.

See also
--------

* :doc:`/explanation/one-file-many-studies`, the main study, the sub-studies and
  the parallel graphs.
* :doc:`open-save-recent`, the notice that EMStudio gives when a file holds
  several studies.
* :doc:`project-folder`, the folders of an EM project.
* :doc:`/reference/emjson`, how the graphs of a file are written.
