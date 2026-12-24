.. _how-to-space-georeference-a-study:

Georeference a study
====================

*Give each graph of the study its coordinate system.*

A georeference says where the scene of a graph lies on the Earth: in which
**coordinate system** its metres are written, and where the origin of the scene
falls in that system (the **shift**). In EMStudio the georeference belongs to each
graph, never to the file: an em.json can hold graphs in different systems, and
each keeps its own. Templu Mare's graph *Temple*, for example, is written in
Stereo 70 (EPSG:3844), the Romanian national grid.

Every object with a place in the Space — a model, a tileset, a proxy — inherits
the georeference of its graph, as it inherits the author or the licence. You set
it once on the graph; a model that was surveyed in another system receives a
system of its own (see :ref:`how-to-space-georeference-own-system` below).

Before you start
----------------

- Open the study. The georeference is written into the graph that is active.
- The search of a system by its name, the name shown under the code and the
  datum operations come from PROJ, the database of coordinate systems, through
  EMStudio's local service (the bridge). Without the bridge the card says **The
  bridge does not answer: PROJ is not reachable (the fields still write)**: the
  code and the numbers can still be written by hand.
- If the survey came with a ``SHIFT.txt``, as EM Tools and 3D Survey Collection
  write it, you can read it instead of typing (see :ref:`how-to-space-georeference-shift-txt`).

Set the graph's system
----------------------

.. image:: /_static/screens/dialogs/georeferencing.png
   :alt: The Georeferencing card of the graph Temple: coordinate system, shifts, north, the datum operation and the exceptions.

#. Choose ``File ▸ Georeferencing…``. The same card opens from the **⌖** button
   in the bar of the **3D scene**, from **Georeferencing…** at the foot of the
   scene's **Visibility ▾** menu, and from **Open in the Georeferencing card** in
   the Inspector. It closes with **✕**, with :kbd:`Esc` or with a click outside
   it.
#. The card **Georeferencing** opens on the active graph and recalls its rule:
   **The georeference belongs to each graph, not to the file.** When the file
   holds more than one graph, the list **The 2 graphs of this file, each with its
   own system** shows each graph with its code and shift: click the graph you
   want to set.
#. A graph with no georeference reads **Not georeferenced**. Press **Georeference
   this graph**: the graph receives its georeference node, with the shift at zero,
   grid north, and no system yet.
#. In **Coordinate system**, write the code (``3844`` or ``EPSG:3844``) and press
   :kbd:`Enter`, or write words of its name (``Stereo 70``) and choose the system
   in the list that appears. Spaces and punctuation do not count in the search;
   deprecated codes come last and are marked **deprecated**. Under the field
   EMStudio writes the name of the system as PROJ knows it. An empty field means
   that the graph is not georeferenced: EMStudio never assumes a system nobody
   declared.
#. Write **Shift X** and **Shift Y**: the position of the scene's origin in the
   system, in metres. **Shift Z** stays at 0 and cannot be edited: by convention
   the heights are in the models themselves.
#. If the scene is turned with respect to the north, write the **Azimuth (°)**
   and choose in **North** whether it is measured from the **grid north** of the
   system or from the **true north**.
#. Leave the datum operation to EMStudio unless you know it. It is the recipe
   that converts between two different models of the Earth; without it the gap
   can reach a few metres. It waits closed under **Advanced — datum operation**,
   and opens by itself as **Datum operation (two models of the Earth)** when two
   models of the Earth meet: when the graph already declares an operation, or
   when one of its models stands on another datum. The list gives each operation
   PROJ knows, with its accuracy and its area. The best one for the site is
   preselected and proposed with **Use this**; nothing is written until you
   choose. When a declared operation does not cover the site, the card says so
   and names the one PROJ would propose, and changes nothing by itself.

Every change is one step of ``Edit ▸ Undo``, a line in the **Log** on the
georeference node, and the Space is drawn again. The models are never rewritten:
only the transformation that carries them into the graph's system changes.

