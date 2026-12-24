.. _tutorial-first-launch:

First launch: the eight workspaces
==================================

*A tour of EMStudio on the study of Templu Mare: the start screen, the eight workspaces and the questions they answer, the bar, the windows, and how to divide an area.*

This tour opens a real Extended Matrix study and walks through the eight
workspaces of EMStudio. We use **Templu Mare**, the temple whose study is shared
across the courses and demonstrations of the Extended Matrix: a graph called
*Temple*, with its stratigraphic units, its virtual reconstruction, its documents
and six epochs, from the II century A.D. to the surveys of 2013 and 2015. Any
``.em.json`` file works the same way.

Before you start
----------------

You need EMStudio (see :doc:`get-emstudio`) and the file of the study, an
``.em.json``. On the web, the study is in a room of your node: enter it from
the chip's menu at the top right (see :doc:`/how-to/rooms/enter-and-share-a-room`)
and skip the first section.

The start screen
----------------

When EMStudio starts with nothing open, the first thing it shows is the screen
**What do you want to do today?**. It asks for an intention rather than a
window: seven doors, such as **I document my excavation**, **I reconstruct** or
**I work with sources**, each opening the study in the workspace that suits it
with the first gesture ready. On the right, **Recent** lists the studies opened
lately: a click reopens one and skips the doors. :doc:`/reference/doors`
describes every door and the screen that follows, *What do you have already?*.

For this tour, close the screen with the **×** or :kbd:`Esc`. It comes back
whenever you want it with ``File ▸ What do you want to do?…`` or the button
**Doors** at the left of the bar of the workspaces.

Open the study
--------------

When nothing is open, the main window says **No graph yet** and offers four
ways to begin: **What do you want to do?…**, **Open an em.json**, **Import
GraphML**, or **First unit**.

.. image:: /_static/screens/workspaces/stratigraphy.jpg
   :alt: EMStudio with Templu Mare open in the Stratigraphy workspace: the Graph window in Matrix mode on the left and in the middle with SU001 selected, the Tabular window on the sheet Units under it, the Outliner above the Inspector on the right.

#. Choose **Open an em.json**, or ``File ▸ Open…`` (:kbd:`⌘O` on the Mac,
   :kbd:`Ctrl+O` elsewhere).
#. Pick the file of Templu Mare.

You can also drop the ``.em.json`` on the window. The study opens in the
**Stratigraphy** workspace.

The bar of the workspaces
-------------------------

Across the top of the window runs the bar of the **workspaces**. A workspace is
an arrangement of windows made for one activity, and each answers one question.
Hold the pointer on a workspace's name and its question appears. The first
workspace, **Study setup**, comes before the stratigraphy: it is where the study
itself is described.

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Workspace
     - Its question
   * - **Study setup**
     - What am I studying, of which heritage, from which sources?
   * - **Stratigraphy**
     - What is there, in what order, and does it hold?
   * - **Sources**
     - Where does this datum come from?
   * - **Archive**
     - Which files do I have, and what became a document?
   * - **Narrative**
     - How do I tell it, and what does it rest on?
   * - **Space**
     - Where is it, and what shape does it have in each epoch?
   * - **Sheets**
     - What does the recording sheet say of this unit?
   * - **Scripting**
     - What can a script do with this graph?

``Help ▸ Workspaces…`` shows the same table with the windows of each workspace.
:doc:`/explanation/workspaces-are-questions` explains why the application is
organised this way.

Walk through the eight
----------------------

Click the workspaces one at a time, from left to right. The study is the same in
all of them: what you select in one window is selected in every window that shows
it. In most workspaces the right column is the same: the **Outliner** above,
listing what is in the graph, and the **Inspector** below, describing what you
select.

**Study setup.** On the left the **Study** window describes the whole study: its
title, its research question, the heritage it is about, its authors and its
bibliography (see :doc:`/reference/study-window`). In the middle a **Graph**
window shows the **Paradata graph**: one node for each open graph, with its own
paradata and its relations with the other graphs.

