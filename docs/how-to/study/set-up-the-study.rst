.. _how-to-study-set-up-the-study:

Set up the study
================

*Give the study its title, its question, its authors and its bibliography, and read in the dashboard how complete it is.*

A graph records a study: the campaign, the season, the piece of work it is the
result of. The **Study setup** workspace answers the question *What am I
studying, of which heritage, from which sources?* It is the first tab of the
workspace bar. On the left, the **Study** window describes the study; in the
centre, a **Graph** window shows the **Paradata graph**, one node for each open
graph; on the right, the **Outliner** stands above the **Inspector** (see
:doc:`/reference/workspaces`).

Before you start
----------------

- Open the file of the study (see :doc:`/how-to/files/open-save-recent`). A
  file that already has a title or a code gets its study as it opens.

Open the Study setup workspace
------------------------------

#. Click **Study setup**, the first tab of the workspace bar. Its tooltip
   repeats the question of the workspace.
#. Read the line at the head of the **Study** window:

   - a green line, **The study was born with this file:**, says that the study
     has just been created from the graph, with where its title and its code
     come from, and that the authors and the date are proposed from the graph,
     to confirm. **Undo** takes the study back as one step, and the file stays
     as it was opened;
   - **This graph has no study.** means that the graph had neither a title nor
     a code. Press **Make the study be born**: the study is created, with the
     graph's title and code if it has them, as one step of ``Edit ▸ Undo``.

.. image:: /_static/screens/workspaces/study-setup.jpg
   :alt: The Study setup workspace on Templu Mare: the Study window on the left with the green line «The study was born with this file:», the Paradata graph in the centre, the Outliner above the Inspector on the right.

The search field in the head of the window finds a section or a field by its
name, its value or its explanation; the triangle in front of each heading folds
a section, and EMStudio remembers it the next time.

Give the study its title and its question
-----------------------------------------

The first section, **The study**, is the frame of the work, read from what the
graph already says.

#. Click the label **title**: the window goes to the field **Title**, in the
   section **The study, its place, its heritage**. Until the
   study exists, the field shows the graph's name, marked as a proposal. Write
   the title you want, for example *Aiano, 2026 campaign*.
#. Beside **question**, press **Write it**. Write the question the study sets
   out to answer and press **Save**. **Edit** changes it later.
#. When the description of the study already holds a question, the section
   quotes it under **In the description:**. Press **Use it as the question**
   to take it as it is.

Confirm the authors, the date and the code
------------------------------------------

While nobody has written them, the graph's authors and the newest date of the
file are proposed in orange, marked **to confirm**. A proposal is never written
into the graph by itself.

#. In the section **The study, its place, its heritage**, read **Author(s)**
   and **Date**.
#. Press **Confirm** to write them as they are, or type over them: what you type
   is written.
#. A study born without a code gets a proposal for its **Code**, the site's
   initials and the year, marked **proposed**. Press **Confirm** beside it to
   keep it, or write your own. The code is the prefix by which Blender
   re-attaches the proxies: once written, it changes only with **Change…**,
   which says first what changing it does.

The **Identity card**, higher in the window, reads back these fields in order:
title, code, authors, date, kind, language, place, main heritage, project and
twin. Click a line to reach the field that writes it. The language of the
study is chosen on the card itself.

Add the bibliography
--------------------

The section **Bibliography of the study** keeps two lists apart: **Cites**, the
literature of the study, and **Produced**, what the study created, its
publications and its datasets.

#. Under **Cites**, open **Add an entry…**.
#. In **Entry**, choose a publication or a document already in the graph, or
   **A new entry (write it below)**. For a new entry, write its **Citation**
   and its **DOI or URL**.
#. Write the **Annotation**: why this text matters for this study. The
   annotation belongs to the link, not to the document, so the same
   publication can say different things here and elsewhere.
#. Press **Add**.

Under **Produced**, **Add an entry…** works in the same way; a new entry
there also has its **Kind**, **Publication** or **Dataset**. **Remove** takes
an entry out of its list; the document stays in the graph.

Read the dashboard and the completeness
---------------------------------------

The **Dashboard** is computed from the graph; nothing is written there, and
every number leads to what it counts.

- **Consistency**, **Chronological arc**, **3D coverage** and
  **Linked studies** sum up the graph: its units, epochs and documents, the
  span of its dates, how much of it the 3D Space covers, the studies open
  beside it.
- **Health of the paradata** shows one badge for each rule of the warnings.
- **Who wrote in the graph** and **Contribution** show who created and who
  changed the nodes; a click on an author's bar selects that author's nodes.
- **Completeness** has one bar for each respect: **Units with an epoch**,
  **Units with a proxy**, **Units with a document**, **Units without
  warnings**, **Epochs dated** and **US properties**, the boxes of the US sheet
  that the units fill.

#. Read the bars of **Completeness**.
#. Click the percentage of a bar: EMStudio selects what is missing, for example
   the units with no epoch, and the other windows show them.
#. Under **US properties**, each box of the sheet has its line; the number
   before **without** selects the units that lack that box.

What you get
------------

A study that says what it is: its title and its question, its authors and its
date confirmed, its code, the literature it cites and what it produced, all
saved with the em.json. The dashboard tells, at any moment, how far the graph
is from complete, and leads to what is missing.

See also
--------

- :doc:`/reference/study-window`, every section of the Study window, and the
  sentences behind its **?**.
- :doc:`/reference/workspaces`, the arrangement of Study setup.
- :doc:`/reference/doors`, the start screen, and the door a study is born
  from.
- :doc:`/explanation/one-file-many-studies`, for the main study of a file and
  its specific studies.