The same card can be reached from the graph itself. In the **Paradata graph**,
drag the handle of the graph's own node onto the empty canvas: the menu that
opens offers **Geographic position**. When the graph has no georeference yet,
EMStudio creates it in the graph's paradata, as one step of undo; then the
graph's **Inspector** opens on its **Georeferencing** section.

.. _how-to-space-georeference-no-shift:

When the shift is missing
-------------------------

A survey often comes with real coordinates, millions of metres from the origin
of its system. Without a shift, the origin of the scene stays at the origin of
the system, thousands of kilometres from the site, and a tileset that stands on
the Earth cannot be placed there. EMStudio then draws it at a local centre, for
the view only: upright and steady, but not where it stands, and without the
territory.

- The chip of the tileset at the foot of the scene ends with **no shift · local
  centre**.
- When the graph declares no system either, the **Log** says it once, with what
  to do.
- When the graph declares a system, the line of the tileset's **Position** in
  the **Inspector** names the tileset and the system, and says the same.

Write **Shift X** and **Shift Y** in the card: the site's coordinates in the
graph's system, rounded. The files are not changed; once the shift is there,
the Space places the tileset on the site.

.. TODO screenshot space/no-shift-chip.png: the chip of a tileset at the foot of the 3D scene ending with no shift · local centre

Give every graph the same georeference
--------------------------------------

When the graphs of one file belong to the same site, set one of them, then press
**Apply to every graph of the file…** under its fields. A summary lists the
other graphs with their georeference **Now** and **After**, and what will
happen to each: **georeferenced**, **updated**, **will be overwritten** (a graph
that stands in another system) or **already the same**. Press **Apply** to copy
the system, the shift, the azimuth and the datum operation into each graph. Shift
Z is not copied. One undo takes back the change in all the graphs.

.. _how-to-space-georeference-own-system:

Give one model a system of its own
----------------------------------

A model surveyed in another system, or with another shift, keeps its own
coordinates and receives a system of its own; the Space then converts it into the
graph's.

#. Select the model in the **3D scene** (:kbd:`Alt`-click on the mesh) or in the
   **Outliner**.
#. In the **Inspector**, section **Position**, the row **System** reads **from
   the graph «Temple»**. Press **Make own…** and confirm with **Make own**. The
   model starts from the graph's values, so nothing moves yet.
#. In the same section, change the **Coordinate system** or the
   shift. A line says what the Space now does with the model: **in the graph's
   system**, **in the graph's system, its own shift**, **reprojected from
   EPSG:32635** (for example), or **local, not georeferenced**.
#. **Back to the graph's** removes the model's own system: from then on the
   model follows every change of the graph again.

A tileset does the same: its coordinate system and shift are the fields of its
file, under the line **The file: …** of **Position**. A proxy and an extractor anchored in 3D always follow
their graph, and their section says why. A GIS layer stands in the system of its
own file, which is changed in its GIS panel.

The objects with a system of their own are the exceptions. The card lists only
them, under **Exceptions**, with their number and the number of all the models,
a search by name, and **show all** for the full list (each model **as the graph**
or **its own system…**); a click on a name selects the object and opens its
**Position** in the Inspector. In the **Outliner** they carry the mark ⌖,
and the option **Only objects with their own georeference** in the Outliner's
☰ menu shows only them.

.. _how-to-space-georeference-shift-txt:

Read a SHIFT.txt
----------------

Select the graph's own node (or open the **Study** window): its **Georeferencing**
section, under the site position, offers **Import shift.txt…** and **Export
shift.txt**. Importing a ``SHIFT.txt`` writes its code and its three shifts into
the graph's georeference, as one step of undo. When the code read is deprecated,
or reaches the world system only approximately, EMStudio proposes **Convert to
EPSG:…**, the replacement that PROJ gives; you can also leave the code as it is.
Exporting writes the same single line for EM Tools and 3D Survey Collection.

