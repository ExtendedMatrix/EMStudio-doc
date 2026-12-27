.. _how-to-space-identity-card:

Fill in the identity card of a model
====================================

*Say who made a 3D model, when, how and with what, which units are visible in it,
and what is known of its placement.*

A 3D model that enters a study carries an **identity card**: who made it, when,
by which method, with which device and which programs, which units of the study
are visible in it, and the four components of its placement, that is its scale, its
levelling, its orientation and its position. EMStudio fills in what the file
says of itself, and leaves the rest **to be asked**. What is not known stays
said as not known: the card never fills a field for the sake of completeness.
The card is written into the graph as the acquisition and the processing that
made the model, with their device and their author, so that it can be read back
and corrected later, as a new signed act.

Before you start
----------------

- Open the study. The card is written for files with bytes, read by EMStudio:
  a model in the ``.glb``, ``.ply`` or ``.usdz`` format says the most about
  itself (its author, its date, its device, its capture app, its unit, a north
  and a GNSS position when the app wrote them). A file in another format can
  be brought in as well, but its card starts empty.
- The card is asked in the window **Bring an asset in**, which opens from the
  **Files** window of the **Archive** workspace and is described as a whole in
  :doc:`bring-an-asset-in`. It is not asked in the window
  **Bring in…** described in :doc:`/how-to/bring-in/porta-dentro`; a model
  brought in that way can receive its card afterwards, from the **Inspector**.

Fill in the card when the model enters
--------------------------------------

#. In the **Files** window, right-click the model's file and choose **Bring
   in…**. With several files chosen the entry is **Bring in the 3 files…**, and
   on a folder it is **Bring in the folder…**. On the desktop, files dragged from
   the system's file manager onto the **Files** window open the same window.
#. The window **Bring an asset in** has five steps: **1 · Choose**, **2 ·
   Frame**, **3 · Document**, **4 · Stamp** and **5 · And then**. Go to **3 ·
   Document**, choose the document and the **Provenance** of the model
   (**Metashape**, **RealityScan**, **Tablet LiDAR**, **Pre-existing** or
   **Other**).
#. Under the provenance, the section **Identity card of the model** shows the
   line **Reading what the files say about themselves…** while EMStudio reads
   the files, then the card. Beside each field a word says where its value
   comes from: **read from the file**, **declared** (typed by you), **to be
   asked**, or **different in each file**. A file that cannot be read is said
   (**1 file could not be read: its card is all to be asked.**).
#. With several files, **The card of** chooses what you are filling in: **the
   whole lot (3 files)**, where what you type holds for every file while what a
   file says of itself stays its own, or one file, where what you type changes
   that file only.
#. Fill in what you know:

   - **Who made it**: the **name and surname**, and the ORCID when there is one;
   - **When**: a date such as ``2026-12-20``, or a year;
   - **How**: the method, taken from the provenance chosen above and said as
     such (**LiDAR scan · from the provenance «Tablet LiDAR»**); it is one of
     **LiDAR scan**, **photogrammetry**, **pre-existing model** and **other**;
   - **Device**: its **make**, its **model** and its **serial number**;
   - **Capture app** and **Processing software**, each with its **version**;
   - **Unit of the file**: the unit its numbers are written in, **metres (m)**,
     **centimetres (cm)** or **millimetres (mm)**, or **I don't know**. For a
     ``.glb`` the card answers by itself: **A glb is in metres by norm (glTF
     2.0)**;
   - **Units visible in it**: type the name of **a unit of the study…** and
     choose it; the × on a unit removes it. A model shows the site at a
     moment, so it is always the model of an epoch; here you say which units
     can be seen in it.

#. Under **The four components of the placement**, each of **Scale**,
   **Levelling**, **Orientation** and **Position** has a choice: **I don't
   know**, **arbitrary**, or measured by a sensor, for example **measured:
   LiDAR**, **measured: IMU gravity**, **measured: compass**, **measured: GNSS**
   or **measured: measured distance**. The sensors that suit a component come
   first in its list. **I don't know** is the honest answer when nobody said
   it.
#. A value you typed can be taken back with ↺ (**Take it back: what the file
   says again**).
#. Read the line under the card: **Still to be asked: 3 fields. You can enter
   anyway; the card can be corrected later in the Inspector.**, or **The card is
   complete.** You can go on with fields still to be asked.
#. In **5 · And then**, the summary lists the card of each model in one line,
   with what is still to be asked (**to be asked: Device, Capture app**). Press
   **Bring in**.

What the provenance proposes
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

With **Tablet LiDAR** the card proposes the scale as **measured: LiDAR** and
the levelling as **measured: IMU gravity**, the orientation and the position as
**arbitrary**, because a tablet's scan has its size and its vertical but not its
place on the site. A file that carries a north turns the orientation into
**measured: compass**, and one that carries a latitude and a longitude turns the
position into **measured: GNSS**. Each proposal can be changed.

