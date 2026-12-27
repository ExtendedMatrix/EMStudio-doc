.. _reference-inspector:

Inspector
=========

*What the Inspector shows of the selection, section by section.*

The **Inspector** answers one question: *what is the selection?* It shows the
node you selected in any window — a unit in the Matrix, a document in the
Outliner, a model in the 3D scene — and lets you change what belongs to it. With
nothing selected it says **Select a node to inspect it**. What belongs to the
whole graph (its name, its metadata, the site) is in the **Study** window, and the
graph's own node shows the same facts in the Inspector when you select it.

.. image:: /_static/screens/windows/inspector.jpg
   :alt: The Inspector showing SU001: its type, its other names, two warnings, the description, the media, continuity and the epochs it lives in.

The Inspector draws only the sections that concern the selected node. A
stratigraphic unit, an epoch, a document, a model and a property each show a
different set, in the order below.

The head of the node
--------------------

At the top, on one row: the node's type, its name, and for a node that has one
its colour. A model shows a readable name under its technical one. The description follows,
and under a text that the study can translate, the row of its languages. Then the
elements that the Extended Matrix datamodel declares for the type, such as the
genre of a unit or the definition of a concept, each read in the interface's
language. A property shows its **Value**; its readable name is in its type,
**property · Absolute Position**, and the field above is its technical name,
written once. A model that is a tileset says so in its type too.

A property whose values form a closed list of Extended Matrix, such as the
nature of a layer, shows its **Value** as a menu, with the values in the
interface's language. When the value was written at import from the genre of
the sheet (a USR is a coating, a USM a construction), nobody has chosen it yet,
and a quiet tag says **Proposed from the genre of the sheet** with the genre in
brackets. Change the value, or press **Confirm** to keep it as your choice: in
both cases the tag goes away, and the property carries your editorial stamp.

A unit that has no number yet says so beside its type: **Without number**. It was
recognised and recorded before anyone assigned its number: from a report, from an
oral confirmation, while putting old data in order. EMStudio never invents a
number. A person assigns it, renames the unit and removes the mark. Until then the
unit is among the warnings («unit without a number — assign one») and does not go
to pyArchInit. A unit whose name holds no number at all (X_TOPSOIL) only has a
warning («name without a number — assign one?»): it goes to pyArchInit with its
name.

With **Show node UUIDs (inspector)** turned on in the Settings, the node's
identifier appears under its name.

The two arrows **←** and **→** in the Inspector's bar go back and forward
through the nodes it has shown: a click on a link of the Inspector opens
another node, and **←** brings back the one you were reading. Their tooltip
names the node they go to. They move the Inspector only; the **←** of a graph
window gives back a whole view (its frame, its groups).

No section title carries a «?»: the explanation of a section is the tooltip of
its title, and the explanation of a line is behind the small **i** beside it
(hover it, or click it to keep it open). A **!** beside a button that cannot be
pressed says why.

Editing many nodes at once
--------------------------

A field that several selected nodes share can be applied to all of them: hold
:kbd:`⌘` on macOS, :kbd:`Alt` on Windows and Linux, while you confirm it. A line
under the field says how many selected nodes will receive the change and how many
are skipped because they lack the field. The Log records the change, and one undo
takes it back.

Sections of an epoch
--------------------

An epoch shows its place among the others (move it up or down), then **Time**:
its **Start** and its **End**, each with, right under it, the paradata of that
bound (the reading that gives the year, and the gestures to add one), and the
**Chronology** of the epochs with **Check the chronology** and **Delete and
move its content…**. Then its **Phases** with **Add phase**, and **Phase
bands**, which shows or hides the phases as bands of its swimlane. A phase
shows the epoch it belongs to, and can be moved, or deleted after choosing where
its units go.

Sections of a CIDOC entity
--------------------------

