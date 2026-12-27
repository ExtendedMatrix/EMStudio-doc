.. _how-to-archive-where-the-files-are:

See where the files are
=======================

*Know in one look whether the files of the study are safe, and do what each of
them asks for.*

A file kept in one place only is a file that one accident can take away. The
window **Where the files are** reads the files that the open study cites and says
in how many places each of them is: in a folder, on an external disk, in a cloud,
in the room of a node. It counts a file as safe when it is in at least two
places, one of them off this computer. Two folders on the same disk are one
place, and a synchronised cloud protects from a broken disk, not from a deletion.

Before you start
----------------

- Open the study, from its ``.em.json`` or from its room.
- The files of the disk are checked by the bridge, EMStudio's service on your
  computer. The desktop application starts its own. When the bridge does not
  answer, the window shows what the study says, and tells you that nothing was
  checked.

Open the window
---------------

In the **Archive** workspace, open the mode menu of the **Files** window and
choose **Where the files are**. Three commands of the **File** menu open the same
window, each on the files it is about:

- ``File ▸ External data ▸ Find missing files…``, on the files that are in no
  place;
- ``File ▸ External data ▸ Collect the files from outside…`` and
  ``File ▸ Room ▸ Upload the cited files to the room's bucket…``, on the files
  that are only on this computer.

.. figure:: /_static/screens/windows/where-the-files-are.png
   :alt: The window Where the files are: the line that says how many files are in one place only, the cards of the places with the number of files each holds, the groups that ask for something with their button, and the row of actions at the foot.

   One line for the whole study, then the places, then what asks for something.

Read the first line
-------------------

The first line sums up the study. Under it, a smaller one says when the places
were checked.

- **Every file is safe: in at least two places, one off this computer**, in
  green. The green appears only when the places were really checked.
- **3 files are in one place only**, with **Show those files** to list them.
- **2 files are in no place**: the study cites them, and no place holds them.
- **4 files on their way from** another node: they have not arrived yet, and they
  are not lost. They arrive with the next full delivery between the two nodes,
  and there is nothing to do here.
- **The study says its files are in at least two places: not checked yet**: this
  is what the study declares. **Check** looks at the places.

A study with no files yet says so, and **Stamp files from the disk…** leads to
the files you can bring in. The references to a web page or to somebody else's
share are not files of yours and are counted apart, as are the versions that can
be made again from their master.

Read the places and add one
---------------------------

**The places** shows a card for each place: its name, its role (**work place**,
**archive**, **other place**), its kind (**folder**, **room**, **cloud**,
**external disk**) and how many files of the study it holds. A disk that is not
connected, or a node that does not answer, says **not reachable**.

**Add a place** offers three ways of putting the files somewhere else:

- **A room**: the study and its files go into a room of a node, a place off this
  computer (see :doc:`/how-to/rooms/bring-a-file-into-a-room`);
- **A folder or an external disk**: the study and its files are written into a
  folder of your choice (*desktop only*);
- **An archive (Zenodo)**: EMStudio prepares the package from a fixed version,
  with the files, their fingerprints and the deposit form. The deposit itself
  is made by you.

Do what each group asks
-----------------------

**What asks for something** gathers the files by what they need. Each group says
how many files it has, opens the list of them, and carries one button.

.. list-table::
   :header-rows: 1
   :widths: 34 24 42

   * - The group
     - Its button
     - What it does
   * - **files are only on this computer**
     - **Bring into the room**
     - Sends them to the room, each with its record (see :doc:`bucket-data`). The
       group says how many of them cannot be made again. Outside a room the
       button is **Bring into a room…**, and it brings the study into a new
       room first.
   * - **files are only in the room**
     - **Keep here too**
     - Copies them into the folders of the project, so that you can work without
       the network.
   * - **paths are broken, and their files were found**
     - **Review and relink**
     - Lists the paths to write again, each with how its file was recognised:
       **same fingerprint**, **same size** or **same name only**. **Relink the
       chosen ones** writes them, in one step of ``Edit ▸ Undo``.
   * - **files are different between their places**
     - **Compare**
     - Shows what the stamp says and what each place holds. Nothing is written:
       different bytes are a new version, and you decide what they are.
   * - **files are in no place**
     - **Search**
     - Looks for them in a folder you name (see
       :doc:`/how-to/files/find-missing-files`).

