.. _reference-doors:

The start: What do you want to do?
==================================

*An intention first, then the windows: the screen that opens EMStudio.*

When EMStudio starts with nothing open, it shows the screen **What do you want
to do today?**. It asks what you came to do, not which window you need: each
answer is a **door**, and a door opens the study in the workspace and the facet
that suit that intention, with one first gesture ready. The graph is the same
whichever door you take; only the way into it changes.

The same screen comes back at any moment with ``File ▸ What do you want to
do?…``, with the button **Doors** at the left of the bar of the workspaces, and,
on an empty canvas, with the command **What do you want to do?…** under **No
graph yet**. :kbd:`Esc`, the **×** or a click outside the screen closes it and
leaves everything as it was.

The doors
---------

The seven doors are the same seven answers that the page *Find your path* of
extendedmatrix.org offers. Each card says the door, what it involves, and the
gesture it starts with.

.. list-table::
   :header-rows: 1
   :widths: 24 30 22 24

   * - Door
     - What it involves
     - Where it opens
     - First gesture
   * - **I document my excavation**
     - Matrix, recording sheets, StratiField
     - **Stratigraphy**, on the Matrix
     - **Create the first unit**
   * - **I reconstruct**
     - Matrix and 3D space, USV, sources
     - **Space**, on the Matrix
     - **Open the 3D space**
   * - **I work with sources**
     - documents, extractors, paradata
     - **Sources**, on the Graph
     - **Add a source**
   * - **I start from an HDT**
     - from the Collaborative Cloud or from a file
     - **Study setup**, on the HDT
     - **Choose the HDT**
   * - **I bring in data**
     - from an archive or a schema, with the mapper
     - **Stratigraphy**, on the Graph
     - **Choose the file**
   * - **I publish and tell**
     - Heriverse, Zenodo, the story
     - **Narrative**, on the Matrix
     - **Begin the story**
   * - **Inspect a graph**
     - see how a graph is made, with no guidance
     - the panel **Inspect**
     - —

The last door is for whoever already knows what to do: it opens the panel
described in :doc:`inspect` and asks nothing more. Every other door goes on to a
second screen, *What do you have already?*.

When a door is taken, a small card **First gesture** says the gesture and offers
**Do it**; its **×** closes it, and the same gesture stays in the menus. If no
graph is open, the door starts a new one. The message panel records which door
was taken and which gesture it proposed.

What do you have already?
-------------------------

The second screen lists the **Materials** a study can start from, each with what
it becomes in the study:

- **Written sources** (publications, archives): sources and extractors;
- **Drawings** (plans, sections, elevations): references in the space;
- **Photos** (historical or from the excavation): documents;
- **3D survey** (photogrammetry, laser, drone): 3DSC or tileset;
- **Tables and databases** (xlsx, csv, pyArchInit): the mapper;
- **Remote sensing** (lidar, satellite, orthophotos) and **GIS** (shapefile,
  geopackage): space and territory;
- **Existing EM graph** (em.json or GraphML): opened;
- **CAD** (dxf, dwg): references;
- **An HDT** (from the Collaborative Cloud or a file): the handle of the study.

Under **With a community profile** come the materials that belong to a
community: **Geophysics**, **Surface degradation** and **Diagnostic imaging**.
Each stays grey, with the words *needs the profile …*, until that community's
profile is installed (see `Other communities`_).

Tick what you have. On the right, **The first gesture will be** changes as you
tick: the door looks at the materials in its own order of priority, proposes the
gesture of the first one and, under it, the step after; **Then** says where the
door leads once the materials are in. **Start** takes the door with the ticks,
**Skip** takes it without them, and the arrow **←** goes back to the doors.

Other communities
-----------------

Under the doors, **Other communities (installed profiles)** shows one button for
each community profile installed in EMStudio, for example the profile of
geophysics (see :doc:`geofisica`). A click on a profile opens *What do you have
already?* on the door **I bring in data**, with that community's materials
already ticked. A project's or a partner's package is not a community, and does
not appear here.

The button **+ profile…** points to the curated repository of profiles. That
repository is not open yet: for now a profile is installed from
``Settings… ▸ Extensions`` (see :doc:`/how-to/extensions/install-packages-and-plugins`).

Recent studies and training paths
---------------------------------

On the right, **Recent** lists the last studies, each with the door it was born
from and when it was last opened. A click opens the study directly, in the
arrangement of its door, and skips the doors. A study opened in the browser from
a file of your computer appears in grey: the browser cannot reopen it from here.

Under the recent studies, **Training paths…** opens the window **Training
paths**: the paths already on this computer beside the catalogue of the
Extended Matrix training paths. A door that has a path of its own shows a second
link, **Training path for «…»**, with the name of the door. ``Help ▸ Open a
training path…`` reaches the same lessons from the menu.

Open a path…
------------

The page *Find your path* of extendedmatrix.org ends with a small file, a
**path file** with the extension ``.empath.json``: it holds the door chosen on
the site and the materials ticked there. **Open a path…** reads it, and so do
``File ▸ Open…`` and a drop of the file on the window. EMStudio then opens *What
do you have already?* on that door, with the ticks already set and a line that
says where they come from; the ticks can still be changed. Materials that this
version of EMStudio does not know are named and left out. A file that is not a
path file is refused with the reason.

Always open the last study
--------------------------

The box **Always open the last study**, at the foot of the doors, changes the
start: when it is ticked, EMStudio reopens the most recent study it can reopen,
in the arrangement of its door, instead of showing the doors. The choice is
remembered on this computer. ``File ▸ What do you want to do?…`` still shows
the doors whenever you want them.

What the study remembers
------------------------

A study remembers the door it was born from. The header of the ``.em.json``
keeps, under ``header.em_path``, the door, the materials of the starting
inventory (each *brought in* or *to bring*), the facets the study looks
through, where the choice came from (the screen or a path file) and its date.
It is a fact about the file, never a property of a node, and it is written in
every graph of the file (see :doc:`emjson`).

The frame **The study** of the Study window shows it: **born from** names the
door, with **Reopen as it was born** to find again its workspace, its facet and
its first gesture; **Starting inventory** lists the materials, marked when the
graph shows that they came in, and **+ add a material** adds one. A study made
before the doors says *born before the doors* and offers **Choose a door…**
(see :doc:`study-window`).

A study that already remembers its door keeps it: taking another door on it
changes the workspace and the first gesture, not the memory of its birth.
