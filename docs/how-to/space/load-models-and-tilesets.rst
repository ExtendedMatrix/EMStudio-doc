.. _how-to-space-load-models-and-tilesets:

Load models and tilesets
========================

*Bring 3D models and tilesets into the Space.*

The **3D scene** of the Space shows, for the epoch you choose, the
**representation models** (RM) of that epoch and the **proxies** of the units
alive in it. A model enters the scene when the graph knows it as the
representation of a place in an epoch and knows where it stands; a file that is only on the disk is not
yet in the Space. This page shows how a model or a tileset becomes part of an
epoch, how a tileset folder becomes a single ``.3tz`` package, and how to choose
what the scene loads.

A **tileset** (Cesium 3D Tiles) is a model cut into tiles at several levels of
detail, loaded as the camera comes closer. EMStudio reads it in three forms: a
``.3tz`` package (one file, read piece by piece, never downloaded whole), a
folder with ``tileset.json`` at its root, and the form RealityScan writes (a
``.json`` beside a folder of the same name).

A **Gaussian splat** is a model too — one file, a streamed scene or a tileset
of splats — with a rule of its own for the clicks: see
:ref:`how-to-space-gaussian-splats`.

Before you start
----------------

- Open the study and the **Space** workspace. The graph needs its epochs: the
  scene is drawn epoch by epoch.
- Keep the files in the study's folder, or in a folder the **Files** window of
  the **Archive** workspace can reach: the graph then records where each file is.
- Georeference the graph first if the models carry real coordinates (see
  :doc:`georeference-a-study`).

Bring a model into an epoch
---------------------------

#. In the bar of the **3D scene**, choose the epoch the model represents, for
   example **II A.D.** in Templu Mare. With many epochs, or with phases, the bar
   shows a menu instead of the buttons, with ← and → for the previous and the
   next epoch.
#. Press **+** in the bar, or drag the file from the **Files** window onto the
   scene. Both open **Bring in…** with the epoch shown already proposed.
#. In the window, leave the role **RM — represents the place in an epoch**, check
   the epoch under **Which epoch does it represent?**, and fill **When were the
   models acquired?** and **When was this document made?**. The whole window is
   described in :doc:`/how-to/bring-in/porta-dentro`.
#. Press **Bring in**.

A model can also arrive from Blender, when EMStudio works live with EM Tools (see
:doc:`/how-to/extensions/live-sync-with-em-tools`).

A model brought in as a file of a document, with no epoch to represent, is
placed afterwards with **Place in the Space** (see
:ref:`how-to-space-place-a-model`). A survey that needs its frame, its stamp and
its identity card at the entrance comes in through **Bring an asset in** (see
:doc:`bring-an-asset-in`). Who made a model, how, and what is known of
its placement are written on its identity card (see
:doc:`fill-in-the-identity-card-of-a-model`).

Bring a tileset in
------------------

#. Drag the tileset (a ``.3tz``, a ``.zip``, or the folder) onto the **3D scene**
   or onto the **Viewer & card**.

   .. tab-set::
      :sync-group: platform

      .. tab-item:: Desktop
         :sync: desktop

         Drag it from the **Files** window, or from the system's file manager:
         in both cases EMStudio knows where the file is, and the graph will
         record its path.

      .. tab-item:: Web
         :sync: web

         Drag it from the **Files** window, so that the graph records where the
         file is. A file dragged from your computer into the browser carries no
         path: the resource will name the file only, and the preview says so.

#. EMStudio recognises the form and shows a preview where you dropped it,
   **Preview · TempluMare.3tz** for example, with what it found: **A tileset
   package**, **A tileset folder (tileset.json at its root)**, or **The
   RealityScan form**, and the position read from the tileset's root (a latitude
   and a longitude, or **a local frame, not placed on the Earth**). A preview is
   not in the graph: when its position does not fit the study, it is **Centred
   for viewing only**, and the files are not changed.
#. A folder that is not a package yet shows **Prepare the package (.3tz)** in the
   preview's bar, and waits for it. Press it and confirm: EMStudio writes the
   ``.3tz`` beside the folder, never inside it and never over another file, and
   only reads the original. A folder dragged from your computer into the browser
   cannot be prepared, because its path is not known: drag it from the **Files**
   window.
#. For a package, **Bring in…** opens by itself, with the preview as one of its
   rows; for a folder just prepared, press **Bring in…** in the preview's
   bar. Choose the document, the epoch the tileset represents, its role and its
   date, then press **Bring in**. The same button opens the window again
   after a cancel.

The preview closes and the tileset is drawn as a model of its epoch, in its own
frame, and loads the level of detail chosen on the preview.

Pack a tileset folder into a .3tz
---------------------------------

A ``.3tz`` keeps the whole tileset in one file, which travels and is read more
easily than a folder of thousands of tiles.

#. In the **Archive** workspace, open in the **Files** window the tileset's
   folder, the one that holds ``tileset.json``.