**Stratigraphy.** The **Graph** window shows the stratigraphic matrix, wide on
the left and in the middle: the units in horizontal bands, one per epoch, the
most recent at the top. Under it the **Tabular** window lists the **Units**; on
the right, the Outliner lists them by epoch above the Inspector. Click a unit in
the matrix, for example *SU001*: the Outliner finds it and the Inspector shows
its properties. Drag the empty canvas to move around, use the wheel to zoom, and
press :kbd:`0` to fit the whole graph in the window.

**Sources.** The **Viewer & card** shows the document or the image the selection
points at, next to a smaller matrix. Select a unit and the Viewer shows its
documents; select a document in the Outliner and the Inspector shows its fields.

**Archive.** Here the subject is the files rather than the graph. On the left
the Outliner becomes the index of the **Documents and files**: each document
with the files the graph knows for it. The **Files** window shows the disk (or,
in a room, the room's store), the **Shelf** below it holds the list of resources
the study works from, and on the right a **Graph** window on its **DTC** tab,
titled **Transformation chain (DTC)**, draws how each file was produced. There
is no Inspector here: a file is not yet a node of the graph.

**Narrative.** The **Index** on the left lists the chapters of the story, above
the Outliner, and the page in the middle is the story itself. Beside it a **3D
scene** and the matrix under it follow the passage you are reading or writing.
In Templu Mare the narrative is already written.

**Space.** The **3D scene** shows the models of the temple in the epoch chosen
in its bar, with the matrix on its left and the **Tabular** window on the sheet
**Models and proxies** underneath. Pick a proxy in the scene: it is the same
unit the Outliner, the matrix and the Inspector show.

**Sheets.** The **Sheet** shows the selected unit as its recording sheet. Around
it, small windows follow the same unit: its proxy in the scene, its neighbours in
the matrix, and its photographs and documents below.

**Scripting.** The **Script Editor** on the left holds a Python script, the
**Python Console** under it runs it and shows what it prints, and the matrix on
the right shows what the script changed. There is no Inspector here: a script
reads the selection and the graph, and what it writes is one step of undo, seen
in the matrix beside it (see :doc:`/how-to/extensions/python-console`).

The windows
-----------

Every area of a workspace is a **window**, and every window has a header. At the
left of the header, the window's icon opens the **window type** menu
(*Window type — transform this window*): choose another type and the same area
shows another kind of window. Some types have a **Mode** menu in the header too,
which changes what the window shows without changing its type: the Graph window,
for example, shows the **Paradata graph**, the **Matrix**, the **Liquid Graph**
(the same units in a free layout) or the **DTC**.

To look at one window alone, double-click the empty part of its header, or
press :kbd:`⌃Space` on the Mac (:kbd:`Ctrl+Space` elsewhere); do the same again to
put it back. :doc:`/reference/windows` describes every type.

Divide an area
--------------

You can divide any area in two, and the new half is a window of the same type.

#. Open the window type menu at the left of a window's header.
#. Choose **Split: a window beside** or **Split: a window below**.
#. In the new half, open the window type menu again and choose the type you
   want, for example **Chronology**.

The same gesture is available with the mouse: drag a corner of an area inwards
to divide it, or onto its neighbour to join the two. Drag a divider between two
areas to resize them; drag it to the edge to close one.

A workspace you change keeps your arrangement. When you want it back as it came,
right-click its name in the bar and choose **Reset the arrangement**.
:doc:`/reference/workspaces` explains how to make workspaces of your own.

The status bar
--------------

At the bottom of the window, the status bar says where you are working. Its
label on the left reads **On this computer** for a file of your disk, or the name
of the room and of the node when you are in a room; click it (or press
:kbd:`⇧⌘L`, :kbd:`Ctrl+Shift+L`) to open the chip's menu at the
tab **Where I work**.

What next
---------

Close the study without saving: nothing has changed. Continue with
:doc:`first-study`, where you add a unit of your own.
