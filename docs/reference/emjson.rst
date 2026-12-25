.. _reference-emjson:

The em.json file
================

*What EMStudio's file holds, and how it follows the em.json specification.*

An **em.json** file holds the work of an Extended Matrix study: the stratigraphic
units and their relations in time, the sources and the reasoning behind every
reconstruction (the paradata), the 3D models and documents they refer to, and the
way the whole is drawn. It is the file that EMStudio opens and saves, and the same
file that EM Tools for Blender, Heriverse, the StratiGraph node and the s3Dgraphy
library read and write. The extension is ``.em.json``; ``.emj`` is read as the same
thing, and the desktop application registers itself as the editor of ``.emj``
files.

The format has a written specification, separate from any one program:
*em.json — the Extended Matrix document format*, version 1.1 (Release, 25 October
2026), edited by Emanuel Demetrescu (CNR-ISPC), published at
https://w3id.org/extendedmatrix/spec/em-json/ with the DOI
`10.5281/zenodo.23642465 <https://doi.org/10.5281/zenodo.23642465>`__. This page
is the reader's map of the file as EMStudio 1.6 uses it; the specification is the
norm.

A container of graphs
---------------------

An em.json file is always a **container**: a header and one or more **graphs**.
A study graph is one Extended Matrix, the units of a site, a trench or a building
with their epochs and their paradata. A project with several trenches, or several
readings of the same site, holds several study graphs in one file, and EMStudio
opens them all: the Outliner lists them under the file.

Three special members of the container are graphs too, recognised by a marker in
their data and never by their name:

* the **shelf**, what the study shares among its graphs: authors, licences,
  documents used by more than one graph;
* the **documentation**, how the digital objects were made: the acquisitions, the
  transformations and the resources they concern (the digital transformation chain, DTC);
* the **periodizations**, the shared measures of time, each with its horizons (a
  label, a start, an end, a colour).

A node that belongs to several graphs keeps one identifier everywhere, which is
why ``File ▸ Integrate into this file…`` can merge two files by identifier,
without a server. A relation between a unit of one graph and a unit of another is
a **link**, kept in the graph where it starts.

An older file holding a single graph, written in the flat form of 1.0, opens as a
container of one graph.

Main study, sub-studies and parallel graphs
-------------------------------------------

An em.json is one **main study**: a site, a monument, a collection. Its study
node lives once, in the shelf. A graph of the file may carry a **sub-study** of
its own, a block of the monument or a piece of the collection, whose study node
is tied to the main one by the relation *includes study* (``includes_study``,
from the main study to the sub-study).

A member graph says what it is in its own section, never in the data of a node:
``graphs.<id>.data.em_kind``. The value ``element`` is a movable thing studied on
its own, a block, a statue or a find; ``site`` is a site.
``File ▸ New project ▸ New object…`` writes a file with one graph of kind
``element``; ``File ▸ New project ▸ New collection…`` writes a file whose header
says ``"kind": "collection"``, with one graph for each piece, each a sub-study
of the collection.

In the graph of the monument, a movable thing studied in a graph of its own is
one special find tied to the root of that graph by a link *equals*. When the
element lives in **another em.json**, the reference is kept in
``graphs.<id>.data.external_links``: when that file is not open, EMStudio says
whether it has a read-only copy of the element or whether the element is
missing.

The gestures between the graphs of one file, such as **Move to another graph…**,
**Extract to a parallel graph…**, **Gather with…** and **Share with the other
graphs…** (for the epochs), keep the identifiers: a relation cut between two
graphs becomes a link, and one **Undo** puts everything back.

Nodes, edges, paradata
----------------------

A **node** has an identifier, a type and, when it needs them, a name, a
description and the fields its type declares. An **edge** has an identifier, a
type (the relation), a source and a target in the same graph, and may carry facts
about itself. The most useful of these says where an edge of relative chronology
comes from: *derived* from the physical relations, written by a person, or
*imported* from another program's file.

The types of nodes and edges and their fields are not listed by the format. They
belong to the **EM datamodel**, which grows at its own pace and maps onto CIDOC
CRM and its extensions; every file says which versions of the datamodel it
follows. A reader that meets a type it does not know keeps the node and its type,
so that saving the file again loses nothing.

