.. _explanation-one-file-many-studies:

Object, collection, sub-studies
===============================

*One file, one main study: the graphs it holds, the sub-studies they carry, and the things that move between sites.*

An ``em.json`` usually holds one graph: the stratigraphy of a site, with its
units, epochs, documents and models. A site is one graph. Some studies need
more than one, because what they study is made of parts that have a history of
their own: a block reused in a later wall, a statue moved from the place where
it was carved, the pieces of a collection kept in a museum. EMStudio lets one
file hold several graphs and says how they belong together.

The main study and its sub-studies
----------------------------------

The file is the **main study**: the monument, the excavation, the collection.
Its study lives once, in the shelf of the file, and every graph of the file can
refer to it. A graph may also carry a **sub-study** of its own, for example the
study of one block or of one piece, tied to the main study as a part of it. The
sub-study is a study in its own right, and the main study records that it
includes it.

In the **Study setup** workspace, the **Study** window lists the **Studies of
this file**: the main study, and for each graph the sub-study it carries, its
epochs (shared or local) and where its thing has been placed. A click on a
graph opens it.

What a graph is
---------------

Each graph of the file says, in its own section, what kind of thing it
records: for example an **element**, a movable thing studied on its own (a
block, a statue, a find), or a **site**. The kind belongs to the graph, never to
one of its nodes, and the **Multigraph** panel shows it beside the name of the
graph. The kind may also stay unsaid.

Two kinds of file follow from this. An **object** is a file of kind element:
one graph, with the principal unit of the thing, and its study is the main
study of the file. A **collection** is a file for several movable things: the
study of the collection in the shelf, one graph for each piece, and each piece
a sub-study of the collection. ``File ▸ New project ▸ New object…`` and
``File ▸ New project ▸ New collection…`` start them; the how-to page *Start an
object or a collection* describes the steps.

An element in a site
--------------------

A block that was carved in one epoch and reused in another has two histories:
its own, from the quarry to its reuse, and the history of the wall that holds
it. EMStudio keeps the two apart and ties them. In the graph of the site the
block is **one** unit, a **Special Find** or a **Repositioned Special Find**,
joined to the
root of the block's own graph by an equivalence. Its proxy in the space of the
site is the model of the element, the same resource, with the placement it has
in the site. **Relocate in a site…** makes this tie, and **Open the element**
goes from the unit in the site to the graph of the element.

The element may also be described in another ``em.json``. The graph then keeps
a reference to it, and when that file is not open EMStudio says so: it shows the
copy it can read, or says that the element is missing.

Parallel graphs and the gestures between them
---------------------------------------------

The graphs of one file are **parallel**: each has its own nodes and its own
epochs, and they share what they have in common through the shelf. An epoch
can stay local to its graph, seen by the others through the horizons, or be
shared with the other graphs with **Share with the other graphs…**, which puts
it in the shelf with the same identity for all.

The parts of a study are not always clear from the start. A group of units may
turn out to be a thing with its own history, or two graphs may turn out to
describe one sequence. Three gestures reshape the file without losing anything:

- **Move to another graph…** takes the selected units, with what hangs on them,
  into another graph of the file;
- **Extract to a parallel graph…** makes a new graph from them, and asks what
  kind of graph it is;
- **Gather with…** brings another graph into this one. When the gathered graph
  carried a sub-study, that study stays in the receiving graph as a **specific
  study**: a part of the main one, tied to what it studied.

Each gesture first says what it will do: which nodes pass, which stay in both
parts and go to the shelf with the same identity, which relations are cut and
become links between the graphs. The identities of the nodes never change, so
the documents, the stamps and the narrative keep pointing at the same things.
The frame of a graph (its own node and its position on the Earth) does not
move. One **Undo** puts everything back.

These gestures act on the graphs of one saved file. In a room they are refused
for now, and EMStudio says why: a link between two graphs has no change of its
own on the wire yet. The gesture is made on the file, and the file is then
brought into a room (see :doc:`open-enter-create`).

A file that holds several studies
---------------------------------

Because the graphs of a file are different studies, EMStudio says so when it
opens a file with more than one: **This file contains … studies: you will find
them in the Multigraph panel**, with a button that opens the panel. One graph
opens in front; the others are a click away, in the **Multigraph** panel and in
the **Outliner**. Nothing is hidden,
and nothing is merged without a gesture of yours.

How the graphs and the sub-studies are written in the file is described in
:doc:`/reference/emjson`.
The steps to start an object or a collection, and to move units between the
graphs of a file, are in :doc:`/how-to/files/new-object-or-collection`.
