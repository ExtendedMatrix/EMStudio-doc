.. _how-to-space-place-objects:

Place objects in the scene
==========================

*Move, rotate and scale objects in the Space.*

A model or a proxy sometimes lands in the wrong place: a reconstruction made in a
local frame, a proxy modelled apart from the survey. In the **3D scene** you put
it where it belongs with the gestures of Blender — :kbd:`G` to move, :kbd:`R` to
rotate, :kbd:`S` to scale — or by typing the numbers. The file of the model is
never touched: EMStudio writes the position, the rotation and the scale in the
graph, as the **transform** of the node, the same field EM Tools reads in
Blender.

The numbers are those of the data, in Blender's frame: Z up, positions in metres,
rotations in degrees.

Before you start
----------------

- Open the **Space** workspace on the epoch where the object is drawn.
- A tileset keeps its position in its own ``tileset.json``: it is placed by its
  georeference, not by hand (see :doc:`georeference-a-study`).

Move, rotate or scale with the keys
-----------------------------------

#. Select the object in the scene: a click selects the proxy under the pointer,
   :kbd:`Alt`-click selects the model (the mesh). :kbd:`Shift`-click adds to the
   selection. You can also click its row in the **Outliner**.
#. Keep the pointer over the scene and press :kbd:`G` (move), :kbd:`R` (rotate)
   or :kbd:`S` (scale). The object follows the pointer.
#. To work along one axis, press :kbd:`X`, :kbd:`Y` or :kbd:`Z`; with
   :kbd:`Shift` and the axis, the move stays in the plane without that axis;
   the same key twice uses the object's own axes. You can also type a number,
   for example :kbd:`G` :kbd:`Z` ``0.5`` to raise the object by half a metre.
#. Hold :kbd:`Ctrl` while moving to rest the object on the face under the
   pointer: its lowest point touches the surface. While rotating or scaling,
   :kbd:`Ctrl` gives steps of 5° and of 0.1.
#. Press :kbd:`Enter` or click to confirm; press :kbd:`Esc` or right-click to put
   the object back.

An object turns and scales about the centre of its own box; several objects about
the middle point of their boxes. One gesture is one step of ``Edit ▸ Undo``, and
the **Log** records **Transform of … written**.

Type the numbers
----------------

#. Select the object.
#. In the **Inspector**, open the section **Transform**, or press :kbd:`N` in the
   scene to open the sidebar on its right, tab **Item**: the two show the same
   numbers.
#. Change **Position**, **Rotation** or **Scale** and press :kbd:`Enter`. The
   **Quaternion (W X Y Z)** and the **Pivot (m)**, the point the object turns
   about, are shown for reading.
#. **Reset** puts the object back where its file puts it.

With several objects selected, a value changed in the tab **Item** moves them
all by the same amount. A line under the numbers says where they are written: the
model's own transform, applied over its file, or the transform of the proxy's
shape, applied over its file.

Use the 3D cursor
-----------------

The 3D cursor is a point of the scene you choose: new shapes are added there, and
an object can be brought to it.

- With the tool **3D cursor** of the toolbar (:kbd:`T`), a click on a surface
  lays the cursor there; with any tool, :kbd:`Shift` + right click does the same.
- :kbd:`Shift+C` puts it on the middle of what is drawn, and frames the view on
  it.
- The tab **View** of the sidebar shows its position and rotation under
  **3D cursor**, and **To the centre of the scene** brings it back to the centre.

The section **Snap** of the same tab sets how :kbd:`Ctrl` rests an object on a
face, with **Align to the normal** to turn it with the surface.

.. _how-to-space-place-a-model:

Place a model that is still a document
--------------------------------------

A 3D model brought in as a file of a document is not yet a model of the scene.
To place it, open the document (or its resource) in the **Inspector** and press
**Place in the Space**, or drag that button, or the model's thumbnail, onto the
**3D scene**. The Space shows the model with a bar over the scene, **Place
«name»**, and four steps: **1 · Scale**, **2 · Level**, **3 · Position** and
**4 · Epoch**. Nothing is written until you press **Place**: **Skip** passes to
the next step, and **Cancel** leaves without writing anything.

#. **Scale.** Press **Two points on the model**, click two points whose true
   distance you know, type it in **true distance (m)** and press **Apply**. Or
   type a **factor** and press **Apply**. When you do not know the scale of the
   model, press **Scale not known**.
#. **Level.** Press **Three points on a horizontal plane** and click three
   points of a floor or of a level course: their plane becomes horizontal. Skip
   the step to keep the model as it is.
#. **Position.** Move and turn the model with :kbd:`G`, :kbd:`R` and :kbd:`S`,
   or type ``x``, ``y``, ``z`` and the turn ``rz°`` and press **Apply**. With
   **Pairs model → scene**, click a point on the model, then the same point in
   the scene, or type its coordinates and press **Use these coordinates**: three
   pairs or more place the model, and the bar gives their residual.
