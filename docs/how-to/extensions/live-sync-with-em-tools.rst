.. _how-to-extensions-live-sync-with-em-tools:

Work live with EM Tools in Blender
==================================

*Keep EMStudio and EM Tools in Blender on the same graph and the same selection.*

EM Tools is the add-on of the Extended Matrix for Blender. When EMStudio works
live with it, the two programs look at the same graph: a unit selected in
EMStudio is selected in Blender, an object selected in Blender is selected in
EMStudio, and Blender can model a proxy for a unit on request. The em.json stays
the reference of the study; the live link is a convenience between two programs
on the same computer, or on the same network.

In the tab **Where you work** of the chip's panel (the chip at the top right
of the window) this way of working is called **With an app**.
The older versions called it *Sidecar*.

Before you start
----------------

- Install Blender and EM Tools, and open in Blender the study you want to work
  on, with its graph loaded in the EM panel. In Templu Mare, the graph *Temple*.
- In Blender, in the tab **EM ▸ Where you work**, press **Work with EMStudio**.
  EM Tools then keeps a connection open, and EMStudio connects to it.
- The address EMStudio uses is in ``Settings… ▸ Connections``, section
  **Synchronised apps**: **Sync with** is **Blender · EM Tools**, and
  **Protocol**, **Host / IP** and **Port** compose the **Address** shown
  underneath (see :doc:`/reference/settings`).

Connect EMStudio to Blender
---------------------------

#. Click the label at the left of the status bar, or press :kbd:`⇧⌘L`
   (:kbd:`Ctrl+Shift+L` on Windows and Linux). The chip's panel opens at the
   tab **Where you work**.
#. Under **Mode**, choose **With an app**.
#. Under **Synchronised apps**, the line of Blender says **connected**. If it
   says **waiting for it**, EMStudio has not found Blender yet: it asks again
   every three seconds by itself. Press **Find** to try the ports EM Tools uses
   on this computer; when one answers, EMStudio says **found at** with its
   address and keeps that address in the settings. If the line still waits,
   choose **On this computer** and then **With an app** again: the new
   connection uses the address found.
#. Blender sends its graph. The graph becomes the active one in EMStudio, and
   its name is followed by **from Blender (sync)** in the list of graphs, in the
   title and in the name strip. A line in the Log says that the active graph is
   now Blender's graph, live, and not the file's.

If no graph is loaded in Blender, EMStudio says so and names the graphs Blender
lists. Load the graph from the EM panel in Blender: it arrives in EMStudio by
itself, with no new connection.

If the graph in Blender is written with another version of the Extended Matrix
datamodel than the file open in EMStudio, a message names the two versions.

Work with the two programs
--------------------------

- **Selection.** Select a unit in the Matrix, in the **Outliner** or in the
  Space: Blender selects its proxy. Select an object in Blender: EMStudio selects
  its node, and **Zoom to selection** frames it when that switch is on. Several
  objects selected in Blender arrive as a multiple selection.