A node that came in as a class of CIDOC CRM or of its family, read from a
record or a catalogue, and that is not yet a node of Extended Matrix, opens with
the card **CIDOC entity**: the name of the class, its identifier (such as
``crm:E57_Material``), **Family:** with the family whose glyph draws it, and the
definition of the class, as the registry publishes it in English.

Under the definition, **Promote to** offers the types of Extended Matrix that
implement the class, and **Promote** turns the node into the type chosen. It is
an act of interpretation: the node keeps its identity, its name and its edges,
and an edge that the new type does not allow becomes a generic connection; the
message after the promotion says how many. An epoch asks its **start** and its
**end** first, because a period read from a catalogue enters the swimlanes only
when a person dates it. When no type implements the class, the card says so,
and the node stays a CIDOC entity, drawn with the glyph of its family.

The same card proposes, for a person, the author of the graph who could be the
same person (see *One person, one node* below).

Sections of a person
--------------------

An author shows **Person**: the given name, the surname and the ORCID iD, each
a field you can change (an iD with a typing error is refused and said).
**Verified** is not typed: it says whether ORCID confirmed the iD, which happens
when the person signs in with ORCID. An AI author shows its **Model** and its
**Prompt**. **Time** says **Birth** and **Death** (for an AI author **Release**
and **Retirement**). A person is not moved through the epochs: when the graph
says in which epochs they act, one line says it.

One person, one node
   A person read from a record (the keeper, the builder, the owner) may arrive
   as a CIDOC entity, *E21 Person* or *E39 Actor*, while the same person is
   already an author of the graph. When the two carry the **same ORCID iD**,
   an import makes them one node by itself: importing with a mapping (and a
   pyArchInit database), or bringing another project's em.json into this one.
   Only what the import brought in is merged, never a node that was already in
   the graph, and the report says it, one line for each: «merged with the
   author X by ORCID». With the **name only** nothing is merged by itself: the
   inspector of the entity proposes «Could be the author X (same name only)»,
   and **Confirm: one person** makes one node.

   The confirmation is recorded as the **editorial stamp** of the author (who
   confirmed, with the ORCID iD of the session, and when: the same
   *Modified by* shown under Editorial) and, in a room, in the room's
   **register** of operations, which keeps who did what and when. The stamp
   is the last hand: a later change of the author replaces it, and the
   register keeps the act.

   When two people in a room turn the same entity into two **different** EM
   types (an author for one, a community for the other), the inspector of the
   node says it in a warning: the copies may disagree about its type, and the
   type is chosen by hand.

Sections of a stratigraphic unit
--------------------------------

Time
   One section for the unit's time. First its **Epochs**: the epochs the unit
   lives in, each with the gestures to move the unit there, extend it there too,
   or take it away. The epochs of a unit are computed from its continuity: a
   real unit lives from its birth until a continuity closes it, and lives on,
   still existing, without one. Then **Start and end**, each marked as its own
   or inherited (see *Own and inherited values* below), and right under the end
   the **Continuity** that bounds it: **End in…** and **Survives until…** close
   or extend the life of the unit in an epoch, with the type of end and the
   source that says so. Last, under the line **Datings (TPQ / TAQ)**, its start
   and end as the s3Dgraphy library computes them through its relations, each
   with where it comes from: written on the node, the limit of an epoch, or a
   date on another unit. Under a dating that a reading gives, the reading
   itself: the extractor, its words, and the document it reads, each a click
   away.

End of the unit
   For the node that marks the end of a unit: the unit it closes, the type of
   end, the epoch and the rule that places it, and its own dating.

Paradata group
   Right above the **Paradata**: the group that gathers the unit's properties,
   with its number of members and a link that shows it in the drawing.
   **Compact the properties** gathers the unit's own properties, with their
   combiners and extractors, into its paradata group and folds it; **Dissolve
   the group** takes back what it did. Each is one step of undo.