#. **Epoch.** EMStudio proposes the epoch that covers the date of the shots, or
   of the acquisition. **Confirm** it, choose another epoch, or **— no epoch
   —**.
#. Press **Place**. The model becomes a representation model of its epoch, in
   one step of ``Edit ▸ Undo``: **«name» placed in the Space: a representation
   model**.

Declare only what you know
^^^^^^^^^^^^^^^^^^^^^^^^^^

A placement made by hand writes only what you declared. The head of the bar,
and then the **Inspector** of the placed model, say what is known of its scale:

- **scale measured**, when you gave it by two points or by a factor;
- **placed on control points**, when three pairs or more placed the model;
- **not to scale**, when you pressed **Scale not known**: you said that the
  scale is arbitrary;
- **scale not declared**, when you skipped the step: nobody said what the scale
  is, and the model is not read as metric.

The levelling, the orientation and the position given by hand are never written
as measured: they stay not known. In the **Inspector**, the four components of
the placement are shown one by one, for example **Scale: not known**,
**Levelling: not known**, and the model says **placed**, **not placed** or
**to be placed**. A model is **placed** when one placement has its four
components measured, by control points or by a sensor; placed is not
georeferenced (see :doc:`georeference-a-study`). **Control points…**, in the
same section, opens the desk of the ground control points.

Place a model again
^^^^^^^^^^^^^^^^^^^

#. Select the placed model and press **Place again** in its **Inspector**.
#. Go through the same steps, and press **Place again** at the foot of the bar.

The new placement starts from what you declare now. The scale of the earlier
placement is not carried over: if you skip the scale again, the Inspector says
**scale not declared**, because the scale of the new placement is not known.
The earlier placements are kept under **Earlier placements**, each with **Go
back to this one**, which writes a new placement equal to that one; the others
stay in the history. **Back to a document** removes the representation model
and the placements written by hand; the document, the file, and the placements
made by control points or from StratiField stay.

The identity card of the model says what is known of its placement too, and a
correction of the card can withdraw a placement that measured nothing: see
:doc:`fill-in-the-identity-card-of-a-model`.

.. _space-sidebar-toolbar:

The sidebar and the toolbar
---------------------------

The scene has two regions of its own, as Blender's 3D view.

The **toolbar**, on the left edge of the scene, is a column of icons; :kbd:`T`
shows and hides it. At the top the tools of the Space: **Select** (a click
selects an object, a drag on the empty or :kbd:`B` a box) and **3D cursor** (a
click on a surface lays the cursor there). Then come the five tools that draw a
proxy or read a line on the models, each with a page of its own:

- **Wall from plan** (▥), a wall from the corners of its plan and points on its
  head (:doc:`wall-from-plan`);
- **From elevation** (◫), a proxy from the outline of the face you see and a
  depth (:doc:`from-elevation`);
- **Seven-point box** (⬚), the horizontal box of EM Tools' Proxy Box, from seven
  guided points (:doc:`seven-point-box`);
- **Annotate surface** (⬠), an areal cut out of a model inside a contour
  (:doc:`annotate-surface`);
- **Alignment** (⟷), the line of a wall in plan, an extractor of its own
  (:doc:`alignment`).

The tools that read a height, a plane or a length on one document's model are in
the bar of the **Viewer & card** (see :doc:`measure-on-a-model`).

Under a separator come the tools of the extensions, for example the three
tracing tools of the geophysics package; the tooltip says the tool's name and
its extension, and a tool that cannot be used here is greyed out with the reason
(**No slice of Geofisica is shown in this Space: show its stack in «Visibility
▾»**). The active tool is lit; :kbd:`Esc` goes back to **Select**.

The **sidebar**, on the right, opens and closes with :kbd:`N` or with the small
arrow on the edge of the scene. Its vertical tabs, on its right edge, each show
a set of panels:

- **Item** — the object selected: its position, rotation and scale;
- **Tool** — the active tool and its options (a trace's points, **Finish the
  trace**, **Stop tracing**);
- **View** — the view and the lens, the **3D cursor**, the **Level of detail**,
  the **Snap**;
- one tab for each extension that brings panels, named as the extension (or as
  its panels say): **Geofisica** holds the panel **Geophysical stack**.

The tab you choose is remembered for each workspace. In a narrow window, or on a
telephone, the sidebar opens over the scene instead of narrowing it.

In the tab **View**, the first line names the view and its projection, for
example **Top · Orthographic** or **User · Perspective**, and the line under it
the lens. The buttons **Front (1)**, **Right (3)** and **Top (7)** align the
view, and the last one switches between **Perspective** and **Orthographic**, as
:kbd:`5` does over the scene. **Smooth surfaces** draws the tilesets and the
models with a smooth shading, one normal per point instead of one per triangle:
a way of drawing only, the files do not change. It is off by default, and this
computer remembers it for every Space window.

