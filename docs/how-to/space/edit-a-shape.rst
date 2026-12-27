.. _how-to-space-edit-a-shape:

Edit a drawn shape
==================

*Change a shape drawn in the Space — before or after it becomes a unit's proxy — in its edit mode.*

The shapes drawn with the tools of the Space — an areal
(:ref:`how-to-space-annotate-surface`), a wall from plan
(:ref:`how-to-space-wall-from-plan`), a solid from elevation
(:ref:`how-to-space-from-elevation`), a seven-point box
(:ref:`how-to-space-seven-point-box`) — keep the points they were made from.
A click on a shape with **Select** only selects it: no points and no gizmo
appear on it. To change its points you enter its **edit mode**, as in
Blender, and leave it when you are done.

Before you start
----------------

- Open the **Space** workspace on an epoch where the shape is drawn.
- The edit mode works on **one** shape at a time: select only that shape.

.. image:: /_static/screens/space/shape-edit.png
   :alt: An areal in its edit mode: the points of its contour on the model, a + on each side, and at the bottom of the view the bar Editing with the buttons Points, Triangles, Box, Lasso, All, Remove and Done.

Enter and leave the edit mode
-----------------------------

#. Select the shape with **Select**.
#. Enter its edit mode in one of these ways:

   - press :kbd:`Tab`;
   - double click the shape (by finger: a double tap);
   - press **Edit shape** in the **Item** tab;
   - for an areal just made, press **Edit «Areal.001»** in the bar, offered as
     soon as the contour closes.

#. A bar at the bottom of the view says *Editing «Areal.001» — Tab or Esc to
   leave*, and holds the gestures of the mode as buttons, so that everything can
   be done by finger too.
#. Leave the mode with :kbd:`Tab`, :kbd:`Esc`, or **Done** (in the bar, or in
   the **Item** tab, where the button **Edit shape** now reads **Done**).
   Choosing another item or another tool also ends it.

While the edit mode is on, :kbd:`G`, :kbd:`R`, :kbd:`S` and the gizmo do not
move the whole shape: only its points change. :kbd:`Enter` does nothing there,
so that it does not start another tool.

A wall, a solid from elevation and a box show their handles in the edit mode:
drag a point on the model, click a **+** on a side to insert one, click a point
and press :kbd:`X` to take it away (see the page of each tool). An areal has
more, described below.

The points of an areal
----------------------

An areal opens in **Points**, the first of the two buttons **Points** and
**Triangles** at the left of the bar.

- Drag a point of the contour on the model: it stays on the model's surface
  under the pointer.
- Click a **+** on a side to insert a point there (or drag it where the point
  goes).
- :kbd:`Shift`-click chooses several points; drag one of them and they all
  move, each one set back on the model.
- **Box** (:kbd:`B`) chooses the points inside a box you drag, **Lasso** those
  inside a free line; with :kbd:`Shift` they are added to those already chosen.
- **All** (:kbd:`A`) chooses every point, :kbd:`⌥A` (:kbd:`Alt+A`) none.
- **Remove** (:kbd:`X`) takes the chosen points away; three always stay.

The bar counts the points chosen. Each change cuts the areal again from the
model — on a tileset, from its finest tiles again — and is one step of
:kbd:`⌘Z` / :kbd:`Ctrl+Z`.

Separate part of an areal
-------------------------

#. Press **Triangles**: you now choose the areal's own triangles.
#. Choose the part to separate:

   - a click chooses one triangle, :kbd:`Shift` adds, :kbd:`⌘` / :kbd:`Ctrl`
     takes away;
   - a double click chooses the whole island of that triangle, and **Islands**
     (:kbd:`L`) takes in the whole islands of the triangles chosen;
   - **Box** (:kbd:`B`) and **Lasso** choose the triangles inside;
   - **All** (:kbd:`A`) and :kbd:`⌥A` (:kbd:`Alt+A`), as for the points.

#. Press **Separate** (:kbd:`P`).

The chosen triangles become an areal of their own, and the rest stays in the
first one: together they cover exactly the shape before, with no hole and no
overlap. The new part is **free** — no annotation, no unit, no document — and
the message says so: associate it with the unit it belongs to. The part that
stays keeps its annotation. Choose part of the triangles, not all of them.
Triangles are not deleted in the edit mode: separate them into a shape of their
own, then delete that.

Join areals
-----------

#. Select two areals or more (:kbd:`Shift`-click); select last the one whose
   name the joined areal keeps.
#. Press :kbd:`⌘J` (:kbd:`Ctrl+J`), or **Join (⌘J)** in the **Item** tab, which
   appears when every item selected is an areal.

The areals become one, under the name of the active one. Islands stay islands;
a place covered twice at the same depth is kept once, while the same footprint
a few centimetres in front of another is a different layer and both are kept.
When the areals differ, EMStudio asks before joining: which annotation the
joined shape carries (one of them, or **All of them, one after another**),
which document it comes from, and, when they are read as different units, of
which unit the joined shape will be. The units are offered as equals, and
**Cancel** leaves the areals as they are. When they agree, nothing is asked.

Areals on **different models** are not joined: an areal is cut out of one model
and extracted from its document, and a shape on two models could not say where
it comes from. The message suggests associating each with the same unit
(**Add as a part**), or refining the shape in Blender.

