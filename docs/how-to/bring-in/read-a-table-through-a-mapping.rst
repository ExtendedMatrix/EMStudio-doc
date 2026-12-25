.. _how-to-bring-in-read-a-table-through-a-mapping:

Read a table through a mapping
==============================

*Import a spreadsheet, a database or an XML file by saying what each of its columns means for the graph.*

A table of units kept in a spreadsheet, a site database, an XML export: each
describes the excavation in its own columns. A **mapping** says what each column
is in the Extended Matrix (which column identifies a unit, which one describes
it, which one names another unit it relates to), and EMStudio reads the table
through it.

The import happens in a small window, **Read with a mapping**. You choose the
file, EMStudio proposes the mapping that covers most of its fields, and you say
where the result goes. The mapping itself is written and discussed elsewhere, in
the mapping editor of the Import menu (see :doc:`edit-a-mapping-file`). The
import reads the mapping and never changes it.

Before you start
----------------

The reading is done by EMStudio's service (the bridge). If it does not answer,
EMStudio says so and nothing is read.

The import needs a mapping for the format of the table. s3Dgraphy carries
registered mappings for common sources, such as the site database of pyArchInit.
For a table that nobody has mapped yet, write its mapping first with
:doc:`edit-a-mapping-file`.

Decide where the table should land. If the table carries the stratigraphy
itself, it becomes a new graph, or one graph for each site when the table holds
several sites. If the stratigraphy is already in a graph and the table adds
descriptions or properties to its units, open that graph first: the window then
offers it as a destination.

Open the window
---------------

Choose ``File ▸ Import ▸ Table with a mapping…``. The **Read with a mapping**
window opens over the workspace.

.. image:: /_static/screens/dialogs/import-with-a-mapping.png
   :alt: The Read with a mapping window with a pyArchInit database chosen and its table us_table: the proposed mapping with its version, Where it goes, the Site code with the labels it makes, the summary of the rows and fields covered, and Open in the mapping editor.

1 · Choose the file
-------------------

#. In the row **File to import**, press **Choose…** and pick the file: a table
   (CSV, XLSX, a SQLite database such as pyArchInit's) or an XML file.

   .. tab-set::
      :sync-group: platform

      .. tab-item:: Desktop
         :sync: desktop

         **Choose…** opens the system dialog and fills in the real path of the
         file.

      .. tab-item:: Web
         :sync: web

         **Choose…** takes a file from your computer: the bridge keeps a copy
         of it and reads that. The mapping records the shape of the file, not
         its location, so a mapping that reads the copy applies to the original
         later.

#. EMStudio looks for the mapping that covers most of the fields of the file
   (**looking for the mapping that covers most…**).

2 · Check the mapping
---------------------

The row **Mapping** shows the mapping chosen: the name of its file, its version
and how much of the file it covers, for example **covers 92%**. The word
**proposed** marks the mapping that EMStudio found best.

#. When more than one registered mapping reads the file, the best ones appear as
   buttons below the row, each with its share. Press one to use it instead.
#. To use a mapping file of your own, press **Choose…** in the row **Mapping**
   and pick the ``.json`` file.

When no registered mapping reads the format, the window says **No registered
mapping reads this format: choose a JSON.**

Below the rows, a summary says what the mapping does with the file: how many
rows it holds, how many fields the mapping covers, how many it excludes on
purpose and how many have no destination. The fields with no destination are
listed by name.

A mapping that does not cover every field imports all the same: the fields with
no destination stay in the source, and the Log lists them after the import. To
give them a destination, press **Open in the mapping editor**. The mapping editor
of the Import menu opens with this mapping, and with this file as its example
(see :doc:`edit-a-mapping-file`).

3 · Say where it goes
---------------------

The row **Where it goes** says in words where the result will land: **one new
graph**, **one graph per site** with the number of sites found, which become new
graphs in a Multigraph, or **onto the graph open now** followed by its name. With
one graph per site, the names of the sites are listed below, each with its
number of rows, and each new graph takes the name of its site.

#. To change it, press **Change…**.
#. Choose **new graphs**, or **the graph open now** followed by its name. The
   second answer is offered only when a graph is open. On the graph open now, a
   row whose key matches no unit of the graph creates nothing: it is listed
   instead.
#. Choose how the rows land:

   - **Written into the graph** (the answer proposed): the nodes become the
     graph's and travel with the saved file;
   - **Provisional**: the new nodes appear in the graph in blue and stay out of
     the saved file until you write them in;
   - **Attached as an auxiliary file**: the table is kept on this graph as a
     source with a life of its own, read again when the file changes, and
     written into the graph when you agree. This answer needs the graph open
     now.

4 · Give the site's code
------------------------

Some mappings compose the label of each unit from several parts, and the first
part is the short code of the site, for example ``GT16`` in ``GT16.1.1.USM102``.
The code is chosen once, at import. When the mapping asks for it, the window
shows **Site code**.

#. Write the code of the site. With one graph per site, there is one field for
   each site, marked **Code of** followed by the name of the site.
#. Check the labels shown below the field (**Labels:**), which are the labels of
   the first rows as the mapping composes them.

When the graph open now already keeps the code of its study, EMStudio proposes
that code. The code chosen is also written as the code of the study in the
em.json. A site's database often holds only the full name of the site, which is
why the code is asked here.

5 · Preview and import
----------------------

#. Press **Preview** to see what the first three rows become, for example
   **Preview: 14 nodes and 9 edges from the first 3 rows**.
#. Press **Import**.

**Cancel** closes the window without importing anything.

What you get
------------

The window reports what happened, for example **Imported: 120 nodes, 85 edges,
1 graph(s). The mapping was not changed.** A new graph opens beside the graphs
already open; with one graph per site, the new graphs open together in a
Multigraph. On the graph open now, the import is one step of the history. An
attached table appears as an auxiliary file of the graph in the **EMtree**.

Two things are said after the import:

- A person of the table who carries the ORCID of an author already in the graph
  becomes that author: the two are merged, and only an identical ORCID merges
  them. The Log names each person merged, and a message gives their number.
- When two different rows compose the same label, the window lists those
  labels. The rows stay two distinct units: nothing is renumbered.

The older window with the same title, **Read with a mapping**, the one that asks what to read, how to read it and
where it enters, still opens already filled from two places: from an auxiliary
file of a graph in the **EMtree**, and from StratiMiner's **Transform into
em.json** (see :doc:`build-a-graph-with-stratiminer`).

See also
--------

- :doc:`edit-a-mapping-file`, to write a mapping or give a destination to the
  fields that have none.
- :doc:`build-a-graph-with-stratiminer`, to obtain an ``em_data.xlsx`` from a
  folder of sources.
- :doc:`/how-to/stratigraphy/edit-many-units`, to review the units after the
  import.
- :doc:`/reference/windows`, for the EMtree and the other windows.
