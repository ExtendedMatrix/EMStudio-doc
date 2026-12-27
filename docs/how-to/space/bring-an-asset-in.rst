.. _how-to-space-bring-an-asset-in:

Bring an asset in
=================

*Bring a survey or a model into the study with its frame, its document and its
stamp, in one window.*

A 3D asset, such as the mesh of a survey or a tileset, is worth as much as what
is known of it. The window **Bring an asset in** asks for that knowledge while
you still have it at hand: in which frame the model stands, which document it
belongs to, who made it, and what should be done with it next. When you close the
window, the file has a stamp, the study has a document that cites it, and the two
are joined by the act that produced them.

The five steps, **1 · Choose**, **2 · Frame**, **3 · Document**, **4 · Stamp**
and **5 · And then**, can be visited in any order: click the name of a step, or
use **Next** and **Back**. The button **Bring in** is at the foot of every step
and becomes active as soon as nothing essential is missing. Until then, the line
beside it says what the window still needs.

Before you start
----------------

- Open the study that will receive the asset. The window needs a graph where it
  can write.
- Open the **Files** window of the **Archive** workspace, in the tab **Disk**,
  on the folder that holds the files.
- The files are read, stamped and placed by the bridge, EMStudio's service on
  your computer. The desktop application starts its own; the web page needs one
  running beside it.

Open the window
---------------

#. In the **Files** window, right-click the file and choose **Bring in…**. With
   several files chosen the entry is **Bring in the 3 files…**, and on a folder
   it is **Bring in the folder…**.

   .. tab-set::
      :sync-group: platform

      .. tab-item:: Desktop
         :sync: desktop

         You can also drag files from the system's file manager onto the
         **Files** window: they are copied into the folder it shows, and the
         window opens on them.

      .. tab-item:: Web
         :sync: web

         Choose files that the **Files** window already shows: the page knows
         where they are, and the graph can cite their path.

#. The objects of a ``.blend`` file come in one by one: right-click the
   ``.blend``, choose **Bring in objects: open as a folder**, then right-click
   an object and choose **Bring in as a master…**. Blender exports the object as
   a master file before it enters.

Choose what enters
------------------

.. figure:: /_static/screens/dialogs/bring-an-asset-in.png
   :alt: The window Bring an asset in on its first step: the five steps on top, the choice between one container and a document each, and the table of the files with their document, provenance, master and frame.

   The first step, with one row for each file.

#. When the files are several, say how they are grouped: **All in one container
   (one document)** for the pieces of one survey, or **A document each** for
   surveys that stand on their own.
#. Read the table. Each row is a file, with its **Document**, its
   **Provenance**, its **Master** and its **Frame**. Untick a file to leave it
   out. The menus of a row change that file only, and the choices of the other
   steps hold for all the rest.

Say in which frame the model stands
-----------------------------------

In **2 · Frame**, choose one of the three answers. The frame is written on the
master, and the versions made from it inherit it. The file itself is never
rewritten.

- **Already georeferenced**: the file is in the study's own frame, and the
  coordinate system and the shift of the study are written on its resource.
- **EPSG + shift**: the file was exported with its large coordinates reduced.
  Write the **EPSG** code and **Shift X**, **Shift Y** and **Shift Z**. The
  window fills them in from the file or from the georeference of the study when
  it can, and says which of the two they come from.
- **By points**: the model is in a frame of its own, and points measured on the
  site tell where it stands.

Place the model by points
^^^^^^^^^^^^^^^^^^^^^^^^^

#. Write the **CRS of the world points (EPSG)**.
#. Give the points in one of two ways:

   - **In the 3D view**, press **click on the model** in a row and click the
     point on the model, then write its coordinates under **In the world (X, Y,
     Z)**. **+ Point** adds a row;
   - **From a file**, choose the points measured **in the world**, from a total
     station or a CSV file, or paste them, and press **Read the points**. With
     the markers exported by the photogrammetry program under **Markers on the
     model (optional)**, the pairs are made by name.

#. Tick **Also solve the scale** when the model is not in scale. For a LiDAR
   survey the option is off, because the survey is already in scale.
#. Press **Compute**. The window gives the **Residual** of each point and, for
   the whole, the mean error, the RMS and the maximum. Untick **Use** on a point
   that is clearly wrong and compute again.

Three points are enough to compute and leave nothing to check the result
against; a fourth point is the check. The points enter the study as a set of
control points, and you can take them up again later on their own desk (see
:doc:`control-points`).

Say which document it belongs to
--------------------------------

#. In **3 · Document**, choose **New document**, or **Existing document** to add
   the files to one the study already has.
#. For a new document, fill in its **Name**, its **Description**, the **Date of
   the survey** and the **Author**. With a document for each file, the first name
   is enough and the others follow it.
#. Under **Provenance**, choose **Metashape**, **RealityScan**, **Tablet
   LiDAR**, **Pre-existing** or **Other**. The last two ask **Where from**: the
   older survey, the archive, the program.
#. Fill in the **Identity card of the model** as far as you know it. Its fields
   are explained in :doc:`fill-in-the-identity-card-of-a-model`; what is left to
   be asked does not stop the entrance.

Stamp it
--------

The stamp is the record that travels with the file: what it is, who answers for
it, and what it was made from.

#. In **4 · Stamp**, choose the **Kind of master**: **Very high resolution** for
   the dense geometry as the survey gave it, often without texture; **Complete
   master** for a textured model. A complete master names what it was made from,
   the **Reduced mesh** and the **Aligned images**.
#. Check **Who signs the stamp**. When you are not logged in with ORCID, the
   stamp carries the name only, and the window says so.
#. Choose the **Licence** and, when the files must wait before being public, the
   date in **Embargo until**.
#. **The piece of Chain that is born** draws what will be written in the
   transformation chain: the capture, the act, the files and the document.

Say what comes next, and bring it in
------------------------------------

#. In **5 · And then**, choose what follows:

   - **Nothing**: the master enters as it is;
   - **Levels (LOD)** or **Tileset**: once the master has entered, **Optimize**
     opens on it, and the lighter versions are made there (see
     :doc:`/how-to/archive/versions-for-each-use`).

#. Read the **Summary**: one line for each document, with its files, its frame
   and its act, and one line for each model with what its identity card still
   asks.
#. Press **Bring in**. The window lists what it did, file by file: stamped, or
   stamped already, the document in the graph, the identity card written.

What you get
------------

- The document in the graph, with the files it cites and their stamps beside
  them on the disk.
- The act that made the files, with its device, its author and its date, in the
  transformation chain of the study.
- The frame of the model written on its resource and, when you placed it by
  points, the control points and the registration computed from them.

The model is in the study as a file of its document. To see it in the scene of an
epoch, place it there (see :ref:`how-to-space-place-a-model`).

See also
--------

- :doc:`fill-in-the-identity-card-of-a-model`, for every field of the card.
- :doc:`place-objects`, to give the model its epoch and show it in the Space.
- :doc:`control-points`, to take up the points of a model again.
- :doc:`/how-to/bring-in/porta-dentro`, the shorter window for pictures, GIS
  layers and models with nothing more to declare.
- :doc:`/how-to/sources/declare-provenance`, for stamps and the transformation
  chain.
