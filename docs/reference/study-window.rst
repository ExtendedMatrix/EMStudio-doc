.. _study-window:

The Study window
================

*What is this graph?* The Study window describes the whole graph, not one of its
nodes. From the top: the study as the frame of the work, what the graph window
looks at, the identity card, the study with its place and its heritage, the
studies of the file, the heritage it is about, its bibliography, a dashboard
computed from the graph and, folded at the bottom, the file: the graph's own
facts and its position on the map and in its reference system. It is the
window of the **Study setup** workspace.

The panel shows labels and values. Each explanation stands behind a **?**
beside its label or its heading: rest the pointer on it, or click it to keep it
open. The same sentences are collected on this page.

The study is born with the file
-------------------------------

A file that has a title or a code and no study gets its study when it opens,
with that title and that code. A green line at the head of the window says
**The study was born with this file:**, with where the title and the code come
from, and adds that the authors and the date are proposed from the graph, to
confirm. **Undo** takes the study back, as one step, and the file stays as it
was opened. A graph without a study says **This graph has no study.**, and
**Make the study be born** creates it with the graph's title and code, if
it has them (one step, undoable).

Sections and search
-------------------

Every section has a triangle in front of its heading: a click closes it, another
opens it. EMStudio remembers which sections you closed, and keeps them closed
the next time.

The search field in the window's head filters the panel while you type: it keeps
the sections whose heading matches and, inside the others, the fields whose
label, value or explanation matches. A closed section that matches opens while
the search lasts. Empty the field, or press **Esc**, and the panel is as you
left it.

The study
---------

The first section is the study as the frame of the work, read from what the
graph already says:

- its **title**, a click away from the field that writes it;
- its **question**, the question the study sets out to answer: **Write it**,
  or **Edit**, and **Save**. When the description of the study already holds
  it, the section quotes it under **In the description:**, with
  **Use it as the question**;
- its **object**: the heritage entity confirmed, or the candidates the graph
  proposes, each with **Confirm**;
- its **author**, proposed from the graph's authors until it is confirmed;
- its **facets**: the chips Matrix, Graph and HDT. A click on a chip makes the
  graph window of the workspace look through that facet;
- **born from**: the door of the start screen the study came from, with
  **Reopen as it was born**, or **Choose a door…** for a study born before
  the doors (see :doc:`doors`).

A study born from a door also shows its **Starting inventory**: the materials
the person said they had, each marked *brought in* or *to bring*, and
**+ add a material**.

Looked at as
------------

When a graph window of the workspace looks through a facet (see the row
**Look as:** in :doc:`windows`), the section **Looked at as:** followed by the
facet says what that facet holds. For the Matrix, the units of each epoch and
those in no epoch yet; for the Graph, the nodes of each family. Each number
selects those nodes.

Identity card
-------------

The **identity card** reads back the fields of the study written further down:
title, code, authors, date, kind, language, place, main heritage, project and
twin. Click a line to reach the field that writes it. The language is chosen on
the card itself.

The study, its place, its heritage
----------------------------------

Every study has a place — the site, written once, which is what makes eight
campaigns at one site findable together. A heritage asset is a further step,
taken only when the heritage is recognised: naming it lets other people find
your work next to theirs. Not knowing yet is normal: leave it, keep digging, and
say it later.

