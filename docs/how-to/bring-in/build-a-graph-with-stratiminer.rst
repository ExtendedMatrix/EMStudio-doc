.. _how-to-bring-in-build-a-graph-with-stratiminer:

Build a graph from a folder with StratiMiner
============================================

*Build a graph from a folder of sources through a table you can open and check.*

Excavation diaries, reports, lists of units: when a study has its sources but no
graph yet, **StratiMiner** builds one. It works in two halves joined by a table.
The first half produces ``em_data.xlsx``, the table of the Extended Matrix with
its sheets of units, epochs and claims; you can write it by hand, or have an AI
model draft it from the folder of sources. The second half turns the table into
a graph, always in the same way: the same table gives the same graph. The AI
writes only the table, which you open and correct before anything enters a
graph.

Before you start
----------------

StratiMiner needs no open graph. To draft the table with AI, an AI provider and
its key must be set in ``Settings… ▸ Advanced``, under **AI provider** (see
:doc:`/reference/settings`).

StratiMiner uses the provider chosen there, not the model. The model chosen in
**Model (empty = the provider's default)** or in the list **Models offered**
writes the narrative drafts; for the extraction, EMStudio's service asks the
provider for its model for that harder task. When the provider is a StratiGraph node, the node chooses the model
by its role.

Open StratiMiner
----------------

Choose ``File ▸ Bring in…`` and its fourth choice, **A folder of unstructured
sources, with StratiMiner…**. With nothing open, the empty canvas offers the
same panel through the link **build one from your sources**; the command search
(:kbd:`F3`) finds it as **StratiMiner**.

.. image:: /_static/screens/dialogs/stratiminer.png
   :alt: The StratiMiner window: how the em_data.xlsx table is made, by hand or with the AI, and the Graph creator that turns it into an em.json.

The panel asks first **How do you have the em_data.xlsx table?**

- **I make it by hand**: fill the sheets yourself, then go to
  :ref:`stratiminer-graph-creator`.
- **I generate it with the AI, from messy data**: follow the steps below.

Draft the table with AI
-----------------------

#. In **Source folder**, give the folder that holds the sources.

   .. tab-set::
      :sync-group: platform

      .. tab-item:: Desktop
         :sync: desktop

         Press **…** and choose the folder in the system dialog: its full path
         is filled in.

      .. tab-item:: Web
         :sync: web

         Press **…** to choose the folder: the browser gives only its name.
         Complete the field with the full path of the folder as EMStudio's
         service sees it.

#. In **Output language**, write the language the table should be written in,
   or leave the field empty to keep the language of each source.
#. Choose one of the two ways.

   - **Generate em_data.xlsx (AI)**: EMStudio's service sends the sources to the
     AI model and writes the workbook. It reads text files, and PDFs that carry a
     text layer; it always lists the files it could not read, and why. A scanned
     PDF without text is reported as such.

     When the provider is a StratiGraph node and the node would answer with a
     service that leaves its ecosystem, EMStudio first asks **Send to a third
     party's service?**. The window names the service and where it runs, and
     says whether material of the study is under embargo and who deposited it.
     **Cancel** is the default, and nothing is sent; **Send** gives your yes and
     the extraction starts. The yes holds until the session closes, only for
     that node, that service and that study, and it is asked again if the
     material under embargo changes.
   - **Copy prompt for Cowork**: the prompt is copied, to be run in a
     Cowork session that can read the folder. This is the way for scans and for
     every file the first way reports as unread. When the browser refuses the
     clipboard, the prompt appears in a field below, with **Save the prompt to a
     file…**.

#. When the AI way has finished, the path of the new ``em_data.xlsx`` is already
   in the field of the **Graph creator**. Open the workbook in your spreadsheet
   program and review it: the units, their epochs, the relations between them.

.. _stratiminer-graph-creator:

Turn the table into a graph
---------------------------

#. Under **Graph creator · em_data.xlsx → em.json**, give the path of the
   table, or press **…** to choose it.

   .. tab-set::
      :sync-group: platform

      .. tab-item:: Desktop
         :sync: desktop

         The system dialog fills in the real path of the workbook.

      .. tab-item:: Web
         :sync: web

         The chosen workbook is copied to EMStudio's service, and the field
         receives the path of that copy.

#. Press **Transform into em.json**. The **Mapping editor** opens with the table
   as its source, read as **None: an EM table**, with **A new graph** and
   **Written into the graph** chosen. A line at the top says that the rows are
   **StratiMiner's proposals**.
#. Press **Apply**.

This **Mapping editor** reads the table as it is, with no mapping. It is a
different window from the editor of a mapping file, ``File ▸ Import ▸ Mapping
editor…``, which writes the mapping a table is read through (see
:doc:`edit-a-mapping-file`).

What you get
------------

The graph opens as a new graph in the workspace, beside the graphs already open,
named after the workbook. The **Log** sums up what the table produced and lists
its warnings. The data drafted by AI stay among the warnings of the graph until
a person verifies them, so the review continues inside EMStudio.

Save the graph with ``File ▸ Save As…`` to give it its em.json. The source folder
and the table stay where they are, and you can run StratiMiner again on a
corrected table.

See also
--------

- :doc:`read-a-table-through-a-mapping`, to bring in a table that is not an
  ``em_data.xlsx``, through a mapping.
- :doc:`edit-a-mapping-file`, to write or correct a mapping.
- :doc:`/how-to/stratigraphy/check-the-chronology`, to check the epochs of the
  new graph.
- :doc:`/how-to/narrative/ai-drafts`, for the other use of AI in EMStudio.
- :doc:`/how-to/rooms/third-party-ai-consent`, for the question EMStudio asks
  before the text leaves for a third party's service.