Proxy
   Right under the **Paradata**: the unit's proxy in the Space, its file, and the
   command to model it in Blender when EMStudio is linked live with EM Tools.
   Where the link is missing, a **!** beside the command says why (hover it) and
   **Connections…** leads to the connection panel. A unit with no proxy yet says
   so in one quiet line: see :ref:`proxy-not-drawn`.

Open with…
   The tools that know this node: the recording sheet of StratiField (in a room),
   Blender with EM Tools, a Heriverse scene. A tool that cannot open the node here
   is shown with the reason.

Paradata
   The unit's properties, each with the chain that gives its value, in the
   order of the reasoning: under the value, the extractor that read it, the
   place it looked at and the document, ``↑ D.01.24 ← text only ← D.01``; with
   a combiner, the combiner under the value and its readings under it, one per
   line. A click on a name opens that node; the eye beside a document shows the
   passage in the Viewer without leaving the node. A node that holds no
   property and is not a unit (an author, a document) shows no empty
   **Paradata**.

Sections of a reading, a combiner and a property
------------------------------------------------

An extractor shows its **Reading** (the property it gives, the place and the
document) and **Open D.01 in the Viewer**. A combiner shows its **Reasoning**:
**Open D.35 in the Viewer** for each document its readings come from, then the
property it gives and its readings, one per line; the **AI** mark of a reading
made with an AI stays beside it. In **Connections**, a document has the eye
beside its name: the name selects it, the eye opens it in the Viewer. Under
**Data**, **Empty these N fields…** empties at once the fields shown (a second
click confirms; one undo gives them back).

A new property asks first which term of the vocabulary it is. When the
vocabulary expects some properties on the type of its unit (the existence of
a virtual unit, for instance), they come first in the list, under the heading
**Expected for** followed by the type, each marked *expected*: say them
explicitly. Nothing is refused when they are not chosen.

A property shows its chain from the reading up, **↑**: its name and value are
the head's, not said again. A geometry property has no **Position**: its shape
has one. Its chain is titled **How it was made**, the act that made the proxy:
the documents it was modelled on, each with what it is and the eye that opens
it in the Viewer — one document, whose extractor's words are the comment, or
several loaded together in the Space, whose combiner's words are the comment.
In the Outliner the same documents are under the proxy, marked **made on**.

Sections of a document, a resource and an acquisition lot
---------------------------------------------------------