When the frame chosen in **2 · Frame** is **By points**, the control points
place the model, and the card says so: **The frame is «by points»: the control
points place the model (control), the card does not declare the placement.**
The four components are then locked.

What the card writes
^^^^^^^^^^^^^^^^^^^^

The **Log** gives one line for each model: **TempluMare.glb: identity card
written (…).**, or **the identity card was not written**, with the reason. When
none of the four components is measured (all **arbitrary**), no placement is
written, and the line says it: **nothing of the placement is measured (all
arbitrary): no registration is written, the model stays in its file's own
frame.**

Read and correct the card
-------------------------

#. Select the model, its resource or its document, and open the **Inspector**.
   The section **Identity card of the model** reads back each field with where
   it comes from (**read from the file**, **declared**, **in the graph**); a
   field with no value says **to be asked**. The unit of the file has a row of
   its own. The line **Read from the file** gives, when the file says them, its
   north (**north 12°**), its position (**lat … · lon …**) and its altitude.
#. Press **Correct the card…**. The window **Identity card of TempluMare.glb**
   opens with the same fields as at the entry, filled in with what the graph
   holds.
#. Change what was wrong or missing, and press **Save** (**Cancel** leaves
   everything as it was).

.. image:: /_static/screens/dialogs/model-card.png
   :alt: The window Identity card of a model, opened with Correct the card: who made it, when, how, device, programs, the unit of the file, the units visible in it and the four components of its placement, each with where its value comes from.

A correction is a new act, signed by you and dated: the acquisition and the
processing take the new values; a device or an author that the card no longer
names is unlinked, and its node stays in the graph; a changed placement is a new
registration, and the old one stays as its provenance. The whole correction is
one step of ``Edit ▸ Undo``, and the line of the undo says it: **TempluMare.glb:
identity card corrected (…).** When nothing changed, EMStudio says **Nothing
changed on the card.**

A model placed in the Space or by control points keeps its placement where it
was made: in the correction the four components are locked, with the line
**Placed in the Space or by control points: the placement is changed there, not
on the card.** To change it, use **Place again** (see
:ref:`how-to-space-place-a-model`) or **Control points…**.

Withdraw a placement
^^^^^^^^^^^^^^^^^^^^

A correction can find that nothing of the placement was really measured: a
scale that was said to be measured by LiDAR, for example, turns out to be
arbitrary. When, after the correction, none of the four components is measured
any more (all **arbitrary**, or all **I don't know**), the placement in force is
withdrawn:

#. In **Correct the card…**, set the four components to **arbitrary** or to
   **I don't know**. The field **Why the placement is withdrawn** appears:
   write the reason in your own words, or leave it empty to keep the sentence
   shown in grey, **the identity card was corrected: nothing is measured**.
#. Press **Save**.
#. The line of the undo says: **TempluMare.glb: nothing is measured any more,
   so the placement in force is withdrawn — a new act, signed and dated; the
   withdrawn one stays in the history. The model is to be placed.**

The withdrawal is itself a placement, the newest, which measures nothing and
records who withdrew, when and why. The placement withdrawn is not erased. In
the **Inspector**, the four components follow the withdrawal and the model says
**to be placed**, with who, when and why in its tooltip; the card adds
**Placement withdrawn by … on …:** with the reason. A correction that changes
only the date, the device or the author never touches the placement. When there
was no measured placement to withdraw, EMStudio says so: **the new placement
measures nothing (all arbitrary), so no registration is written: there was no
measured placement to withdraw.**

The history of the placements
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When a model has had more than one placement, or one was withdrawn, the card
lists them under **Placements (newest first)**, each with its name, its date and
who wrote it, and with its state: **in force**, **withdrawal, in force**,
**withdrawn** (struck through, but still visible) or **earlier**.

What you get
------------

A model whose card says what is known of it, and says as plainly what is not
known. The fields come from the file or from a person, and each one keeps where
it came from; a correction is a dated act signed by whoever made it, and an
earlier value or an earlier placement stays in the history. A model that has
lost its placement says it is **to be placed**, and can be placed again in the
Space.

See also
--------

- :doc:`place-objects`, section :ref:`how-to-space-place-a-model`, to place a
  model in the Space, and to place it again.
- :doc:`bring-an-asset-in`, the window where the card is first filled in.
- :doc:`load-models-and-tilesets`, for the models in the scene.
- :doc:`/how-to/bring-in/porta-dentro`, the other window that brings files in.
- :doc:`/explanation/dtc-and-em`, the chain of provenance the card is written
  into.
- :ref:`reference-inspector`, for the sections of a model.
