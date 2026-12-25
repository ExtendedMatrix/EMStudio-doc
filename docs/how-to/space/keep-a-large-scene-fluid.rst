.. _how-to-space-keep-a-large-scene-fluid:

Keep a large scene fluid
========================

*Let the Space draw a heavy survey while the graph and the tables stay quick.*

A tileset of several gigabytes, with textures of 8192 pixels, asks a lot of the
computer: its tiles are downloaded, decoded and sent to the graphics card while
you work on the Matrix beside it. EMStudio gives four levers to keep the whole
page fluid: a thread of its own for the Space, the memory ceilings, compressed
textures, and the frame rate to see what is happening. They change only how this computer draws; the files and the graph stay as they are.

Before you start
----------------

- Open the study in the **Space** workspace, with the large model already in its
  epoch (see :doc:`load-models-and-tilesets`).
- The levers are in ``Settings… ▸ Viewers``, section **Big 3D assets**. Each is
  remembered on this computer.

A still scene costs almost nothing. The Space is drawn again only when
something changes: the camera moves, an object is added or taken away, a
tileset or the globe is loading, a gesture or a flight is under way, or the
statistics are on; otherwise once a second.

Draw the Space in a thread of its own
-------------------------------------

The Space can be drawn outside the thread of the interface, so that the graph,
the tables and the menus do not wait for it. This function is experimental.

#. Open ``Settings… ▸ Viewers``.

   .. image:: /_static/screens/dialogs/settings-viewers-big3d.png
      :alt: Settings, Viewers, Big 3D assets: Draw the Space in a thread of its own (experimental) ticked, and the line under it on what this browser can do.

#. In **Big 3D assets**, tick **Draw the Space in a thread of its own
   (experimental)**. The line under it says what this browser can do: **This
   browser can**, with the graphics card that drew the Space last time; that it
   has what it takes, and the first Space will tell; or that it cannot draw
   outside the page, and the Space stays in the interface's thread.
#. Press **Save**. The choice applies to the Spaces opened after the change:
   close the Space and open it again, or open the study again.

The tilesets, the models, the proxies, the sketches and the grid are then drawn
in one pass by the other thread, and the tiles are downloaded and decoded there.
The tools work as before: a click on the model, the 3D cursor, the measures and
the drawing tools read the same points.

.. tab-set::
   :sync-group: platform

   .. tab-item:: Desktop
      :sync: desktop

      On a Mac the box is ticked unless you untick it: the desktop
      application draws the Space in its own thread from the start. On Windows
      and Linux it is unticked until you tick it.

   .. tab-item:: Web
      :sync: web

      On a Mac, in Safari and in Chrome or Edge, the box is ticked unless you
      untick it. In Firefox, on Windows, on Linux and on an iPad it is unticked
      until you tick it. A browser without the parts it needs keeps the Space in
      the interface's thread, and the line under the box says so.

Some layers are still drawn by the interface. When the territory is turned on,
or a Gaussian splat enters the scene, the interface draws the Space as before,
and only the tilesets stay in the other thread. A tileset dragged from your
computer, or one kept by a room, is also drawn by the interface. When the other
thread does not start, the Space falls back to the interface's thread, and next
time the line under the box says why.

Set the memory ceilings
-----------------------

Three ceilings in **Big 3D assets** decide how much a scene may hold. Leave a
field empty to use the value read from the machine; the line under each field
says which value that is.

**Tileset memory ceiling (MB)**
   The room of the tiles. Their textures are reduced to fit it, and when a view
   does not fit, the detail goes down instead of the tiles being loaded and
   dropped in turn. A higher ceiling lets sharper textures in.

**Scene memory ceiling (MB)**
   Before a model or a tileset is loaded, its weight is estimated and set
   against this ceiling and the memory the machine has free. What does not fit
   is not loaded: the scene proposes the version that fits, or asks.

**Tile cache on disk (MB)**
   The tiles already seen are kept on this computer, so that a tileset does not
   come again over the network at every return. **Empty the tile cache** clears
   it; 0 turns it off.

**Hardware profile** and **Tileset error set automatically** set how fine the
tiles are drawn for this machine. The whole section is described in
:doc:`/reference/settings`.

Make the textures lighter
-------------------------

Most of the memory of a tileset is in its pictures. Packed with **KTX2
compressed textures**, they stay compressed on the graphics card, from four to
eight times lighter, and arrive with nothing left to decode. See
:ref:`how-to-space-ktx2` for how to pack them.

Read the frame rate
-------------------

#. Open the scene's **Overlays** and turn on **Statistics: triangles, vertices,
   objects, FPS**.
#. In a large 3D view, the line of the statistics ends with the frames per
   second. In a medium view, where that line is hidden, the number stands at the
   end of the summary line:

   - **60 FPS · page**: the interface draws the whole Space;
   - **60 FPS · worker**: the other thread draws the whole Space;
   - **page 60 FPS · tiles 60 FPS (worker)**: the interface draws the scene and
     the other thread draws the tiles, each at its own rate.

#. Hold the pointer on the number: its tooltip says which thread draws and why.

.. TODO screenshot space/fps-line.png: a medium 3D view of the Space over a large tileset, the summary line ending with 60 FPS · worker

What you get
------------

A large survey loads and turns while the Matrix, the tables and the menus keep
answering. The detail of a tileset follows the memory you allow it, and the
frame rate tells you which thread is drawing.

See also
--------

- :doc:`load-models-and-tilesets`, for the tileset's chip, its **Automatic**
  and **Manual** detail, and the hardware profile of the versions.
- :doc:`/reference/settings`, section *Viewers*, for every field.
- :doc:`gaussian-splats`, for the splats, which the interface draws.