#. In the section **A tileset packed as .3tz**, press **Pack this tileset into a
   .3tz**.

   .. tab-set::
      :sync-group: platform

      .. tab-item:: Desktop
         :sync: desktop

         The archive is written beside the folder, with the folder's name, by
         EMStudio's bridge on your computer.

      .. tab-item:: Web
         :sync: web

         The archive is written beside the folder by the service that serves the
         **Files** window. A tileset of your own computer is packed in the
         desktop application: the web reads a ``.3tz``.

The RealityScan export (``X.json`` beside the folder ``X``) is packed from here
too — open the folder ``X``, or the folder that holds the pair — and no study
needs to be open: the ``.3tz`` and its stamp are written beside the files, and no
graph is touched.

The package is written in the canonical profile: the same folder always gives the
same bytes, those 3D Survey Collection writes. If the folder is stamped, the
archive is born stamped as derived from it and appears in the chain of its
provenance; otherwise the section suggests stamping the folder first.

.. _how-to-space-ktx2:

KTX2 compressed textures
^^^^^^^^^^^^^^^^^^^^^^^^

Beside the button, **KTX2 compressed textures** is ticked by default, with the
largest side of a texture: **up to 4096 px (coarser tiles 2048)** or **up to
2048 px**. The pictures of the tiles become KTX2 textures (Basis Universal, with
their mipmaps): the graphics card keeps them compressed, from 4 to 8 times less
video memory than the same picture decoded, and nothing is left to decode when
they arrive. The pictures larger than the side are reduced, the smaller ones keep
their size; the tree, the geometry and the other files are those of the folder.

With KTX2 the archive is another content and has a name of its own,
``X_ktx2_4096.3tz`` or ``X_ktx2_2048.3tz`` beside the folder, while ``X.3tz``
stays the package with the pictures as they are. Its stamp says that the
textures were converted, to which sides and by which encoder. The conversion
needs **gltfpack** (``Settings… ▸ Third-party tools``) and takes minutes on a
large tileset: it runs in the **Queue**, tile by tile. The choice is remembered
on this computer and is the same for **Prepare the package (.3tz)** in the Space
and for the packing in the **Assets** view. Untick it to pack the pictures as
they are.

The Space reads KTX2 textures on the desktop and in every browser, with the
Basis transcoder that comes with EMStudio (nothing is downloaded from the
network). Each texture enters the graphics card at the size the scene draws, its
larger mipmaps left out.

See what the scene holds
------------------------

.. image:: /_static/screens/workspaces/space-tileset.jpg
   :alt: The Space workspace with the tileset Survey_2015_egm2008 chosen in the Outliner and drawn in the 3D scene with the proxies over it; the chip Tileset · auto at the foot of the scene and the Inspector of the model on the right.

- The line above the scene sums up the epoch shown: its name, how many of its
  units have a proxy and how many models it has, for example **64 of 108 units in
  this epoch have a 3D proxy · 87 models**. The units without a proxy are those with no shape yet. A click on the line opens the epoch in every
  **Outliner**, where the epoch's **Models**, **Proxies**, **RMDoc** and **RMSF**
  are listed, and **Without proxy** gathers the units that have no shape yet.
- Only when something does not load, the line adds a warning in red, for
  example **⚠ 2 models do not load**, with **why**: it names the models (their
  file is missing, refused or could not be read) and offers **Show in the
  Outliner**, where the row of each one says which.
- **Visibility ▾** switches the categories of the scene on and off: **RM models**,
  **Tilesets**, **RMDoc**, **RMSF**, **Proxies**, **Sketches**, **3D extractors**
  and **Territory / GIS**, each with how many there are in the epoch. The button
  says how many categories are off.
- ``⋯ ▸ Frame the scene again`` brings the camera back on what is drawn.
- Double-click a point of a model or of a proxy: the camera flies towards it,
  and the point becomes the centre of rotation. Nothing is selected. Each
  double click brings the camera closer, to about a third of the distance, never
  nearer than seventy centimetres. A click on the scene, the wheel or a key stops
  the flight where it is. Framing the selection (:kbd:`.` or :kbd:`F`, **Frame**
  in the menu of a row of the **Outliner**, or a double click on that row) flies
  in the same way, and so does going to a unit from the Matrix; **Home**, which
  frames everything, still jumps. When the system asks to reduce motion, the
  camera does not fly: it is there at once, and the scene fades in.
- When nothing is drawn, a line under **The scene is empty** says why: a category
  switched off, a model hidden from the Outliner, a file missing, units without a
  proxy, a tileset whose root has not arrived.

Smooth the surfaces
-------------------

A tileset or a model made of large triangles shows its facets in the light.
EMStudio can draw it smooth without touching the file.

#. Press :kbd:`N` over the **3D scene** to open its sidebar, and choose the
   **View** tab.
#. In the **View** section, tick **Smooth surfaces**.

Each point of the tilesets and of the models then takes one direction of the
light, the mean of the faces around it, instead of one for each triangle. It is
a way of drawing only: the files do not change. The choice is off unless you
turn it on, applies to every Space, and is remembered on this computer; while it
is on, it costs a little memory for each point (12 bytes).

Hide the labels from afar
-------------------------

