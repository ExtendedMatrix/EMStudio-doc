.. _how-to-bring-in-edit-a-mapping-file:

Edit a mapping file
===================

*Write, discuss and correct the mapping that reads a table or an XML file, field by field.*

A mapping file says, for each field of a source, where it arrives in the
Extended Matrix: a class of unit, a property, a CIDOC-CRM class, a relation
between units. It is a file of its own, kept beside the dataset or in a package
of mappings, and the people who work on a source discuss it together: every
entry carries a state (certain, uncertain, to validate, missing) and its notes,
with who wrote them and when. The import reads the file as it is (see
:doc:`read-a-table-through-a-mapping`); this page is about writing it.

The file is edited in the mapping editor of the Import menu, a window titled
**Mapping editor**. The older window that opens already filled from an auxiliary file in the **EMtree** and from StratiMiner is titled **Read with a mapping**, like the window of the import: this page describes the editor of the Import menu.

Before you start
----------------

The editor reads the files through EMStudio's service (the bridge). If it does
not answer, EMStudio says so and the editor stays empty.

Keep an example of the source at hand: a table (CSV, XLSX, a SQLite table such
as pyArchInit's) or an XML file. With an example, the editor shows real values
beside the fields and can preview what the mapping makes of the first rows.

Open the editor
---------------

Choose ``File ▸ Import ▸ Mapping editor…``. The **Mapping editor** opens in a
window of its own, which you can move, resize and enlarge to fill the page. The
same window opens from **Open in the mapping editor** in the **Read with a mapping** window, already filled with the mapping and the file being imported.

.. image:: /_static/screens/windows/mapping-editor.jpg
   :alt: The Mapping editor with the pyArchInit mapping open on the example table: the counts of the connectors at the top, the fields of the source on the left, the arrivals on the right, the connectors between them, the Selected entry panel with the label of the units, and the coverage of the example at the foot.

1 · Open a mapping or start one
-------------------------------

The bar at the top of the window has three buttons.

**Open…**
   Opens a mapping file (``.json``).

**New from an example…**
   Reads an example of the source and drafts a new mapping. EMStudio reads its
   fields and proposes a connector for each field whose name matches an arrival,
   for example **12 connectors proposed by equal name, all to validate.** A name
   that matches is only a proposal: each of these connectors is to validate.
   For an XML file whose records could be one of several elements, **One record
   is:** lets you choose the element; the draft is made again from it.

**Save**
   Writes the mapping onto its file. A new mapping asks first where to save it,
   and proposes a ``.json`` beside the example.

.. tab-set::
   :sync-group: platform

   .. tab-item:: Desktop
      :sync: desktop

      **Open…**, **New from an example…** and **+ example** open the system
      dialog and take the real path of the file.

   .. tab-item:: Web
      :sync: web

      **Open…**, **New from an example…** and **+ example** take a file from
      your computer: the bridge keeps a copy of it and reads that.

Beside the buttons stand the path of the file, or **(not saved yet)**, the
version of the mapping, and a dot while there are changes not saved.

2 · Read the desk
-----------------

The window is a desk with the source on one side and the Extended Matrix on the
other.

- On the left, **Source · example file** lists the fields of the source, each
  with a value taken from the example. **+ example** loads another example of
  the same source; each example has its own button, so you can move between
  them.
- On the right, **Arrival · classes and properties** lists where the fields
  arrive, grouped by family (**EM · units**, **EM · time**, **EM**, **CIDOC /
  CRMarchaeo**, **HDT-O**, **DLN**, **qualia**, **graph**), each with its glyph
  of the Extended Matrix. **+ class** searches a class in s3Dgraphy's catalogue
  and adds it as an arrival.
- Between the two, a line for each connector. The line says the state of the
  entry: solid green when it is certain, dashed blue when it is uncertain,
  dotted orange when it is still to validate. A red dot marks a field that goes
  nowhere.
- Above the desk, a counter for each state, **Only the open ones** to hide the
  certain entries, and **Search…**. When the mapping breaks a rule of the
  mapping grammar, a warning such as **3 problems of the contract** appears;
  hovering over it lists the problems.
- At the side, **Selected entry** shows what you have clicked: a line, a field,
  an arrival or a relation.

3 · Connect a field
-------------------

#. Drag the dot of a field onto an arrival. A new connector is born **to
   validate**.
#. Or press **Connect to…** on the field. A selector opens with the classes of
   the Extended Matrix, its qualia, the classes of CIDOC-CRM, CRMarchaeo, CRMsci,
   CRMdig, CRMinf and CRMgeo, HDT-O and DLN, and the properties of the CIDOC
   family. Search by code (E22, AP11, P2), by name or by words of the
   definition, in English or in Italian, and press the arrival you want.
#. A field already connected shows **+** instead: it gives the field one more
   arrival, the same value written a second time.

A CIDOC property is the link of an entity, so it does not stand alone: connect
the field to a class first, then choose its property. A field that should not
enter the graph is excluded: select it and press **It does not travel
(exclude)**.

A click on an arrival reads the desk backwards: its connectors and their fields
light up, and **Selected entry** lists the **Entries that arrive here**, each of
which selects its own connector.

4 · Discuss an entry
--------------------

Click a line to select its connector. **Selected entry** shows the field of the
source, its arrival and an example value.

#. To correct the arrival, press **Change arrival…**; to add one, **Another
   arrival…**; to take it away, **Remove the connector**. Each change leaves a
   note that says who made it and when.
#. Under **State**, choose **certain**, **uncertain**, **to validate** or
   **missing**. **certain** closes the open notes of the entry; another state
   adds a note with it.
#. Under **Notes and doubts**, write a note, choose its state, tick **open
   doubt** if it is a question still open, and press **Add**. **Close** closes a
   note and keeps it, with the date it was closed.
#. Under **Transformations**, say how the value is read: the **vocabulary** its
   terms belong to, the **unit** of a measure, the column of the **date**, or
   the separator of a **division of a text**.

The notes are signed with the identity set in EMStudio (**You write as**
followed by the name). **Notes of the file** holds the notes about the mapping
as a whole.

**Export for the table** writes a printable page in English with the uncertain,
to-validate and missing entries and their notes, to bring to a meeting with the
people who know the source.

5 · Check the relations
-----------------------

The band **Relations** below the desk lists how the entries of the source are
bound to one another, and what each binding becomes in the graph. Each row shows
on the left what the source says: a voice of a relation table (such as
«Covers» in a recording sheet), a column, a relation of values, or a link
between the records of an XML. On the right it shows the arc of the Matrix that
the relation makes, with its reading:

- **is_after**, read «is after»: the unit that states the relation is the more
  recent;
- «is before» (the source's wording): the Matrix writes **is_after** from the other unit;
- «same time»: the two units have no order in the Matrix;
- «no arc in the Matrix», when the relation does not order the units.

Beside the arc, in grey, stands the edge of the graph that the relation
writes. When you select a row, **Selected entry** repeats the arc in the line
**in the Matrix**.

#. To change what a relation becomes, press **⇄** on its row, or **Change
   arrival…** in **Selected entry**, and choose an edge of the Extended Matrix or
   a CIDOC or CRMarchaeo property.
#. A voice of a relation table keeps the edge its table gives it: what you
   choose there is written as a proposal to validate, in a note on the voice.

The band has its own search field, and so has the column of the arrivals.

6 · Compose the label of the units
----------------------------------

When nothing is selected, **Selected entry** shows **Label of the units**. The
label makes a unit unique, which matters in Blender and in large scenes; every
datum of the row stays in the graph as nodes, and nothing is ever read back from
the label.

#. Press **Add a part…** and choose a column, **fixed text…**, or **site code
   (given at import)**.
#. Set the **Separator** between the parts. A part can be **glued to the one
   before**, written in upper or lower case, or padded with zeros. **Take the
   part away** removes it.
#. Check the result under **On three rows of the example**. Write a code in
   **Site code for the preview** to see the labels with it.

A part that is empty on a row falls with its separator. The mapping keeps the
place of the site code, not the code itself: the import asks for it once (see
:doc:`read-a-table-through-a-mapping`).

7 · Preview the result
----------------------

At the bottom of the window, **Preview · first 3 rows of the example** shows the
first rows of the example as the mapping makes them. Press **Show** to draw a
small graph, and **Again** after a change. **Show the triples** shows the
triples that the same rows make. Beside it, **Coverage of the example** says how many
fields have a connector and how many go nowhere.

8 · A package of records
------------------------

An XML source often holds several kinds of record in one tree, for example an
object and the digital resources that describe it. Its mapping is a package: one
part for each kind of record, and links between the records. The editor opens a
package record by record: on the left, each record is a branch that folds, with
its key and its label, and the fields of the record below it. The links between
the records appear in the band **Relations** as rows marked **XML**, and their
edge is changed with **⇄** like any other relation.

9 · Save in the package
-----------------------

Mappings shipped with s3Dgraphy, or with a profile of a community, live in a
package. When the file open is a copy of a package's file, kept somewhere else,
the top bar says **copy outside the package**, and hovering over it names the
package's file.

#. Press **Save in the package**.
#. Confirm. What is on screen wins where both files have an entry, and what only
   the package has is kept. When the package carries entries that the copy does
   not have, EMStudio lists them first and asks before joining the two.

From then on the editor works on the package's file. A file opened and saved
without changes comes back exactly as it was.

Two mappings side by side
-------------------------

**Side by side** opens a second mapping editor, **Mapping editor · second**,
beside the first, so that two mappings, or two versions of one, can be compared.

What you get
------------

A mapping file that says, field by field, where the source arrives in the
Extended Matrix, with the state of each entry and the discussion that led to it.
The import applies it as it is, and the file travels with its notes to whoever
reads the same source.

See also
--------

- :doc:`read-a-table-through-a-mapping`, to import a table with the mapping.
- :doc:`/explanation/vocabularies`, for the vocabularies a transformation can
  name.
- :doc:`/reference/windows`, for the other windows.