A document says what it is under its description: **Kind**, its medium read
off what it holds (**3D**, **image**, **text (PDF)**, **drawing**) and, when the
document declares it, the metric authority of its placement, such as
**reality-based (survey)**. Under it the strip of its media: a 3D tile names its
model and level (the document's models, not variants of one another). Its
**Time** is one block: the **Dating of the document** (its epoch and its year),
**Acquired** and **Valid until** (when it was made, until when it holds), its
epochs and its start and end. **Extractions from this document** lists every
reading made on it. On an image or a 3D model a reading is a place on the
document, and one without a place says **not placed yet**; **Open D.01 in the
Viewer** shows the document with its extractors drawn on it.

A resource shows its files and where their bytes are, with the gestures to
check an address or replace a file (which makes a revision), and to put the
resource on the shelf. **Rights of this resource (DTC)** sets the licence and the
embargo of the bytes: while the embargo runs, the node serves the file only to
those who work on the study. Under **As read now (own or inherited)** the same
section says the author, licence and embargo the resource reads, each with the
node it comes from. **Rights of this lot (DTC)** says the same once for
every file of an acquisition lot; a file with rights of its own keeps them.
**Used by…** says where the resource is in use (the units and chapters that cite
it) and the steps of the transformation chain that made it or used it, the
question to ask before replacing a file; and
**Acquisition lot** lists the files that came in together.

A resource that the node holds for another site says **Of another site:**
followed by the site's name. A resource cited by the graph whose bytes the node
does not hold says **Cited by the graph, not on this node**. In a room, a
resource whose address still points at an object store offers
**Replace the address with the node's**, one step of undo that is never applied
by itself (see :doc:`/how-to/archive/the-nodes-files`).

Sections of an object in the Space
----------------------------------

A model, a tileset, a container or a proxy shows the sections of the Space:
**Kind** (RM, RMDoc or RMSF), **Container**, **Instances in the epochs**,
**Position** (the system it lives in and how its file is written: see
*Position* below), **Local transform**, **In the Space**, **Versions** and
**Alternative**. **Acquired** and **Valid until** open its **Time**.

A model that has been brought in carries its **Identity card of the model**:
who made it, when, how and with which device, the unit of the file, the units
visible in it and the four components of its placement, each with where its value comes from (**read from
the file**, **declared**, **to be asked**). **Placements (newest first)** lists
every placement with its state, **in force**, **withdrawn** or **earlier**, and
**Correct the card…** writes a correction as a new signed act (see
:doc:`/how-to/space/fill-in-the-identity-card-of-a-model`). The placement
section shows the four components, each with where it comes from, and the state of
the whole: **placed**, **placed in the study's local system**, **to be placed**
or **not placed**. **Take up the placement**, **Place again**, **Back to a
document** and **Earlier placements** stand under it (see
:ref:`how-to-space-place-a-model`), beside **Control points…**
(see :doc:`/how-to/space/control-points`).

A representation model is always the model of an epoch, and the units are visible
in it. The Inspector says the two things in separate lines, and every name is a
link:

- **Model of the epoch:** names the epoch, or says that the model is in no epoch
  yet;
- **Shows:** names the units visible in the model. A document or a resource whose
  file is a model has the same line;
- **Visible in:**, on a unit, names the models where the unit can be seen.

The tooltip of a name says how it is known: annotated on the model, linked to the
model, or documented by the model's document. A microrelief, for example, is the
model of its moment, and the unit is visible in it.

.. figure:: /_static/screens/inspector/visible-in.png
   :alt: The Inspector of a unit with the line Visible in and the names of the models where the unit can be seen.

   A unit, and the models where it is visible.

A model opens with **File**: its address, whether it is a tileset, the
**Publishable** box and its media. The address is its resource's: a model has
none of its own, and the row says which resource it comes from (a click opens
it). **Kind** says, before you click, what
changing it writes: who publishes the model, the units visible in it, its epochs
(you see the changes before they are written, and one undo takes them back).
The criterion is not whether the file is 3D but whether it is **a replica of
the place at that moment**. A replica (a photogrammetric or laser survey of the
place) is an **RM** of the epoch it was acquired in, beside its document, and
generates no RMDoc. What is not a replica (the points of a total station, a
DEM, a GIS layer, an orthophoto, a 2D sheet, sections, a raw point cloud) is an
**RMDoc**, even when it is 3D. Under the three buttons **Kind** writes this
rule, and when the model's files and its document say it clearly it marks the
kind they suggest, with why: a mesh or a tileset of a reality-based document (a
replica, RM), a mesh of a source-based document (a reconstruction, RM), a file
of source data such as a point cloud or a DEM (RMDoc). Each kind stays your
choice.

An **RMDoc** shows **Epochs it is used in** instead of **Epochs**: a document
belongs to one epoch but can be used in several, as a reference. It starts
from its document's epoch; **Move here**, **Extend here too** and **✕ Remove
from here** work as for a unit, and the first of them writes the document's
epochs on the RMDoc too, so adding one never loses them. With no epoch, neither
its own nor its document's, the Space shows it in every epoch, and both the
section and the RMDoc's row in the Space's Outliner (**every epoch**) say so.

A container shows ONE section, **Container**: its bonds (the document that
published it, the epoch, its alternative) with **Complete / change the
container…**; **Models it holds**, each a click away; its **Alternative**
(Models, Tileset or Automatic); **Versions of the alternative**, folded: the
versions of its tileset or whole model, which one the Space draws on this
device; **Fold group** and **Enter group**; its media.

**Versions** of a model or a container opens with its **family**, read from
its resource. The **Master** is the most resolved version *with colour*:
EMStudio proposes it (**proposed**, with **colour not verified** when nothing
says whether it has textures) and you confirm it with **Confirm as master**,
which writes who confirmed it and when; one master per family. It may be
missing, and that is a legitimate state: **master not available: the head of
the family is …** (a model received without its master, an excavation too
large for a textured geometry at full resolution). The master is a father
without authority: it says where to start from to remake a higher version.
Under it, a line says whether it is **within the cap of 10 M per piece** or
must be divided into tiles. **Versions** lists the geometries (distributions)
with their level and uses; a dense geometry without colour is not a master but
a version for print, and **Mark as print** says so. **Alternatives** lists the
tilesets: an alternative of the same thing that cannot be edited (it does not
enter Blender). A container lists its **Tiles**, each with the state of its
master and its levels.

The density of a master follows one rule: 10,000 polygons per m² up to
1,000 m²; beyond, the density drops so that the piece stays at 10 million
polygons (2,000 m², 5,000 per m²; 10,000 m², 1,000 per m²), down to 500 per m²
at 20,000 m²; beyond that the survey is divided into tiles, each with its
master within the cap.

A drawn shape and a proxy are changed in **Edit shape**, from the **Item** tab
of the sidebar of the Space; a proxy associated before its contour was kept
offers **Derive the contour from the shape**, and with two areals or more
selected the tab offers **Join (⌘J)** (see :doc:`/how-to/space/edit-a-shape`).

**In the Space** with no Space open in the workspace says what the Space draws
of the object when it is open (a tileset, a level), not that it is missing.

**In the Space** says what is drawn of the object now. For a model: its
version, weight and triangles. For a tileset: ONE quality command and one
status line. **Automatic** lets the detail follow the camera, within the memory
ceiling; **Manual** keeps the level until you ask, with **More detail here**
(then a click on a zone of the model) and **Less detail**, which are shown in
**Manual** only. The line reads the levels drawn, the memory used of its
ceiling and the reduction of the textures, for example **levels 2–5 · memory
1.73 GB of 3.99 GB · textures 8192 → 2048 px**, then what is under way or
wrong (**loading…**, tiles not found, **detail lowered to fit the memory**).
Every detail is in its tooltip. In **Automatic**, **Fine tuning** folds the
error's own controls: the multiplier of the tileset's errors (**auto (×16)**),
**error auto** and its cursor, and the whole status; it reads **set by hand**
when one of them is not automatic.

Own and inherited values
------------------------

Own or inherited is said on each value, beside it, not in a section of its own.
Every node except an epoch shows its start and end in **Time**, after the
epochs, and its author, licence and embargo in **Rights** (a resource and an
acquisition lot in their DTC section, under **As read now**); an object of the
Space shows its georeference in **Position**. Each value says whether it is the
node's own or inherited, and from which node. The own value is in plain ink; the inherited one is in
orange, with **from** and the node it comes from (a click goes there), and
**via** when it passes through a master, a document, a container or a member.
A value nobody gives reads **not given**.

An inherited value is changed where it is declared. **Make own…** copies it on
the node: from then on it is the node's own and no longer follows its source. It
is one step of undo. The rules of inheritance are those of the s3Dgraphy
library: the node, then its epoch, then its master, the document that publishes
it, its container, its members or its life, and finally the project.

A servile node (a paradata group, a property, an extractor, a combiner, a proxy,
an annotated region) has no epoch of its own: it follows the node it serves.

Obliteration
------------

Something that was part of the perceivable landscape of its time — the walking
surface and what stood on it or emerged from it — can stop being so while it
goes on existing: the buried villa exists, the ruin of a temple exists through
the post-antique period under a field. This is its **obliteration**. It is not
the life of the unit, not its conservation, and not being under the earth by
function: a foundation under the building in use, or a fill in its cut, is not
obliterated.

The obliteration is normally not there, so the **Obliteration** section
normally takes one quiet line, **+ Annotate an obliteration…**. Nothing said
means nothing said: it never means «in view». The section opens into the
unit's *diary* only when something is said, on the unit or on one of its
containers. Each window is **obliterated** or **partly obliterated**, with its
start and its end. The end of a window is the return to perception, an
excavation for instance. Between two windows nothing is said.

An end is a year, with its scissor when it is uncertain («1979 (between 1978
and 1979)»), or the start or the end of an epoch of the graph. The start is
often **doubtful**: «at some point of Post antiquity», «not before 600», or
«start not known».

Each window says whose it is, as the own and inherited values do:

- **declared** on the unit, in plain ink, with **Remove**;
- **inherited from** a container, in orange, with the container (a click goes
  there). The container is a unit group, an activity, a time branch, or an
  epoch the unit lives in. **Override here…** opens the form with the
  inherited window, to annotate one of the unit's own over it; it holds for this
  unit only.

The obliteration is best annotated on the **unit group** (the villa, the
temple, the ruin): its members inherit it, every member alive in the window,
whenever it comes into being. The layer that obliterates is not inside the
unit group it obliterates: the destruction layer, or the earth that covers
the ruin, is not a member of the ruin.

Every window shows its paradata: who states it (the extractor), on which
source, and what the extractor says — the doubts («start not known; the date of
the first excavation to be checked»). An inherited window keeps those of the
container: who annotated it there stays its author. Two windows that disagree,
or a window outside the life of the unit, are listed as conflicts and never
corrected.

Nothing is derived from the stratigraphy. A physical cover (covers, fills) is
only a hint, listed under the diary: an obliteration where nothing more recent
covers, or a unit covered for which nobody annotated anything. A member that
covers other members of its own unit group while that group is obliterated
gets the hint «the layer that obliterates is inside the unit it obliterates:
remove it?» — a question: the membership is never changed for you. When the
section is a single line, the hints are in its tooltip. *Is after* is a
relation of time and is never read as a cover.

**+ Annotate an obliteration…** opens the form:

- the state;
- the start, as a year with its scissor, an epoch, or open, and **doubtful**,
  ticked by default;
- the end;
- the source: a document of the graph, a new one, or none;
- who states it, and the doubts.

It writes one property with its extractor and source, one step of undo. On a
container the section lists the windows annotated there, which its members
inherit. The diary is computed by the s3Dgraphy library through the bridge and
never written into the file. A file that still holds the *visibility* of
earlier versions is read as an obliteration: *buried* becomes obliterated,
*partly in view* partly obliterated, *in view* nothing said.

.. _proxy-not-drawn:

The proxy not drawn yet
-----------------------

Many units have no 3D shape. Sometimes nobody has tried to draw them yet;
sometimes it was a choice. In both cases it is worth saying so, with the little
that is known of the shape and the places where the documents to draw it are:
the unit is then ready, and its proxy can be modelled from its sources.

A unit without a proxy shows one quiet line: **Proxy not drawn yet**. A unit
whose proxy is there shows nothing: *drawn* is read from the graph, never
declared. If a placeholder is still written on a unit that now has its proxy,
one line says so, with **Remove the placeholder**; nothing is removed for you.

**Declare…** opens the form:

- the **state**: *not drawn yet* (the documentation is not enough), *drawable*
  (the sources are there, the work is missing), *not drawn, by choice*;
- **what is known of the shape**, in words — only what a source or a person
  says («a channel about 40 cm wide, running north–south»);
- **who says it**;
- a **candidate source**: a document of the graph, a model inside it (a survey,
  a tileset) or the whole document, its **strength** — *certain*, *probable*,
  *to verify* — and a note on what to look at («plate 4», «in the 2015 survey
  the area is covered»).

**Save** writes one property of the unit with its paradata, one step of undo;
each source is one extractor towards its document, with you as its author. The
line then shows the state, the description and the sources, each with its
strength and who proposed it.

In the same form two buttons look for sources for you:

- **Look for sources** proposes, from the graph alone, the documents the unit's
  own extractors cite, and the models of an epoch in which the unit exists that
  cover the area of its neighbours (or whose area cannot be read here, a
  tileset for instance). Every proposal is *to verify*, with its reason.
- **Look with the AI** sends the AI provider set in the Settings the descriptions,
  documents and models of the graph, and receives sources and a description,
  each with its reason and the model's name.

A proposal is only a proposal: **Accept** writes it as a source (an AI one keeps
the model and the date beside your name), **Discard** drops it. An AI
description is accepted with **Use as placeholder**.

The **To draw** view of the Tabular lists the units without a proxy: the
drawable first, then by the strength of their sources (certain 3, probable 2,
to verify 1), then by their number, each with what is known and its sources. A
unit without a description of its shape shows its own description. The units
not drawn by choice are named under the table. The list and the scouting are
computed by the s3Dgraphy library through the bridge.

Position
--------

Every object with a place in the Space — a model, a tileset, a proxy, a GIS
sheet, an extractor anchored in 3D — takes the georeference of its graph,
inherited like the author or the licence. Its section **Position** says it on
top, in the row **System**: the graph's coordinate system and its **shift**
(``EPSG:3844 · shift 327372, 448682``), in orange with **from the graph** (a
click goes to the graph's georeference), or its own in plain ink, with its state
(**reprojected from EPSG:xxxx**, **local, not georeferenced**). An inherited
system is said once: what it means for the object (**in the graph's system**, a
proxy always follows its graph) is behind the **i** of the row.

**Make own…** gives the object a system of its own: another coordinate system,
another shift, or none (local). It starts from the graph's, and nothing moves
until a value changes. **Back to the graph's** removes it, and the object follows
every change of the graph again. A proxy and an anchor always follow their graph.
A GIS sheet stands in the system of its file, which is changed in its GIS panel.

A tileset (and its resource) has, under the system, ONE line on its file: how
its coordinates are written — **written with the study's shift**, **written in
EPSG:xxxx minus the shift …**, **written in Earth coordinates (ECEF, the 3D
Tiles standard)** or **written in local coordinates** — then its heights
(**orthometric heights**, **ellipsoidal heights**, **heights not declared**)
and its placement (**placed (residual 0.36 mm)**). A click on the line opens
the file's fields: the CRS, the shift, a note, its heights, **Use the study's
shift** and **Remove**, each one step of undo. The line opens by itself only
when the file is an exception: another system or shift than the study's, a
placement refused, **heights to check**.

The georeference of the graph itself is edited on the graph's node, under the
site position, or in the card opened with ``File ▸ Georeferencing…``.

The end of the panel
--------------------

File
   A model's address, its tileset and whether it is **Publishable** (a tick
   box), said with their words instead of as raw fields.

Data
   The node's other fields, read only, with its technical details under a small
   heading of their own. What the panel already says elsewhere is not repeated:
   a property's type and value, the name, the language of the text, a label that
   is the type's name, an epoch's colour and bounds. Each field has its **×**,
   which empties it (one step of undo).

Last hand (editorial)
   When the node was created and last modified, and by whom: the ORCID iD of the
   editor, stamped automatically. It records the editorial hand, which is distinct
   from the interpretive author among the own and inherited values.

Study and cultural context
   On a node of the study's chain (the study, its place, its heritage, its twin,
   the project): the card that links them.

The graph
   On the graph's own node: its name, code, size, author, licence and embargo,
   then the site position and the georeference.

Connections
   The node's relations, grouped by type and direction. A click on the other end
   goes there; each relation can be deleted. With more than twenty relations the
   section starts closed; opened once, it stays open for that type of node.

Relations with other graphs
   The relations that reach a node of another graph of the file.

At the bottom, the command that deletes the node (or the epoch, with its phases).

A selected connector, with no node, shows its type, its two ends and **Delete
connector**.