Code of the study
   The study's short code: the prefix Blender re-attaches the proxies by, so
   once written it does not change by itself. A study born without one gets a
   proposal (the site's initials and the year), marked until you confirm it or
   write your own. A code already written is changed with **Change…**, beside
   the field, which says its two effects first.

Author(s) and Date
   While nobody has written them, the graph's authors and the file's newest
   date are proposed in orange, *to confirm*. They are written only when you
   press **Confirm**, or type over them.

The thing in the world
   A heritage entity is not declared here by a tick: it is confirmed among the
   candidates of the section **The thing (HDT)** below. A file that already
   declares one says **The thing in the world (HC1) this file already
   declares:**, with its name, its authority, the whole it is part of and its
   twin, and **Take the declaration back…**, which asks first.

The project
   Free text, and deliberately so: the authority files behind the fields above
   answer «where», «when», «what kind» and «who», and a research project is
   none of those. Hanging it on the nearest one would make it look resolved. A
   project register (CORDIS, ROR, a grant DOI) needs a facet of its own first.

Studies of this file
--------------------

The main study of the file and its specific studies. The em.json is the main
study (the monument, the collection); a graph of the file may carry a specific
study (a block, a piece), tied to the main one, with the number of units it
studied. A click on a graph opens it.

The thing (HDT)
---------------

An HDT is a heritage digital twin: the thing in the world (HC1) the study is
about, and its twin (HC2). A study can concern several; at least one can be
indicated here.

When one is indicated, the section says its name and the state of its twin.
When none is indicated yet, it lists the candidates the graph proposes, each
with the reason and **Confirm**; with no candidate, it says
**None indicated yet.**

The search in the ECCCH catalogue and the door to the chain of the files (DTC)
are in the **Shelf** window, in the Archive workspace: that is where the search
of data and metadata in other repositories will stand. The ECCCH catalogue is
not connected yet: its button is there, greyed, with its reason in the tooltip.

Bibliography of the study
-------------------------

Two lists. **Cites** is the literature of the study, each entry with its
annotation: why that text matters for this study. **Produced** is what the
study created, its publications and its datasets. **Add an entry…** chooses a
publication or a document of the graph, or writes a new one, with its
citation, its DOI or URL and its annotation. The annotation belongs to the
link, not to the document: the same publication can say different things here
and elsewhere. **Remove** takes an entry out of the list; the document stays in
the graph.

Dashboard
---------

The **dashboard** is computed from the graph; nothing is written there. Every
number leads to what it counts: a click selects those nodes, or opens the panel
that explains them.

Its rows say the consistency of the graph (its units, epochs and documents),
its chronological arc, its 3D coverage, the linked studies (the graphs open
beside this one, the studies of the same project), and the rows below.

Health of the paradata
   One small badge per rule of the warnings, with its icon: the triangle counts
   the warnings, the dot the notes, the last number the nodes concerned. The
   name of the rule is in the badge's tooltip.

Who wrote in the graph
   The people whose signature is on the nodes: who created them, who changed
   them. The test identities of the development stack (``Dev User``,
   ``Test editor A``, ``Test editor B``, and the former ``Editor Uno`` and
   ``Editor Due``) are nobody: they are left out of the list,
   and one grey line says how many nodes they signed. A signature already in
   the file is never rewritten.

Contribution
   One bar per author: the full part counts the nodes born by that person's
   hand, the light part the nodes that person changed. When the signatures
   carry dates, a second chart shows the same month by month. A click on a bar
   selects that author's nodes.

Completeness
   How much of the graph is complete, one bar per respect. Units with an
   epoch; units with a proxy (from the 3D Space); units with a document (the
   chain of the paradata, property → extractor or combiner, reaches a
   document); units without warnings; epochs with a date. A click on
   the percentage selects what is missing.

US properties
   The bar of **Completeness** that measures the properties of the units on
   the boxes of the US sheet: how many of the boxes the units fill. Under it,
   one line for each box, with its share; **without**, preceded by a number,
   selects the units that lack that box.

The file
--------

The last section, **The file**, is folded the first time the window opens. It
holds the graph's own facts: its name, identifier and code, its defaults, its
position on the map and its georeferencing.

Graph and its defaults
~~~~~~~~~~~~~~~~~~~~~~

Code
   The graph's code names its proxies' folder (``proxies/<code>/``) and
   prefixes Blender's objects (``<code>.US1``). There is one code, shown in the
   window's title, on the identity card, in this row and in the study's field.
   When the file carries it only as a former EM-ID, or in its header, EMStudio
   shows it marked «from the file's former EM-ID» or «from the file's header»,
   and the study is born with it when the file opens (see *The study is born
   with the file* above), with a title: the graph's readable name (never its
   id nor the file's name), else the title in the file's header. With nothing
   to propose, the title field of the study stays empty and asks for a title.
   **Change…** changes a code with its two effects (the proxies' folder and
   Blender's objects).

Author (default)
   Propagative default (graph-scope AuthorNode): nodes with no author of their
   own, of their epoch or of their activity inherit this. Distinct from the
   Author(s) of the study, above.

Licence (default)
   Graph-scope LicenseNode. Inherited by nodes with no more-specific licence.

Embargo (default)
   Graph-scope EmbargoNode. Inherited by nodes with no more-specific embargo.

Site position and georeferencing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Site position (map)
   A point on the map for the whole graph — not the 3D shift (GeoPositionNode),
   which is the scene's origin.

Georeferencing
   The shift is the origin of the scene's metres in the CRS: it may lie outside
   the monument. The pin on the map (Site position, above) is where the site is
   — the models' centre, not the shift.

The reference system's line
   Under the fields, the name of the CRS read from PROJ, the accuracy of the
   operation to WGS 84 and the declared operation, if any. Behind its **?**:
   which operation PROJ uses to WGS 84 at the shift, with its accuracy; and,
   when the graph declares one (for example ``EPSG:1645``), that the tilesets in
   true ECEF and the globe use it in place of PROJ's choice.
