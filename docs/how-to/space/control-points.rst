.. _how-to-space-control-points:

Register a model on its control points
======================================

*Read the points of a survey, find them on the model and on its photographs, and
place the model on them.*

**Control points** are what the surveyors leave on the site so that a model can
be measured and put in its place: points cemented to stay, nails driven in for one
campaign, targets laid down for a morning and taken away. Each has a name and
three coordinates. They come from the work of the survey and not from antiquity,
and the study keeps them as the help they are: a set of points, with its
coordinates and with the places where each point was seen.

The desk of the control points brings the three together, the list of the survey,
the model in the Space and the photographs of the series, and computes how well
they agree.

Before you start
----------------

- Open the **Space** workspace, and have the model in the study: a model already
  placed, or one that is still a document.
- Keep at hand the list of the points: the file of a total station, a CSV, or the
  lines of a table that you can copy. The page reads it by itself.
- To click the points on the photographs, the photographs of the series must be
  in the graph, as the images the model was made from or as photographs of the
  same units.

Open the desk
-------------

Select the model, its resource or its document, and press **Control points…** in
the **Inspector**. The desk opens beside the scene, under the title **Control
points · «name»**, with the state of the four components of the placement on top
(**Scale**, **Levelling**, **Orientation**, **Position**) and four sections below.
A set of control points already in the graph opens in the same way, with its
points already read.

.. figure:: /_static/screens/space/control-points.jpg
   :alt: The desk of the control points beside the scene: the survey with its coordinate system, the table of the points with their coordinates and residuals, the photographs of the series and the registration with its RMS.

   The desk, from the list of the survey to the registration.

Read the survey
---------------

#. In **1 · The survey**, press **Choose the survey's file…**. Or open **Paste
   the points**, paste one point per line as ``name x y z``, and press **Read**.
#. Write the coordinate system in **CRS**, for example ``EPSG:32634``. Leave it
   empty when the points are in a local grid.
#. The desk says how many points it read and which lines it skipped, each with
   the reason.

Choose the points and click them on the model
---------------------------------------------

#. In **2 · The GCPs**, tick **GCP** on the points you want to use. The others
   stay in the list of the survey.
#. On a point, press **Click it** in the column **On the model**, then click the
   same point on the model in the Space. To correct it, press the button again
   and click elsewhere.
#. Repeat for three points at least, not on one line. A fourth point, and more,
   let the residuals say something about the error.

When the model is still a document, the first click opens its placement in the
Space, with the bar below the scene (see :ref:`how-to-space-place-a-model`). The
two then work together, and the points become the origin of the four components.

Click the points on the photographs
-----------------------------------

The points seen on the photographs are for the engine that reconstructs the
model: with them it can solve the whole series again.

#. In **3 · On the photographs of the series**, choose a photograph in the strip.
   The number on each one says how many points you have already placed there.
#. Choose a point in the table, then click where it is on the photograph. A lens
   enlarges what is under the pointer; with a finger, the point stands above the
   fingertip.
#. Correct it with the arrow keys, one pixel at a time (ten with :kbd:`Shift`),
   or take it away from that photograph with :kbd:`Delete`.

The wheel or a pinch enlarges the photograph and a drag moves it. The column
**Photos** counts the photographs on which each point was seen.

Read the registration
---------------------

**4 · The registration** is computed again at every click, from the points on the
model:

- **RMS**, **mean** and **max** say how far the points fall from their
  coordinates, in the unit of the survey, and the column **Residual** says it for
  each point;
- **the scale too** solves the scale together with the position. Leave it off for
  a model already in scale, such as a LiDAR scan;
- a point that disagrees with the others is marked as doubtful, with its
  distance. Untick **In the fit** to leave it out: it stays in the table, and its
  residual is still said.

The desk warns when three points leave no redundancy, when the points lie on one
line, and when the scale is far from 1, which is often a matter of units.

Save
----

#. Until you save, everything is a trial: the foot of the desk counts your
   gestures, and **Undo** and **Redo** go back and forth among them.
#. Press **Save**. The set of points enters the graph and the model is registered
   on it, in one step of ``Edit ▸ Undo``. For a model still to be placed, the
   desk asks you to confirm the epoch and press **Place**: the points are written
   together with the model.

**Cancel** and :kbd:`Esc` close the desk; when there are gestures not saved, they
ask you to press again. When the points were seen only on the photographs,
**Save** keeps them in the graph, ready for the engine.

If you later move the model by hand, the registration by control points no longer
describes where it is, and EMStudio says that it is dropped.

When the survey and the study use two different coordinate systems, the
registration is written in the system of the points, and the desk says so: the
page does not convert one into the other.

Ask the node to solve the model again
-------------------------------------

In a room whose node has a photogrammetric engine, the points seen on the
photographs can go back to where the model was born. When three points at least
were seen on the photographs and the **CRS** is a named one, press **Ask the node
to solve again**. The node works on its own, and the new model appears in the
room. When something is missing, the line under the button says what.

.. tab-set::
   :sync-group: platform

   .. tab-item:: Desktop
      :sync: desktop

      The photographs are read from the disk or from the room.

   .. tab-item:: Web
      :sync: web

      The photographs are read from the room. For photographs kept on your disk
      the page needs a bridge running beside it.

What you get
------------

- A set of control points in the graph, with the coordinates of the survey, their
  coordinate system, and the places where each point was seen on the model and on
  the photographs.
- A model placed on those points, whose four components read **control points** in
  the **Inspector**, with the residual of the registration.

See also
--------

- :doc:`place-objects`, for the other ways of placing a model.
- :doc:`bring-an-asset-in`, to place a model by points as it enters.
- :doc:`georeference-a-study`, for the coordinate system of the study.
- :doc:`fill-in-the-identity-card-of-a-model`, for the history of the placements.