What you get
------------

The georeference is saved with the graph, in its em.json, and EM Tools reads it
from there. In the **3D scene**:

- the tooltip of **⌖** gives the graph's system, for example **Georeferencing —
  EPSG:3844, and the models**;
- the round button **🌐**, in the column under the gizmo, turns the territory
  on and off: the site on its ground, with a basemap and the terrain (see
  :ref:`space-globe-territory`);
- tilesets and models with a system of their own are converted into the graph's
  system.

.. _space-globe-territory:

The globe and the territory
---------------------------

The **territory** is the ground of the site: the globe, a basemap and the
terrain, placed by the graph's georeference. It is off when a study opens, and
no tile is asked until you turn it on.

- **One click on 🌐** turns the territory on; one more turns it off. When it is
  on, the button is in the colour of the accent. While the territory loads, a
  ring turns around the button and a click does nothing: wait until it lights.
- When the territory is on, under 🌐 appear the views **Globe**, **Plan** and
  **Site**, as the round buttons **G**, **P** and **S**, the one in use in the
  colour of the accent; their whole names are in the tooltips. A view is pressed
  when the camera has arrived there. When the gizmo is switched off, the column
  goes with it and the three views are in the scene's ``⋯``. ``⋯ ▸ Go to the
  site`` brings the camera back to the site.
- When the graph has no georeference, the button is faded and its click opens
  **Georeferencing…**, with a line that says why: the globe places the site on
  the Earth by the graph's site position, its system and its shift.
- The territory is also a row of **Visibility ▾**, **Territory**, with its
  opacity. The row and the button are one switch: turning one changes the
  other. A **right click on 🌐** opens **Visibility ▾** with the **Territory**
  row lit.
- When the territory is on, the scene's bar has a button of its own,
  **🌐 Territory ▾**, beside **Visibility ▾** (in a narrow window only
  **🌐 ▾**). It opens the territory's panel. The panel has five sections; a
  click on a title opens or closes its section, and the panel remembers which
  sections are open, for each study:

  - **Where the site stands: coordinates, north, scale, height**: the system
    (EPSG), the latitude and longitude of the site, the angle of the scene's
    north, the scale, and how the height of the shift is applied (automatic,
    added to the models, or already in them);
  - **The ground under the site**: **Clip the terrain under the site**, with
    its margin in metres (1 m unless you change it). The terrain is cut on the
    models' outline in plan, read once from a tileset's coarsest tiles (on the
    models' box while it cannot be read), and the pit this leaves around a
    survey lower than the terrain is closed by an earth-coloured wall and
    floor: the background never shows between a model and the terrain;
  - **Layers: basemaps, terrain, your rasters (GeoTIFF)**: each layer shown or
    hidden, with its opacity and its place in the order (the first is drawn
    underneath); a GeoTIFF is added by its path;
  - **Extract an area, to work without the network**: the tiles around the
    site are downloaded into the ``geo`` folder of the study;
  - **Globe minimum, cache and budget**: what is already on your computer, and
    how much the globe can ask for.

  A click outside the panel, or **Esc**, closes it.
- No menu and no panel goes past the edge of the window. When one is taller
  than the window, it stays under its button and you scroll inside it.
- The tooltip of 🌐 has two lines: what its click does, then the graph's system
  and shift.

The other round buttons of the column do what their tooltips say: the
magnifier zooms and the hand pans when you drag them, the frame frames the
whole scene, the last one switches between perspective and orthographic. None of
them opens a menu.

The tiles of the map and of the globe are kept on your computer (see
:doc:`/reference/file-locations`).

See also
--------

- :ref:`reference-inspector`, section *Georeferencing*, for the rows of each object.
- :doc:`/how-to/bring-in/porta-dentro`, for a GIS layer that declares no system.
- :doc:`load-models-and-tilesets`, for the models placed in the georeferenced scene.
