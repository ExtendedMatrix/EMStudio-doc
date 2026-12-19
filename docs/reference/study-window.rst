.. _study-window:

The Study window
================

*What is this graph?* The Study window describes the whole graph, not one of its
nodes: the identity card of the study, a dashboard computed from the graph, the
heritage it is about, its bibliography, the graph's own facts, its position on
the map and in its reference system, and the study's place and project. It is
the window of the **Study setup** workspace.

The panel shows labels and values. Each explanation stands behind a **?**
beside its label or its heading: rest the pointer on it, or click it to keep it
open. The same sentences are collected on this page.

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

Identity card and dashboard
---------------------------

The **identity card** reads back the fields of the study written further down:
title, code, authors, date, kind, language, place, main heritage, project and
twin. Click a line to reach the field that writes it. The language is chosen on
the card itself.

The **dashboard** is computed from the graph; nothing is written there. Every
number leads to what it counts: a click selects those nodes, or opens the panel
that explains them.

Health of the paradata
   One small badge per rule of the warnings, with its icon: the triangle counts
   the warnings, the dot the notes, the last number the nodes concerned. The
   name of the rule is in the badge's tooltip.

Who wrote in the graph
   The people whose signature is on the nodes: who created them, who changed
   them. The test identities of the development stack (``Dev User``,
   ``Editor Uno``, ``Editor Due``) are nobody: they are left out of the list,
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
   document); units without warnings; epochs with a date. In the lab build,
   with the works enabled, one more bar counts the units in a work. A click on
   the percentage selects what is missing.

HDT of this study
-----------------

An HDT is a heritage digital twin: something recognised as heritage. A study
can concern several; at least one can be indicated here (the thing in the world
and its twin, further down).

When none is indicated yet: write the thing in the world below, then create a
provisional twin or look for one in the register of the node.

The search in the ECCCH catalogue and the door to the chain of the files (DTC)
are in the **Shelf** window, in the Archive workspace: that is where the search
of data and metadata in other repositories will stand. The ECCCH catalogue is
not connected yet: its button is there, greyed, with its reason in the tooltip.

Graph and its defaults
----------------------

Code
   The graph's code names its proxies' folder (``proxies/<code>/``) and
   prefixes Blender's objects (``<code>.US1``). There is one code, shown in the
   window's title, on the identity card, in this row and in the study's field.
   When the file carries it only as a former EM-ID, or in its header, EMStudio
   shows it marked «from the file's former EM-ID» with a button **Confirm**:
   one click writes it as the study's code (one step, undoable). With no study
   yet, the study is born with that code, and with a title: the graph's
   readable name (never its id nor the file's name), else the title in the
   file's header. Before the click the title field shows that proposal, marked;
   change it there before or after. With nothing to propose, the field stays
   empty and asks for a title. **Change…** changes a code with its two effects
   (the proxies' folder and Blender's objects).

Author (default)
   Propagative default (graph-scope AuthorNode): nodes with no author of their
   own, of their epoch or of their activity inherit this. Distinct from the
   Study Author(s) below.

Licence (default)
   Graph-scope LicenseNode. Inherited by nodes with no more-specific licence.

Embargo (default)
   Graph-scope EmbargoNode. Inherited by nodes with no more-specific embargo.

Site position and georeferencing
--------------------------------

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
   write your own.

This study is about a recognised heritage asset
   Tick it only for heritage recognised as such, with an identity of its own
   (the Colosseum, not a wall in a trench). A site is a place, written above;
   it does not become a heritage entity by being named.

The project
   Free text, and deliberately so: the authority files behind the fields above
   answer «where», «when», «what kind» and «who», and a research project is
   none of those. Hanging it on the nearest one would make it look resolved. A
   project register (CORDIS, ROR, a grant DOI) needs a facet of its own first.
