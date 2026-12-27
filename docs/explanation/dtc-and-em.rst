.. _explanation-dtc-and-em:

DTC and EM, two planes
======================

*The life of a digital file and the interpretation of what it shows: two records that meet without mixing.*

A photograph of a wall answers two different questions. One is about the
photograph: who took it, when, with which camera, what was computed from it,
under which licence it may be used. The other is about the wall: which unit it
is, what lies above and below it, to which epoch it belongs, what it is
interpreted to be. EMStudio keeps the two answers on two planes.

- The **DTC**, the *digital transformation chain*, records the life of the
  digital file: where it was born, through which steps it passed, which files it
  produced, who holds the rights.
- The **Extended Matrix** records the interpretation of what the file shows: the
  stratigraphic units, their relations and epochs, the properties read from the
  documents, the reconstructions.

The DTC plane: the life of a file
---------------------------------

Every file of a study comes from somewhere. A photographic survey produces
photographs; an alignment of the photographs produces a point cloud; a mesh is
computed from the cloud; a lighter version of the mesh is made for the web. Each
of these is an act, and the DTC records it in three kinds of statement.

- **An origin**: a file born here, in the field or in the laboratory, or taken
  from an archive with its address.
- **A step**: a process that made files from other files, with its kind, its
  software and its parameters. A step points back at its inputs, so the chain
  can be read from any file to its beginning.
- **Rights and author**: the licence of the file, an embargo when the bytes must
  wait, and the person who made it.

In EMStudio the chain is written where the files are, by *stamping* them in the
**Files** window of the **Archive** workspace. A stamp is a small file kept next
to the file it describes, so it travels with it, and it stays as it was
issued: a correction is a new stamp. A **Graph** window in **DTC** mode
draws the chains of the study. In the **Archive** workspace the Graph window
shows only that mode, and its header calls it **Transformation chain (DTC)**
(see :doc:`/how-to/sources/declare-provenance`).

A file that goes up to the bucket of a room enters with its chain too. The
deposit asks for the **Source of the files (DTC)**: the **Kind of act**, the
date it was **Made on**, the address it was **Retrieved from** when it was
downloaded. What you declare there becomes the first statement of the file's
chain, so nothing reaches the store of a room without its record. The files the
study cites go to the room in the same way, each with its record, from the window
**Where the files are** (see :doc:`/how-to/archive/where-the-files-are`).

The EM plane: the interpretation
--------------------------------

The Extended Matrix is the plane of reasoning about the past. A stratigraphic
unit is not a file: it is an interpretation, supported by documents. A document
is read by an extractor, the extractor gives a value to a property, the property
qualifies a unit, and the unit takes its place in the sequence. This is the
*paradata* of the interpretation: the path from the evidence to the statement,
recorded so that another scholar can follow it and disagree.

Where the planes meet
---------------------

The two planes touch at the documents. A document of the study, for example
*D.14, photographs of the north wall*, belongs to the Extended Matrix: units cite
it and extractors read it. Its files belong to the DTC: each one has its chain
and its rights. In the **DTC** mode of a Graph window, the lowest lane,
**Used in the record**, shows exactly this junction: the units and documents that
cite the end of each chain.

Keeping the planes apart has practical consequences.

- **A new version of a model leaves the interpretation unchanged.** A lighter
  mesh is a new step of the DTC; the unit it shows is the same unit.
- **A new interpretation leaves the files unchanged.** Reassigning a wall to
  another epoch changes the Extended Matrix; the photographs and their chain stay
  as they were.
- **Each plane answers its own question.** *Where does this file come from?* is
  answered by the chain. *Why do we say this wall is Roman?* is answered by the
  paradata.

The attributor and the author
-----------------------------

On both planes, a statement is an act signed by whoever makes it. The person who
writes down the rights of a photograph is the **attributor**; the person who took
it is the **author**, who may be absent, a colleague of another project, or
unknown. EMStudio records the two separately, with the date of the attribution.
The record can say *attributed by X on this day* without claiming that X took the
photograph.

The same distinction serves the drafts written with an AI. A paragraph proposed
by a model carries the model as its author and enters the story only when a
person verifies it; both contributions are recorded (see
:doc:`narrative-as-graph`).

Rights that hold
----------------

The licence and the embargo declared for a file are applied, not only noted.
When a StratiGraph node serves the bytes of a room, an embargo still running
keeps the file for those who work on the study, and the licence travels with
every download. The rule is the same whichever window or program asks for the
file.
