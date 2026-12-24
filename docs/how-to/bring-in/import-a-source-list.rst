.. _how-to-bring-in-import-a-source-list:

Import a list of the sources
============================

*Turn the list of the sources kept in a spreadsheet into the documents of a graph, with a preview first and one step of undo.*

Whoever works in a library or an archive often records the sources of a study in
a spreadsheet, the list of the sources (``source_list.xlsx``): one row for each
source, with its name, what it is and where it can be found. EMStudio reads that
list as a way into the graph. Each row becomes a document, named after the row;
the graph keeps the truth, and the list can be read again later to fill what the
graph still lacks.

Before you start
----------------

- Open the graph that will receive the documents. Without one, EMStudio answers
  **Open a graph first: the list of the sources becomes its documents**.
- The list is read by EMStudio's service (the bridge): on the desktop it starts
  with the app, on the web the node provides it.
- Prepare the sheet with the template of the Extended Matrix
  (``source_list_template.xlsx``), one row for each source, in a sheet called
  ``sources`` or in two sheets, **Analytical Sources** and **Comparative
  Sources**. The template in Italian and the older lists with the columns
  ``ID`` and ``TITLE`` are read as well. No mapping has to be chosen: EMStudio
  recognises the kind of list, skips a README sheet and finds the row of the
  headers by itself.

What each column becomes
------------------------

**Name**
   The name of the document, ``D.01``, ``D.02``…, and its identity at every
   import. Do not renumber a list that has already been imported.

**Description**
   The description of the document.

**Notes**
   Added to the description after a blank line, as ``Notes: …``. A note is
   never added twice when the list is imported again.

**Url**
   The citation, the DOI or the link, kept as the address of the document as it
   is written.

**original id.**
   The identifier of the source in its archive or library, for example ``ASR,
   Fondo Disegni, b.12, c.34r``: it becomes the property *inventory number* of
   the document.

**Type**
   Read through a table of correspondences written in the mapping of the list:
   ``3D`` makes a document of nature 3D and subtype *3D model*; ``Photo`` or
   ``engraving`` a document of nature 2D; ``Planimetry`` or ``Pianta`` a
   *technical drawing*. ``Analisi documentale`` is read as a text, a document of
   nature 2D. A value that the table does not have does not enter: it is never
   guessed, and the preview lists it.

**Property that can validate** and **Preview**
   They stay in the sheet. The picture of a document is its file in the DosCo
   folder.

The sheet **Analytical Sources** gives its documents the role *analytical*, and
**Comparative Sources** the role *comparative*. The example row of the template
is never imported: delete it, or leave it.

Read the list
-------------

#. Choose ``File ▸ Import ▸ Source list…`` and pick the ``.xlsx`` file, or drop
   the file on a window of the open graph other than the **3D scene**.

   .. tab-set::
      :sync-group: platform

      .. tab-item:: Desktop
         :sync: desktop

         The system dialog opens in the folder of the study. A file dropped
         from the system's file manager is read from where it is.

      .. tab-item:: Web
         :sync: web

         EMStudio's own file picker opens, inside the page. A file dropped from
         the computer is sent to EMStudio's service as it is: the preview then
         cannot see the DosCo folder beside it, and says so. To see the DosCo,
         choose the file from the menu.

#. The window **Import the list of the sources · ‹file›** opens. Its first line
   says the mapping the list was read with and the sheets read, each with its
   role; a sheet without the headers of a list of the sources is named as
   skipped.

   .. image:: /_static/screens/dialogs/source-list.png
      :alt: The window Import the list of the sources on a list made from Templu Mare's documents: the counts, the section Already there and different open with D.08 and D.11, the first take the sheet's ticked, then the new documents and those already there and equal.

#. Read the counts: how many documents are **new**, how many are **already
   there and equal**, how many are **already there and different**, with the
   empty fields to fill and the conflicts.
#. Open the sections you need:

   - **Already there and different**: one line for each field that differs,
     with the columns **Document**, **Field**, **In the graph**, **In the sheet**
     and **What happens**. Where the graph is empty, the field is **filled from
     the sheet**. Where the graph already says something else, the graph keeps
     what it says; tick **take the sheet's** on the lines where the sheet is
     right.
   - **New documents** and **Already there and equal**: the names.
   - **Rows skipped**: the rows without a **Name**, the names written more than
     once, the example row of the template, and the names that two documents of
     the graph already carry. EMStudio never corrects or renumbers them by
     itself.
   - **Columns that do not enter**: each with the number of its values and an
     example.
   - **Values of «Type» without a correspondence**: each value with the
     documents that carry it. A value enters at the next import once it is added
     to the table of correspondences of the mapping.
   - **DosCo beside the list**: when a ``DosCo`` folder is beside the file,
     which documents have their file there and which do not.

#. Press **Import**. When the list brings nothing new, the window says
   **Nothing changes: every document of the list is already in the graph as the
   sheet says it.** and offers only **Close**.

What you get
------------

A message sums up the import, for example **Source list «sources.xlsx»: 24 new
documents, 0 fields filled, 0 taken from the sheet, 0 kept as the graph says**.
The documents are in the graph with their description, their address, their
inventory number and their kind; the import itself is recorded in the graph as a
process that names the file. The whole import is one step of the history:
``Edit ▸ Undo`` takes it all back.

The documents are created without their files. To give a document its file,
bring the file in with ``File ▸ Bring in…`` ▸ **Files…** and choose the document
under **Document:** (see :doc:`porta-dentro`). The window asks the date of the
document there: the list does not give it.

Import the list again
---------------------

A list keeps growing in the library. Import it again whenever it changes: the
new rows become new documents, and an empty field of the graph takes the value
of the sheet. Where the graph already says something else, the graph stays,
unless you tick **take the sheet's** on that line. The same list imported twice
changes nothing.

See also
--------

- :doc:`/how-to/sources/documents-and-media`, to read and describe the documents.
- :doc:`check-a-dosco-folder`, for the folder of the files of the documents.
- :doc:`read-a-table-through-a-mapping`, for the other tables, read through a
  mapping.
- :doc:`/reference/desktop-and-web`, for the file pickers of the two versions.