Seen from far away, a scene full of labels hides what it labels. In the
scene's **Overlays**, section **Decorators (on the units' labels)**, the option
**Hide when far** is on unless you switch it off. Moving away, the mark of a
reading and its label fade out when their object fills less than a tenth of the
Space on the screen, and come back as you get closer; the labels of the proxies
and of the models do the same, when they are on. The selected one stays.
**All** and **None** of the section leave this option as it is.

.. _how-to-space-compact-view:

When the 3D view is small
-------------------------

A 3D view takes the form of the room it has, as the regions of Blender hide
what does not fit. This holds for every 3D view: the Space, the scene beside
the Narrative, a Space made smaller.

- **Small** (narrower than 520 pixels or lower than 360): only the navigation
  gizmo, smaller, stays on the scene, with two round buttons in the top left
  corner. **ⓘ** opens the state of the scene: the view, the epoch, its units
  with a proxy and its models, what does not load and why, the tileset, the
  statistics, the hardware profile, and in the Narrative what the scene
  follows. **⋯** brings back the buttons of the view: the toolbar, the column
  under the gizmo, the overlays, the side tabs, the legend. The labels of the
  proxies are off, so as not to cover the scene: **Labels of the proxies** in
  **ⓘ** turns them on. In the Narrative, **Follow the text** stays beside the
  two buttons.
- **Medium** (up to 820 × 520): one line, the summary of the epoch, after **ⓘ**.
- **Large**: everything as described above.

When something does not load, **ⓘ** carries a red dot: open it to read why.
The statistics (triangles, vertices, objects, draw calls) are shown only when
you turn them on: ``Overlays ▸ Statistics``.

.. image:: /_static/screens/space/compact-view.png
   :alt: The 3D scene beside the Narrative, small: the gizmo, the buttons ⓘ and ⋯ and Follow the text; ⓘ open on This 3D view with the view, the epoch II A.D., its units with a 3D proxy and its models, the statistics off and the hardware profile.

Choose what the scene loads
---------------------------

A model can have several versions, made for different uses. The line above
the scene shows the hardware profile the scene loads for, as a word after the
view: **desktop ▾**, **web ▾** or **mobile ▾**; its tooltip says why. A click
opens **The versions the scene loads**: **Robust desktop — the realtime versions**, **Web — the webXR
versions (ATON, Heriverse)**, **Mobile — the mobile webXR versions (phones,
headsets)**, and **As the machine says**, which goes back to the profile read
from the machine.

.. tab-set::
   :sync-group: platform

   .. tab-item:: Desktop
      :sync: desktop

      On a computer with a graphics card the profile is read as **desktop**: the
      scene loads the realtime versions.

   .. tab-item:: Web
      :sync: web

      In a browser the profile is read as **web**: the scene loads the versions
      made for the web, and a phone or a headset is read as **mobile**.

A tileset shows a chip in the scene, **Tileset · auto** followed by its levels
and its memory. A click opens its controls in the **Inspector**, section
**In the Space**, one quality command: **Automatic** lets the detail follow
the camera, within the memory
ceiling; **Manual** keeps the level until you ask, with **More detail here**
(then a click on a zone of the model) and **Less detail**. When the tiles'
memory is full, the tileset does not load and drop tiles in turn: its detail
goes down until the view fits, and comes back with calm when there is room; its
line in the **Inspector** says **detail lowered to fit the memory** with the
error before and after. The memory ceilings, the hardware profile and the cache
of the tiles are in ``Settings… ▸ Viewers``.

The pictures of a tileset are decoded and reduced away from the interface, in
the background, and sent to the graphics card a little at a time: the graph, the
menus and the scene keep moving while a tileset loads. Their size at the entry
(1024, 2048 or 4096 px) is set by the tiles' memory ceiling, and the tileset's
line in the **Inspector** says it: **textures enter at 2048 px (set by the
memory ceiling, 1.00 GB)**, then **decoded away from the interface**. A higher
ceiling in ``Settings… ▸ Viewers`` lets sharper textures in.

For a survey of several gigabytes, the Space can also be drawn in a thread of
its own, and the frame rate tells you which thread is drawing: see
:doc:`keep-a-large-scene-fluid`.

What you get
------------

The model or the tileset is a representation model of its epoch, published by its
document, and the Space draws it whenever that epoch is shown. Its file is cited
by the graph: relative to the em.json when it is beside it, or by its address
when it stays in a bucket or in a room. A packed tileset sits in the graph as the
other form of its folder.

See also
--------

- :doc:`/how-to/bring-in/porta-dentro`, for the window that brings files in.
- :doc:`bring-an-asset-in`, for a model that enters with its frame and its stamp.
- :doc:`containers-and-epochs`, for a survey made of many models.
- :doc:`place-objects`, to move a model in the scene, or to place it again.
- :doc:`fill-in-the-identity-card-of-a-model`, for the identity card of a model.
- :doc:`keep-a-large-scene-fluid`, for a heavy survey.
- :doc:`/reference/settings`, section *Viewers*, for the limits of the 3D viewer.
- :doc:`/reference/desktop-and-web`, for the other differences between the two versions.