A separate or a join is one step of :kbd:`⌘Z` / :kbd:`Ctrl+Z`: the undo brings
back the areals as they were, under their own names.

An areal born of a separate or a join is still editable. Its triangles are kept
as they are, and its contours are its borders read off them; the bar says so.
Moving a point cuts every contour again from the model: a border that ran along
the triangles' edges and a hole inside an island are then not cut again, and
the areal goes back to its outer contours.

Edit a shape already associated with a unit
-------------------------------------------

An areal, a wall from plan, a solid from elevation or a box that is already a
unit's proxy can be edited in the same way. The drawing is rebuilt from what the
graph keeps — for an areal, the contour kept in the region of its extractor and
the model it was cut from; for a box, its seven point extractors; for a wall and a
solid, their points, how they were read and the measures of the unit — and you
edit it in the edit mode described above, Separate included for an areal. The unit, its extractor, its document and its notes stay the
same nodes.

#. Select the proxy alone in the view.
#. Press :kbd:`Tab`, double click the proxy, or press **Edit shape** in the
   **Item** tab.
#. The bar says *Editing the shape of «US1» — Tab: done · Esc: renounce*, and
   the **Inspector** repeats what will happen.
#. Change the points or the triangles.
#. To keep the change, press :kbd:`Tab` or **Done — replace the proxy**. To
   leave the proxy as it was, press :kbd:`Esc` or **Renounce (Esc)**.

On **Done**, EMStudio writes the new shape as a new glb beside the old one (no
file is overwritten), points the unit's proxy to it, and replaces the region
of the extractor with the new contours; for a wall, a solid and a box, the moved
points are written back into their extractors, and the measures the points give
are read again. The whole replacement is **one** step of
:kbd:`⌘Z` / :kbd:`Ctrl+Z`. While you edit, the undo stops at the start of the
edit: :kbd:`Esc` renounces it whole. Leaving in any other way than :kbd:`Esc`
(choosing another item, another tool) counts as **Done**.

Join works across proxies too: when the areals selected belong to different
units, EMStudio asks which unit the joined shape will be. That unit's proxy is
replaced; the other units lose their proxy as with **Delete the proxy**, and
their notes and extractors stay in the graph. A part separated during the edit
is born free, to associate.

A measure of the unit is changed on the unit
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In the edit mode of a wall or of a solid, a height, a thickness or a depth that is
a measure of the unit is shown and locked. Change it on the unit, then press
**Redo the shape** in the **Item** tab: the shape opens with the measures of
today (:ref:`how-to-space-unit-measures`).

A wall associated before its numbers were kept
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Earlier versions of EMStudio kept the points of a wall or of a solid, and not the
numbers that turn them into a body. When you open such a shape, the window **Edit
shape** names what is missing, a height, a thickness, a depth or the side the
face was seen from, and asks you to complete it. Each number you write is declared
by you. **Rebuild the shape** then opens it in the edit mode.

The contour is kept
~~~~~~~~~~~~~~~~~~~

Every association of an areal with a document now keeps its contour in the
graph, annotated or not, so that the areal can always be opened again. A shape of several islands keeps all its contours.

An areal associated with an earlier version of EMStudio may have no contour
in the graph. The **Item** tab
says *Associated before the contour was kept: the contour can be read off its
triangles*, and offers **Derive the contour from the shape** in place of **Edit
shape**. EMStudio asks before reading it; when you confirm with **Derive the
contour from the shape**, the border of the proxy's triangles becomes its
contour, you edit it as above, and **Done** keeps
it from then on.

When a shape cannot be opened
-----------------------------

When a proxy cannot be opened, the **Item** tab says why in place of the button
**Edit shape**:

- the unit has no proxy in the Space;
- the unit shows the proxy of another unit (an instance): edit it on that unit;
- the proxy is not a file (hulls or spheres), so there is no drawing to edit;
- the proxy was not drawn in EMStudio: no tool of the suite is in its paradata;
- the proxy is a **semantic shape**: it has no document, so neither its contour
  nor its model are in the graph;
- the proxy has no extractor of the whole, so the graph has no place to keep its
  contour;
- the model the areal was cut from is no longer in the graph;
- a wall or a solid has no points in the graph to be rebuilt from;
- a box lacks some of its seven points in the graph (it was drawn without
  annotating the points as extractors);
- the proxy is not loaded in the Space yet: show it first.

Only a drawn shape (areal, wall from plan, seven-point box, from elevation) has
an edit mode: :kbd:`Tab` on any other item says so.

What you get
------------

A drawn shape changed point by point, or split and joined triangle by triangle.
For a unit's proxy, the message says it plainly: *The proxy of US1 replaced*,
with the new file, the area and the number of contours in its region, and that
the unit, the extractor, the document and the notes are the same. When you
renounce, it says *Edit of US1 renounced: nothing was touched*; when nothing
changed, that nothing was written.

See also
--------

- :doc:`annotate-surface`, to draw an areal.
- :doc:`wall-from-plan`, :doc:`from-elevation` and :doc:`seven-point-box`, the
  other tools that draw a proxy.
- :ref:`how-to-space-proxy-files`, where the glb of a proxy is written.