Use the actions at the foot
---------------------------

- **Check again** looks at the places once more. **Check the bytes too** reads
  the files and compares their fingerprints: it takes longer, and it is the proof
  that two copies are the same.
- **Fix a version** and **Export to a folder** are described below.
- **Declare a derivation…** opens the documentation of the study and the form
  that says what came out of what, inside a room or outside one (see
  :ref:`how-to-rooms-declare-a-derivation`).

Fix a version
^^^^^^^^^^^^^

A fixed version is the study as it is today, under a name, with the list of its
files and their fingerprints. Whoever opens it later can tell whether each file is
still the one of that day.

#. Press **Fix a version**, give it a **Name**, for example ``Report 2026``, and
   a **Note** if it helps.
#. Say where it goes. For a study on the disk, **Beside the study, in its
   folder** keeps the links right as they are. **Somewhere else…** writes the
   links again from the new folder, and **Include the files** makes a package
   with everything in a folder of its own; both ask for the folder through the
   system's dialog (*desktop only*).
#. Press **Fix**.

In a room, the version is kept on the node, with its files protected as long as
the version is kept. The files that are only on your disk are not in it: the
window counts them, so that you can bring them into the room first. A node that
does not keep fixed versions yet says so.

``File ▸ Pin version…`` remains the quick way to a citable snapshot of the
em.json alone: see :doc:`/how-to/files/pin-a-version`.

Export to a folder
^^^^^^^^^^^^^^^^^^

**Export to a folder** (*desktop only*) copies the study and all its files into a
new folder, arranged by the EM standard tree. The study opens whole from there,
and the originals stay where they are. Choose an empty folder, or a new one.

Find the earlier tools
----------------------

**All the files, one by one**, at the bottom of the window and closed at first,
holds the list of every file with its card and the tools that work on one file at
a time: open it where it is, **Find here…**, upload it. At its top stand the four
tools for the whole study:

- **Find missing files…** (see :doc:`/how-to/files/find-missing-files`);
- **Collect the files from outside…** (same page);
- **Upload the cited files to the room…**, inside a room (see
  :doc:`bucket-data`);
- **Free the disk space of the files the room holds…**, which removes from the
  disk only the files that the room holds byte for byte, and checks each one
  again before it goes.

Follow a file on its way from another node
------------------------------------------

A room can be shared by two nodes, and the graph often arrives before its files.
Meanwhile each file still travelling carries the sign **⧗**, in the **Outliner**
and in the Space. The **Viewer & card** shows, in place of the image, **On its
way from** the other node and since when, and the **Inspector** counts the ones
still to come. When a file has been on its way for more than three days, the same
line says that the full delivery has not come through yet: tell whoever looks
after the node.

Use the window on the web
-------------------------

.. tab-set::
   :sync-group: platform

   .. tab-item:: Desktop
      :sync: desktop

      The application reads the folders of your computer by itself: nothing has
      to be linked.

   .. tab-item:: Web
      :sync: web

      A page cannot see the disk until you show it a folder.

      #. Press **Link the project folder…** and choose the folder of the
         project, the one above ``EM``, where ``EM``, ``RB`` and ``SB`` sit side
         by side. The window then says **Linked folder:** with its name and
         checks the files there.
      #. When the browser lets the page write into the folder, **Save** writes
         the study there. When it allows reading only, the window says that
         saving downloads the file.
      #. If the browser asks again at the next visit, press **Allow again**.

      On an iPad the page cannot reach a folder: **Create a room and bring it
      there** sends the study and the files you choose to the node, and every
      device opens them from there.

      The linked folder serves this window. **Fix a version** in another folder
      and **Export to a folder** belong to the desktop application.

What you get
------------

One window that answers for every file of the study: where it is, whether it is
safe, and what to do when it is not. The green line means that somebody looked,
and says when.

See also
--------

- :doc:`storage`, for the folders of the disk and the files of the room.
- :doc:`/how-to/files/find-missing-files`, for the search and the collection step
  by step.
- :doc:`bucket-data`, for the sending of the files to the room.
- :doc:`/how-to/files/project-folder`, for the EM standard tree.
- :doc:`/reference/desktop-and-web`, for the other differences between the two
  platforms.
