.. _how-to-stratigraphy-add-and-connect-units:

Add and connect units
=====================

*Add every kind of node the Matrix allows, connect it to what is already there,
and remove what is wrong.*

:doc:`/tutorial/first-study` adds one unit with :kbd:`⇧A` and draws one relation
with the handle. This page goes through the whole of the **Add** menu, the
relations the Extended Matrix allows or refuses, the connections already drawn,
the relations that would close a cycle in time, and deletion. The examples use Templu Mare, in the **Stratigraphy** workspace.

Before you start
----------------

Open a study and keep a **Graph** window in **Matrix** mode on screen. Every
gesture below is one step of ``Edit ▸ Undo`` (:kbd:`⌘Z` on the Mac,
:kbd:`Ctrl+Z` on Windows and Linux).

Open the Add menu
-----------------

The **Add** menu is one menu with four ways in:

- :kbd:`⇧A` (:kbd:`Shift+A`) with the pointer on the canvas: the menu opens
  where the pointer is;
- a right click on the empty canvas, or on the body of an open group;
- **Add ▾** in the header of the Matrix: the new node is born in the middle of
  the view;
- a long press, on a touch screen.

The line under the title says where the new node will be born, for example
**Context: Matrix** followed by the name of the epoch under the pointer. Type in
the search field (**Search a type… (e.g. rsf, extractor)**) to narrow the list,
move with the arrow keys and press :kbd:`Enter` to choose; :kbd:`Esc` closes the
menu. Holding the pointer on an entry shows the definition the datamodel gives of
that type.

Add a unit on its own
---------------------

#. Click the empty canvas, so that nothing is selected.
#. Place the pointer in the band of the epoch the unit belongs to, for example
   **II A.D.**, and press :kbd:`⇧A`.
#. Choose a type from one of the families of the menu:

   **Stratigraphy**
      **US (or SU)**, **USV/n**, **USV/s**, **USD**, **TSU**, **US-** (the
      negative unit: a cut, an erosion surface), **USNt** (the neutral void: a
      window, a door, a niche), **stratigraphic event node** and **continuity
      node**.
   **Special finds**
      **Special Find**, **Virtual Special Find** and **Repositioned Special
      Find**.
   **Series**
      **US series**, **USVn series**, **USVs series**, **USD series** and **VSF
      series**.
   **Groups**
      **Activity Node Group**, **Paradata Node Group**, **Time Branch Node
      Group** and **Location Node Group** (see
      :doc:`groups-and-folding`).
   **Context**
      **Author (human)**, **AI Author**, **Link**, **License** and **Embargo**.

The unit appears under the pointer, in that epoch, with a name EMStudio gives it.
Write its name and its description
in the **Inspector** and press :kbd:`Enter`. Types you chose recently are listed
at the top, under **Recently used**.

The name of a unit also becomes the name of its files, such as its proxy, so
EMStudio keeps it fit for a file while you write it in the **Inspector**, and
again whenever a study is loaded or saved. Spaces inside a name stay, as in
``Muro di cinta``. A space at the start or at the end of a name is a typo, and
it is taken away. Each of the characters ``/ \ : * ? " < > |``, which a file
name cannot hold, becomes ``_``: ``30395/30389`` becomes ``30395_30389``. Every
change is written as a line in the **Log**. When the cleaned name already
belongs to another unit, the name stays as it is and the Log says so. When a
study holds ``SU004`` and also ``SU004`` followed by a space, the second goes
into the first on loading or saving, and its relations pass to it.

The menu also shows families that belong to other projections of the graph: in
the Matrix, **HDT-O** and **DTC** are marked **not in this context**. They are
offered in **Liquid Graph** mode and in **DTC** mode. **New epoch…**, at the foot of the
menu, adds a band to the Matrix (see :doc:`check-the-chronology`).

Add a node linked to a selected one
-----------------------------------

#. Click a unit, for example **SU004**.
#. Press :kbd:`⇧A` with the pointer where the new node should go.
#. Under **Linked to SU004** the menu offers what can be born already connected
   to it. Each entry reads as a phrase: **US (or SU) later than SU004** and **US
   (or SU) earlier than SU004** for the next unit of the sequence, then the
   paradata that the datamodel lets hang from a unit, such as a **Property**.
   The phrase says the relation, which is one of time; the Matrix draws the
   later unit above the earlier one, as Harris does, so the new unit appears
   above or below SU004.