- **What arrives from Blender.** When the mode is **With an app**, the tab
  **Where you work** shows **What you accept from Blender**, with three buttons:
  **everything** (the selection and the changes to the graph, the default),
  **selection** (Blender's selection, not its changes to the graph) and
  **nothing**. Their tooltips call them **Everything**, **Selection only** and
  **Nothing**. What you choose applies to this window;
  what EMStudio sends always leaves, and Blender decides what it takes.
- **A proxy modelled in Blender.** Select a unit. In the **Inspector**, section
  **Proxy**, press **Model the proxy in Blender**. Blender makes a box at its 3D
  cursor, named after the unit, in its *Proxy* collection, and its geometry comes
  back into the graph as a property of the unit. A proxy already in Blender's
  scene is selected there instead, and nothing is added.
- **A resource imported in Blender.** On a resource, the **Inspector** offers
  **Import geometry in Blender**: Blender imports its mesh, and what it creates
  comes back into the graph.
- **A node shown in Blender.** In the **Inspector**, section **Open with…**,
  **Blender / EM Tools · select it** selects the node's object in Blender.

The two commands that ask Blender to model need its consent. If the button is
greyed out, its tooltip says why: either EMStudio is not connected, or, in
Blender, the tab **EM ▸ Where you work ▸ Permissions…** does not have
**EMStudio may model in this scene** ticked.

When the two programs have different documents open, EMStudio says so in the
Log and in the panel, with **different doc** beside the app: working on two
documents is allowed, and it is the reason why a selection finds nothing on the
other side.

Keep the file as the master and receive proxies from Blender
------------------------------------------------------------

EMStudio is the master of the graph; Blender uses it and contributes what it
does best — complex proxies, the modelling of the reconstruction, textures,
shading. This is the default: a graph already open in EMStudio from its file
stays the file's, and Blender sends its proxies into it:

#. In ``Settings… ▸ Connections``, under **Synchronised apps**, **Blender's
   graph** says **The file in EMStudio is the master: Blender sends its proxies
   (default)**. **A mirror**, once chosen there, stays chosen.
#. Open in EMStudio the same em.json that Blender has loaded, then connect.
   Blender's copy of that graph is not opened: a line in the Log says that the
   file is the master. The selection is shared as before.
#. In Blender, select the proxies you have made or changed and press **Send to
   EMStudio** (EM panel, the toolbar below the list of units). Blender writes
   them as ``proxies/<code>/<unit>.glb`` beside the em.json — ``<code>`` is the
   graph's code, for example ``proxies/BSL/USM487.glb`` — and tells EMStudio
   which units they are.
#. EMStudio writes into its graph the chain of each new proxy, or the new
   checksum of a proxy it already had, and draws them again in the Space, in
   one step that **Undo** takes back. The Log says how many were new and how
   many had new bytes. Save the em.json as usual.

EMStudio takes the proxies only from Blender working on the same em.json: if
Blender wrote them beside another file, the Log names both folders and nothing
changes. With **Blender's graph** set to **A mirror**, Blender's graph opens as
a copy, **from Blender (sync)** — the way to see a graph that exists only in
Blender — and the proxies sent are not taken; the Log says why.

Change the graph's code
-----------------------

The graph's code (``BSL``, ``GT16``) names the folder of its proxies,
``proxies/<code>/``, and prefixes Blender's objects, ``<code>.USM487``. It is a
name you choose once, and change only for serious reasons.

#. Select nothing, so that the Inspector shows the graph, and press **Change…**
   beside **Code**.

#. The panel says what changing it does: (a) the proxy files of the graph move
   from ``proxies/<old>/`` — and from the flat ``proxies/``, if some are still
   there — to ``proxies/<new>/``, their checksums unchanged, and their
   addresses in the graph follow; (b) in Blender, the objects ``<old>.<unit>``
   become ``<new>.<unit>``.

#. Write the new code and confirm. The code and the addresses are one step that
   **Undo** takes back; the files moved stay where they are. Save the em.json.

With Blender connected, EMStudio asks EM Tools to rename the objects. Without
it, the Log says so: in EM Tools, **Code ▸ Change…** with **Objects now named**
set to the old code renames them. A file already at the destination is not
overwritten: it stays where it was, and the Log counts it.

Proxy folders written before
----------------------------

Proxies written before the folders by code sit in ``proxies/`` itself. They
still open as they are. EM Tools' **Write proxy files…** moves each one under
its code the first time it writes it, with its stamp, its checksum unchanged,
and says how many it moved.

Spaces in names
---------------

Spaces inside a name are allowed (``Muro di cinta``). A space at the end — or
at the beginning — of a unit's name is a typo: EMStudio takes it away by itself
when it opens a file and when it saves, and says it only in the Log. A name
whose trimmed form another unit already has is left as it is. EM Tools does the
same with the names of its objects.

Open a .blend in Blender from EMStudio
--------------------------------------

#. In the **Archive** workspace, in the **Files** window, right-click a
   ``.blend`` file.
#. Choose **Open in Blender**. EMStudio starts the Blender of this computer on
   that file, joined to the open graph through the same live link.

The same menu offers **Open as a folder**, which lists the objects of the
``.blend`` inside the **Files** window. There, **Selection synchronised with
Blender** makes a click on an object select it in Blender, and a selection in
Blender pick the matching objects in the list. The other commands of that view
are described in :doc:`compose-a-blend`.

Stop working live
-----------------

In the tab **Where you work** of the chip's panel, under **Mode**, choose
**On this computer**.
EMStudio stops waiting for Blender, or closes the link, and the graph that came
from Blender leaves the list: it belongs to Blender. The file you had open stays
open, as it was.

What you get
------------

One study seen by two programs: the stratigraphy in EMStudio, the 3D in Blender,
with the selection shared, the proxies modelled in Blender and returned to the
graph, and every change that you accept from Blender recorded in the graph like
any other change.

See also
--------

- :doc:`compose-a-blend`, to prepare a working ``.blend`` from the graph.
- :doc:`/how-to/space/place-objects`, to place the models in EMStudio's own Space.
- :doc:`/reference/settings`, section *Connections*, for the address of the link.
- :doc:`/reference/inspector`, sections *Proxy* and *Open with…*.
- :doc:`/explanation/open-enter-create`, for the three ways of working.
