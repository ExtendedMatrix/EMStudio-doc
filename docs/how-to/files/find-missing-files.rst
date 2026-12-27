.. _how-to-files-find-missing-files:

Find missing files and collect the files from outside
=====================================================

*Relink the files a study points at and gather them in one place.*

A study points at its photographs, drawings and models through paths, written
relative to the ``.em.json``. When the files move, or the study arrives from
another computer, some paths no longer reach their file. Two tools put this in
order: **Find missing files…** looks for the files where they
are now, and **Collect the files from outside…** copies into the folder of the study the files
it names elsewhere. Both work on a study opened from the disk (in the web
version, from the **Files** window), and each one is a single step that **Undo**
takes back. Their commands in the **File** menu open the window **Where the files
are**, which says first which files need them (see
:doc:`/how-to/archive/where-the-files-are`).

Notice what is missing
----------------------

When a study opens, EMStudio checks its files. If some are not where their path
says, a message tells how many were not found, with the button **Find missing
files…**. As long as files are missing, the status bar shows **missing file(s)**
beside the Log, with their number.

The button of the message and a click on the status bar open the list of the
missing files first. For each file it shows the path as the document writes it,
after **written in the document:**, and the place where EMStudio looked for it,
after **looked for at:**. **Find this file…** on a row asks
for that one file; **Look in a folder…** starts the search described below;
**Close** leaves the list.

Paths written as ``onedrive://`` name a file inside a OneDrive folder. They are
counted apart, as **to link**, until EMStudio knows where OneDrive is on this
computer.

Find missing files
------------------

#. Choose ``File ▸ External data ▸ Find missing files…``. The window **Where the
   files are** opens on the files that are in no place.
#. Press **Search** on that group. The same tool is **Find missing files…**, under
   **All the files, one by one** at the bottom of the window.
#. Give the folder to look in.

   .. tab-set::
      :sync-group: platform

      .. tab-item:: Desktop
         :sync: desktop

         Choose the folder in the system's folder dialog.

      .. tab-item:: Web
         :sync: web

         Type the path of the folder in the field **The folder to look in**.
         EMStudio proposes the folder of the study.

#. EMStudio looks in that folder and its sub-folders, first for a file with the
   same content, then for one with the same name and size, then for one with the
   same name only. The window **Find missing files** lists the outcome in four
   groups:

   * **Found**: each file with its new place and how it was recognised, for
     example *same bytes (sha256)* or *same name and size*. Each one is ticked;
     untick the ones you do not want.
   * **Ambiguous — choose**: more than one candidate. Choose the right file in
     the menu of each row.
   * **Missing**: nothing found in this folder.
   * **To link**: the ``onedrive://`` files.

#. Click **Rewrite** followed by the number of paths. EMStudio writes the new
   paths relative to the ``.em.json``.

The message **path(s) rewritten, relative to the em.json** has **Undo**. When
nothing can be rewritten yet, the window says what to do instead: choose among
the ambiguous files, or click **Look in another folder…** and repeat the search
elsewhere.

For the ``onedrive://`` files, click **Set the OneDrive folder…** in the group
**To link**. EMStudio proposes the folder that holds them, when it finds one, or
asks for it; then it runs the search again. The OneDrive folder is kept on this
computer only, and you can change it in **Settings…**, on the tab **General**,
under **Files on this computer** (see :doc:`/reference/settings`).

One file at a time
~~~~~~~~~~~~~~~~~~

In the window **Where the files are**, under **All the files, one by one**, a
missing file has the button **Find here…**. When the check has already found
where some files went, their group offers **Review and relink**: you see each path
with how its file was recognised, and **Relink the chosen ones** writes them
again.

.. tab-set::
   :sync-group: platform

   .. tab-item:: Desktop
      :sync: desktop

      Choose the file in the system's dialog, which opens in the project
      folder.

   .. tab-item:: Web
      :sync: web

      Choose the file in EMStudio's own selector, among the folders the bridge
      serves, and click **Choose the file**.

Collect the files from outside
------------------------------

.. image:: /_static/screens/dialogs/collect-resources.png
   :alt: The window Collect the files from outside: the folders for 3D models and for documents, the count of files outside the project, and the list of files to copy.

A study may name files outside its folder: a model on another disk, a
``.blend`` kept elsewhere, an ``onedrive://`` path. To make the folder of the
study complete, so that it can be copied, archived or sent as it is:

#. Choose ``File ▸ External data ▸ Collect the files from outside…``. The window
   **Where the files are** opens on the files that are only on this computer.
#. Open **All the files, one by one**, at the bottom, and press **Collect the
   files from outside…**. The window **Collect the files from outside** names
   the folder of the study and lists the files that lie outside it, in groups:
   **In OneDrive (named from the OneDrive folder, onedrive://…)**,
   **Elsewhere on this computer**, **A .blend
   elsewhere** and **On a network share (smb://)**.
#. Check the two folders at the top, **3D models in** and **Documents and images
   in**: they are where the copies go, inside the study. Each row shows its own
   destination, which you can change; the rows that came from the same folder
   share one.
#. Untick the files you do not want to collect. A file that cannot be reached
   from here, such as one on a network share, stays unticked, with the reason.
#. Read the line above the list: how many files, how much to copy, how many are
   already there, and how many would collide with a file of the same name. Then
   click **Copy** with the number of files and their size.

EMStudio copies each file with what it needs (an OBJ with its material and
textures, a folder without the backup copies of a ``.blend``), checks every copy
against the original, and writes the paths again relative to the ``.em.json``.
The originals stay where they were: the files are copied, never moved. The
message that follows has **Undo**, which puts the old paths back; the copies
remain in the folder.

If every file is already inside the folder of the study, a message says that
there is nothing to collect.

What you get
------------

A study whose paths all reach their files, and a folder that holds everything the
study names. Save the study to keep the new paths (see :doc:`open-save-recent`).

See also
--------

* :doc:`/how-to/archive/where-the-files-are`, which files are safe and which ask
  for something.
* :doc:`project-folder`, the EM standard tree where the copies go.
* :doc:`/reference/windows`, the **Files** window and its modes.
* :doc:`/reference/desktop-and-web`, the folder dialogs of the two platforms.
* :doc:`/reference/file-locations`, where EMStudio keeps its own files.