#. **Context of SU004** gathers the author, the licence, the embargo and the
   link of the unit in one row. **Link to an existing one…** connects SU004 to a
   node that is already in the graph (see below).

In the Matrix the **Paradata** family (**Property**, **Extractor**,
**Combiner**, **Document**) is added only linked to a unit: with nothing
selected the menu says **Select a unit to add paradata in Matrix.** A right click
on a node offers the same linked entries on their own, as **Add linked ▸**.

Give a property its term
------------------------

A property is named with a term of the qualia vocabulary. As soon as a
**Property** is born, linked to SU004 for example, the dialog **Property — pick
a vocabulary term** opens beside it.

.. image:: /_static/screens/dialogs/pick-vocabulary-term.png
   :alt: The dialog of the properties opened on USD005: the search field, the heading Expected for USD with Existence marked expected at the top, then the physical and material qualia, and the box under the list.

#. Read the list: the terms are grouped by category and subcategory. Hold the
   pointer on a term, and the box under the list says why the term exists, an
   example, its type of value, its units and its CIDOC mapping, as far as the
   vocabulary records them.
#. Type in the search field to narrow the list.
#. Click a term: the property takes its name and its type, and the message
   names it.

The vocabulary expects some terms on some types of unit. When the property
hangs from such a unit, these terms come first, under the heading **Expected
for** followed by the type of the unit, for example **Expected for USD**, and
each is marked **expected**. On a USD, a USV/n, a Virtual Special Find and their
series, the expected term is **Existence**. The tooltip of the heading says what
it means: the vocabulary expects this property on a unit of this type, so say it
explicitly; nothing is refused if you do not. A search keeps an expected term at
the top when it matches.

Connect two nodes with the handle
---------------------------------

#. Hold the pointer on a node: a small **handle** appears on it.
#. Drag the handle upwards onto a node that lies above, or downwards onto a node
   that lies below, and release.

What happens on release depends on what the datamodel allows between the two
types, in that direction:

- when one relation is allowed, it is drawn at once, and a message names it, for
  example **SU005 — Is after → SU004**;
- when several are allowed, a small menu titled with the two names (**SU005 →
  SU004**) lists them, each with its line style: **Is after**, **Cuts**,
  **Fills**, **Overlies**, **Abuts** and **Changed from** between two units.
  Choose one, or **Cancel**;
- when none is allowed, nothing is drawn and the message says why, for example
  **⊘ SU010 cannot sit above SU004: no EM relation in that direction**;
- when the relation already exists, the message says so and nothing is added.

**Is after** is the relation of time of the Matrix, and it reads as its name:
*SU005 is after SU004*. Its arrow points down, from the later unit, above, to
the earlier one, below.

The relations that have no direction, **Bonded to**, **Equals** and **Has same
time**, join two units side by side. Drag the handle sideways, keeping it level,
onto the other unit: the menu then lists every relation the datamodel allows
between the two, these included.

A property released on a document is joined to it through a new extractor, as
the paradata chain of the Extended Matrix requires.

Release the handle on the empty canvas to open a menu titled **↑ Above SU004** or
**↓ Below SU004**. Its **New** part creates a node already connected in that
direction; its **Link to an existing node** part lists the nodes of the graph
that can sit there, grouped as **Documents**, **Units**, **Properties**,
**Extractors** and **Combiners**. The first six of each group are shown; type in
the search field (**Search a node or type a kind…**) to reach the others.

When a relation would close a cycle
-----------------------------------

Time in the Matrix runs one way: no chain of relations can bring a unit after
itself. EMStudio therefore refuses every gesture that would close a cycle in
time, before anything is written. It reads the relations that order two units
in time, **Is after**, **Cuts**, **Overlies**, **Fills**, **Abuts** and their
inverses, and the relations that make two units contemporary, **Has same
time**, **Bonded to** and **Equals**. **Changed from** orders nothing in time,
and the relations with an epoch stay outside the check, since an epoch is a
band of the Matrix.

.. image:: /_static/screens/dialogs/cycle-refused.png
   :alt: The refusal of a relation: SU019 cannot come after SU020, because SU020 already comes after SU019, with the buttons Show the road and Turn it round.

- While you drag the handle, a node that could receive only relations closing a
  cycle shows **⊘** and the words **would close a cycle**, before you release.