The reasoning is part of the graph: a property of a unit is a node, and so are the
extractor that read it from a source, the combiner that put several extractors
together, and the document it comes from. Anyone who reads the file can follow a
reconstruction back to its sources.

A graph is placed in the world by its **geo-position** node: the coordinate
reference system (an EPSG code) and the shift that brings the local coordinates
of the 3D scene to it. 3D models, images and documents are **resources**,
referenced by their address and their digest, and never embedded in the file.

The layout
----------

How a graph is drawn, the position of each node, the rows of the epochs, the
folded groups, is kept in the file but can always be computed again. Each graph
keeps its own layout. The file also carries a copy of the active graph's layout,
for readers that know only one graph.

The header and the two version numbers
--------------------------------------

The header says what the file is, which program wrote it last, and which
datamodel versions it follows; it may carry the study's title, description and
visibility. Two numbers answer two different questions:

* the **version of the form** (``header.version``, *major.minor*) says which form
  of em.json the file has. A reader refuses only a major version it does not
  know and reads every minor version of its own. The container written before the
  specification is 1.0, the container as specified is 1.1, and every reader of
  1.0 reads 1.1;
* the **schema version** (``header.schema_version``, a whole number) grows when the
  content changes in a way a migration may need to know.

A third, independent number is the **version of the work**, at the top of the
file: it counts the revisions of the study itself, with a digest of its content.
``File ▸ Pin version…`` freezes the project at that point as a citable snapshot,
the stable thing that a DOI minted by the Catalog points at.

The header may also keep where the study started from, in ``header.em_path``:
the choice made in **What do you want to do today?** (the door), the materials
the study had at the start (its **Starting inventory**), each *to bring* or *brought in*, and the
facets the study looks through. It is metadata of the container, never a field
of a node.

A file that uses the types or vocabularies of a community package declares the
package in the header (its identity and the version the file was written with).
EMStudio writes this declaration when the file uses an installed package; a
reader that lacks the package still opens the file.

The colours in the file
-----------------------

A file can carry, apart from its graphs, the **colour schemes** used to colour
the proxies in the Space by the value of a property. They live in a section of
their own, ``presentation``, which touches no node and no edge, and the version of
the work ignores it: a way of looking is not a new version of the study.

Each scheme is exactly a ``.emc``, the colour file of EM Tools and EMStudio, with
its name; for each graph the file names the scheme in use. A short example:

.. code-block:: json

   "presentation": {
     "colour_schemes": {
       "material": {
         "metadata": {"property_name": "material"},
         "color_mapping": {"white rock": [0.0, 0.376, 0.0, 1.0]}
       }
     },
     "active_colour_scheme": {"GT16": "material"}
   }

In EMStudio the schemes of the file are managed in the **Colours** window (the
**Colours ▾** of the Space, or ``Settings… ▸ Colours``), under
**In the file**: **Keep in the file…** stores the scheme on screen, **Import into
the file…** takes ``.emc`` files in, and **Expel to a folder…** writes one
``.emc`` per scheme. ``File ▸ Take the colour schemes out of the file…`` takes the whole section out after
showing what goes; the graphs stay as they are, and one undo brings it back.

The vocabularies in the file
----------------------------

A value chosen from a controlled vocabulary is kept twice: the **code** of the
term, the same in every language, and the **label** written when it was chosen,
with its language, its vocabulary and the vocabulary's version. A reader that has
the vocabulary shows the label in its own language; a reader without it shows the
saved label.

The file also **declares** the vocabularies its values use, as a document
declares its fonts, in a section ``vocabularies``: which vocabulary, which
version, its licence, and how many of its terms are used. The section is written
again at every save, and only when some value carries a code. The vocabularies
themselves are installed on the machine, not in the file (see
:doc:`/reference/file-locations`).

The site, its footprint and its GIS layers, the colour schemes and the
vocabularies are described in the Editor's Draft of em.json 1.2, a minor and
additive version: a reader of 1.1 reads these files as they are.

What EMStudio keeps out of the file
-----------------------------------

The arrangement of the workspaces, the windows, the theme and the other
preferences belong to the machine, not to the study, and stay out of em.json
(see :doc:`/reference/file-locations`). Two people who open the same file each
see it in their own arrangement.

.. seealso::

   :doc:`/explanation/two-tier` for the projection of em.json to RDF, and
   :doc:`/reference/export-formats` for the files EMStudio writes besides
   em.json.