.. figure:: /_static/screens/space/sidebar-extension.png
   :alt: The Space with the toolbar on the left of the scene (Select, 3D cursor, a separator, the three tracing tools of Geofisica) and the sidebar on the right, open on the vertical tab Geofisica with the panel Geophysical stack.

   The toolbar on the left; the sidebar on the right, on the tab of an extension.

.. TODO screenshot space/sidebar-extension.png: to redo — the toolbar with Select, 3D cursor, the five tools Wall from plan, From elevation, Seven-point box, Annotate surface, Alignment, then the separator and the three tracing tools of Geofisica; the sidebar open on the tab Geofisica (alt text to update)

.. figure:: /_static/screens/space/sidebar-tool.png
   :alt: The sidebar on the tab Tool while Linear anomaly on a slice is active: the tool's name and its extension, how to trace, No point placed yet, Finish the trace and Stop tracing.

   The tab **Tool** with a tool of an extension active.

From a script, ``em.app.space.sidebar`` lists the tabs (``tabs``) and opens one
(``open("Geofisica")``), and ``em.app.space.tools`` lists the tools and
activates one (``activate("geofisica.trace.point")``).

Lock an object where it is
--------------------------

In the **Outliner**, right-click an object's row and choose **Lock position**
(on several rows selected, it locks them all). A locked object does not answer
to :kbd:`G`, :kbd:`R` or :kbd:`S`, and the scene says why; its row shows a small
padlock beside the name. The lock is a preference of yours, kept on this
computer; **Unlock position**, in the same menu, frees it.

Shape a proxy from a base shape
-------------------------------

When a unit has no proxy yet, you can sketch one in the scene.

#. Lay the 3D cursor where the unit is.
#. Press :kbd:`Shift+A` with the pointer over the scene (the same menu is behind
   **+ Shape**) and choose a shape among the **Base shapes**. It appears at the cursor as a
   **Sketch**: a shape not yet given to a unit, saved with the file.
#. Place it with :kbd:`G`, :kbd:`R` and :kbd:`S`.
#. Right-click it and choose **Associate with a unit…** to give it to a unit of
   the epoch, or **Create a unit from this shape**. Another way: select the
   sketch, :kbd:`⌘`-click (:kbd:`Ctrl`-click on Windows and Linux) the unit in the
   graph, and press :kbd:`Ctrl+P`.

The sketch becomes the unit's proxy, written as a file beside the em.json (or
sent to the room), and its transform enters the graph with it.

The tools of the toolbar make sketches too, with the points they were drawn
from: a wall, a solid from an elevation, a seven-point box, an areal. They are
associated with a unit in the same way (see :doc:`wall-from-plan`).

.. _how-to-space-proxy-files:

Proxies drawn in EMStudio
-------------------------

EMStudio is the master of the graph: the proxies you draw here and those Blender
sends live in the same file, and EM Tools reads both.

- The file of a proxy is written in ``proxies/<code>/<unit>.glb`` beside the
  em.json, where ``<code>`` is the graph's code, for example
  ``proxies/BSL/USM487.glb``. A graph without a code writes in ``proxies/``
  itself. EM Tools follows the same rule, so a proxy drawn here and one sent
  from Blender sit side by side.
- A character that a file name cannot hold (``/ \ : * ? " < > |``) becomes
  ``_`` in the name of the file, and in the name of the unit as you type it.
- In the **Inspector** of a unit, the section **Proxy** names its file and says
  whether it was **made here** or **written by EM Tools**. **Delete the proxy**,
  there or in the proxy's menu in the scene (right click), asks first; the unit
  stays, and the file stays in ``proxies/`` until you remove it yourself.

How EM Tools sends its proxies, and what changes when the graph's code changes,
is in :doc:`/how-to/extensions/live-sync-with-em-tools`; the choice between
EMStudio as master and a mirror of Blender's graph is **Blender's graph** in
:doc:`/reference/settings`.

What you get
------------

The object stands where you put it in every window that shows it, and the em.json
keeps its transform: EM Tools places it in the same spot in Blender. The file of
the model is unchanged, so the same file can be placed differently by another
study.

See also
--------

- :doc:`/reference/shortcuts`, section *In the Space*, for every key of the scene.
- :ref:`reference-inspector`, for the section *Transform* of an object.
- :doc:`load-models-and-tilesets`, to bring the models in first.
- :doc:`fill-in-the-identity-card-of-a-model`, for what is known of a model and
  of its placement.
- :doc:`wall-from-plan`, :doc:`from-elevation`, :doc:`seven-point-box`,
  :doc:`annotate-surface` and :doc:`alignment`, the tools of the toolbar.
- :doc:`measure-on-a-model`, the measures read in the Viewer.
- :doc:`/how-to/extensions/live-sync-with-em-tools`, to place the models in Blender instead.