- Released on a node where some relations would close a cycle and others would
  not, the handle offers only the others, and the message says why the first
  ones are missing.
- **Link to an existing one…**, and the **Link to an existing node** part of the
  menu that opens on the empty canvas, do not list the nodes that the relation
  would bring into a cycle.

The message of a refusal names the two units and the reason, and it stays in
the **Log**:

- **SU050 cannot come after SU020: SU020 already comes after SU050**, when the
  relation asked would put a unit after one that already comes after it. When
  the chain passes through other units, the message adds its road, for example
  ``SU020 → SU019 → SU001 → SU050``, with its key: **→** means *comes after*,
  **=** means *contemporary with*;
- **SU050 cannot be contemporary with SU020: SU050 already comes after SU020**,
  when two units already ordered in time are declared of the same time;
- **SU050 cannot be in a relation of time with itself**, when the two ends of the
  relation are the same unit.

The message carries two buttons:

#. **Show the road** selects the units of the chain and frames them in the
   Matrix. When the view does not draw them, the units are selected all the same
   and the message says **The road is not drawn in this view: its units are
   selected**.
#. **Turn it round:** followed by the two units, for example **Turn it round:
   SU020 after SU050**, appears when a single relation contradicts the gesture.
   It takes that relation away and writes the one you asked, in one step of
   ``Edit ▸ Undo``, and the message says **Turned round: SU020 now comes after
   SU050**. When the relation taken away was of another type, for example
   **Overlies**, it is not turned: it goes, and the relation you asked takes its
   place.

The same check guards every other way of writing a relation: the recording sheet
(see :doc:`/how-to/sheets/fill-the-recording-sheet`), the repairs proposed by
the warnings, the copy of nodes into another graph, a script or a plugin (see
:doc:`/reference/api/em-python`). There a step that would close a cycle is taken
back whole, and the message says why.

What arrives from outside is never refused: a file you open, an import, the
operations of a room. A study that already holds a cycle opens with it, the
Matrix draws in red the relation that closes it, and the warnings of the study
lead to its relations (see :doc:`check-the-chronology`). In such a study you
keep working beside the cycle: a relation between two units already inside it
adds no new cycle and is written, and the message says **these two units are
already in a cycle**, with **Show the road**; one that would widen it, or close
another, is refused. The same fact said from its two ends, A after B and B before
A, is one fact and no cycle. ``Edit ▸ Undo`` and ``Edit ▸ Redo`` are never refused, so
an undo can bring back a cycle you had removed.

Read and change a connection
----------------------------

#. Click a line between two nodes. The **Inspector** shows the **Connector**: the
   name of the relation, **From** and **To** with the two nodes (a click on one
   goes to it), and **Delete connector**.
#. Select a node instead, and the **Connections** section of the Inspector lists
   all of its relations, grouped by type, with an arrow for the direction.

A relation is changed by deleting it and drawing the right one with the handle.
The relations that a GraphML file brought in as generic connections are listed
among the warnings of the study, in the **Warnings** sheet of the **Tabular**
window: there **pick the relation…** offers the relations the datamodel allows
between the two nodes, **as drawn** or **the other way round**, and writes the
one you choose in place of the generic connection.

Delete
------

- Select one or more nodes and press :kbd:`⌫` or :kbd:`Del` (:kbd:`Backspace`
  or :kbd:`Del` on Windows and Linux), or choose **Delete** from the menu of the
  right click. The message **Deleted SU010** carries an **Undo** button.
- Select a connector and press the same key, or press **Delete connector** in the
  Inspector. In the **Connections** section of a node, the **×** beside a
  relation (**Delete this connection**) removes it.
- An epoch and a phase are removed from the Inspector, with **Delete epoch** and
  **Delete phase**, or from the Chronology window (see
  :doc:`check-the-chronology`).

What you get
------------

Units, finds, series, paradata and context nodes placed in their epochs, each
connected by a relation the Extended Matrix allows, no new cycle in time, and
the wrong ones removed.

See also
--------

- :doc:`/reference/em-legend` for the shapes of the units and the lines of the
  relations.
- :doc:`/reference/inspector` for the fields of each node.
- :doc:`/reference/shortcuts` for every key of the canvas.
- :doc:`groups-and-folding` to gather the units into groups.
