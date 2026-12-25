.. _how-to-space-measure-on-a-model:

Read measures on a model
========================

*A height, a plane or a length read with a few clicks on a document's 3D model.*

A survey is a document like a photograph or a report: what you read on it is a
reading of that document. When the **Viewer & card** shows a document whose file
is a 3D model, its bar offers the tools that read a measure on the model: a
height, the height where an arch springs, the plane a layer rests on, a length.
Each reading becomes an **extractor** of the document, with its place on the
model and the value it read, exactly as a region traced on an image does (see
:doc:`/how-to/sources/trace-regions-on-images`). The extractor can then inform a
property of a unit.

The tools work on **one** document's model. The tools that draw proxies on the
models of a whole epoch are in the toolbar of the **Space** (see
:ref:`space-sidebar-toolbar`).

Before you start
----------------

- Open a study and switch to the **Sources** workspace.
- The model must be the document's own: its file, a resource linked to it, or a
  representation model of the document. The Viewer draws it in a scene you can
  orbit; the tools appear in the bar of the scene.
- The values are read in the frame of the model's data, Z up and in metres: on a
  survey placed at its real heights, a height is the real height.

The tools
---------

The bar of the scene shows the **Tracing tools** as a row of icons; the tooltip
of each says its name and what it reads.

.. list-table::
   :header-rows: 1
   :widths: 30 30 40

   * - Tool
     - Clicks
     - What it reads
   * - **Height of a point** (⌖)
     - one click on the model
     - the height of that point
   * - **Impost height** (⊤)
     - one click where the arch or the vault springs
     - the height of the impost
   * - **Bedding plane (3 points)** (◿)
     - three clicks on the surface
     - the plane through them: its height, its dip and the direction it dips
       towards
   * - **Bedding plane (a face)** (▱)
     - one click on a face
     - the plane of that face, with the same values
   * - **Line** (╱)
     - two clicks
     - the length between them
   * - **Polyline** (〰)
     - clicks, then a double click or :kbd:`Enter`
     - the length of the path
   * - **Alignment** (⟷)
     - two or more clicks, then a double click or :kbd:`Enter`
     - the line in plan, its azimuth, length and slope (see
       :doc:`alignment`)

A dip is the angle from the horizontal; a direction is measured in degrees,
clockwise from the north of the frame (+Y of the data). A level plane has no
direction, and the value says so.

Read a measure
--------------

#. In the **Outliner**, under **Documents**, select the document of the model.
   The **Viewer & card** shows its scene. The pin (📌) in the Viewer's bar keeps
   it on this document while you select other nodes.
#. In the bar of the scene, click the tool. It lights up, and the line beside
   the tools says the tool, how many clicks it has and how many it needs.
#. Click on the model. A tool with a fixed number of clicks writes the reading at
   the last one; **Polyline** and **Alignment** wait for a double click or
   :kbd:`Enter`.
#. The extractor is written, selected and shown in the **Inspector**; the **Log**
   and a notice say its name and the value read, for example **Extractor D.01.12
   from the document: height 492.130 m**. The notice offers to undo it; it is one
   step of ``Edit ▸ Undo``.

The tool stays active for the next reading. Click it again, or press
:kbd:`Esc`, to put it down: :kbd:`Esc` also forgets the clicks of a reading not
yet finished.

A click that falls on nothing says **No surface under the pointer: click on the
model**. Three points on one line make no plane: **The three points are on one
line: no plane**.

Read for a reading already declared
-----------------------------------

A reading can exist before its place: an extraction made from the **Inspector**
of a unit, which says what is read but not yet where. On the document, the
section **Extractions from this document** lists it; **Read** opens the document
on it, ready. The next measure you take becomes the place of that reading and
its value, instead of a new extractor.

What you get
------------

One **extractor** of the document for each reading, named as the document's
extractors are and signed with your identity when you have set one. It keeps:

- its **place**: a point, a line or a path on the model, drawn as a mark in the
  scene with the value beside it;
- **what it read**: the value, in metres for a height or a length; for a plane
  also its dip and its direction;
- the reading in words as its result, the line the **Inspector** and the marks
  show.

An extraction that informs nothing yet offers **Interpretation**, which asks
**What are you extracting?**: choose the property of a unit, or create one, and
the extractor becomes its source.

Tools of the community packages
-------------------------------

A community package declared by the study can bring tools of its own, for its
types of extraction and its sets of points: they follow the Viewer's tools in a
group of their own, **Tools of the community packages**. Their tooltip says the
tool, its package, what it lays on the model and how many clicks it takes. A set
of points is placed point by point, guided: the bar names the point the next
click places, and after three points shows where the others are expected.

The library of the package writes what these tools place, so they need EMStudio
desktop. In the browser, when the study is read from the node, they are shown
greyed out with the reason.

See also
--------

- :doc:`alignment`, the line of a wall read on a model, also from the Space.
- :doc:`/how-to/sources/trace-regions-on-images`, the same readings on an image.
- :doc:`/reference/windows`, for the **Viewer & card**.
- :ref:`reference-inspector`, for the sections of a document and of an extractor.
