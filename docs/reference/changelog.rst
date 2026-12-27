.. _reference-changelog:

Changelog
=========

This manual follows the **1.6** line of EMStudio, and this version of the manual
describes EMStudio 1.6.0-dev.223. The page tells what the 1.6 line has brought,
grouped by theme rather than release by release. The complete list of changes,
with the date and the reason of each one, is kept in the CHANGELOG file of the
EMStudio repository. That file starts on 16 October 2026; the earlier work of the
1.6 line is recorded in the history of the repository, and its main themes are
summarised at the end of this page.

1.6
---

Workspaces and windows
~~~~~~~~~~~~~~~~~~~~~~

The windows of every workspace now behave in the same way, so that what you learn
in one window serves in all the others. The eight workspaces are described in
:doc:`/reference/workspaces` and the windows in :doc:`/reference/windows`.

- The bar of workspaces opens with **Study setup** and closes with
  **Scripting**; between them stand **Stratigraphy**, **Sources**, **Archive**,
  **Narrative**, **Space** and **Sheets**.
- The menu bar keeps four menus, **File**, **Edit**, **Window** and **Help**. The
  tools stand in the head of the area where they serve, and
  ``Edit ▸ Search commands…`` (:kbd:`F3`) finds every command.
- The head of the **Matrix** holds **Add**, which creates a node in the middle of
  the view, and **Chronology**, which counts the warnings of the chronology and
  opens them.
- Every graph window has a row, **Look as:**, which shows how full each view of
  the study is and says in one line what an empty view still needs.
- ``Window ▸ Inspect`` shows a card for each graph loaded, with the candidates
  for the main object of the study.
- Every window has the same head, with its controls always in the same order. The
  search field of a window stays in its head: you type into it directly, the
  ``/`` key places the cursor in it, and Esc empties it.
- One **Outliner** replaces the three lists of earlier versions. It shows the open
  files and rooms, each with its graphs, and inside each graph its units,
  documents, authors, epochs, models, proxies, GIS layers and paradata. You can
  order it by epoch, alphabetically or by type.
- The **Inspector** is divided into sections that open and close, and it
  remembers which sections you keep open for each type of node. A search at its
  top keeps only the fields that match.
- The **Viewer** shows one node at a time and takes the place of the former
  document window. The former Annotator workspace became part of **Sources**.
- A single kind of help sign, the **?**, explains a control in the place where
  you use it. Menus and context menus always open inside the window.
- A header never scrolls sideways: it has three zones in fixed places, and when
  a window narrows its labels become icons, then its verbs move into ``⋯``,
  always in the same order. ``⋯`` never repeats what the bar already holds.
- Every menu and floating panel closes with a click outside it, which does
  nothing else, and with Esc; a window where you have written something asks
  before discarding it.
- In the **Sheets** workspace the **Outliner** lists the stratigraphic units
  alone; **Show all** gives every dimension back.

The start and the study
~~~~~~~~~~~~~~~~~~~~~~~

- At the start, and from ``File ▸ What do you want to do?…``, EMStudio asks
  what you want to do today and offers seven doors, from documenting an
  excavation to publishing and telling, beside the recent studies and a
  training path.
- **What do you have already?** asks which materials you hold, and proposes the
  first gesture from them.
- **Open a path…** opens a path file (.empath.json), as the «Find your path»
  page of extendedmatrix.org gives it, with its choices already ticked.
- **Other communities (installed profiles)** lists the doors of the community
  profiles installed on this computer.
- **Study setup** is the first workspace. The study is born with its file: the
  title, the code, the authors and the date are proposed from the graph, and
  they are written only when you confirm them.
- The study keeps its research question, and its **Identity card**,
  **Dashboard**, **Bibliography of the study** and **Completeness** are read
  from the graph.
- The **Study** window has a search that filters its sections and fields, and it
  remembers which sections you keep closed.
- ``File ▸ New project`` creates an EM project, an object or a collection.
- A file can hold a main study with its sub-studies, and parallel graphs beside
  it. **Move to another graph…**, **Extract to a parallel graph…** and
  **Gather with…** carry units between the graphs of a file as one step of
  undo, and a gathered graph keeps its study as a specific study.
- A file that holds more than one study says so when it opens, and offers to
  open the **Multigraph** panel.

Files, sources and projects
~~~~~~~~~~~~~~~~~~~~~~~~~~~

You can keep several sources open side by side: a file opened from disk, a room
you have entered, and a room read from a node for consultation only. One source at
a time is active, and its colour marks the title bar. Between two sources EMStudio
copies and never moves: **Copy the selection into…** brings a unit together with
its paradata, its documents, its files and their rights, keeps their identifiers,
and shows any difference before it applies the copy as one step of undo. The
explanation of the three verbs is in :doc:`/explanation/open-enter-create`.

- ``File ▸ Open Recent`` lists both the last files and the last rooms.
- ``File ▸ Open project…``,
  ``File ▸ External data ▸ Arrange the project's folders by the standard…`` and
  ``File ▸ Close the project`` sit beside
  ``File ▸ New project ▸ New EM project…``. A project is its folder, arranged by
  the standard tree of an EM project.
- The **File** menu is arranged in groups, as in Blender, and **Open…** carries
  the box **Replace the open files** under it.
- ``File ▸ Bring in…`` is one window with four choices: **Files…**,
  **A folder…**, **A folder read as DosCo…** and
  **A folder of unstructured sources, with StratiMiner…**.
- The window **Where the files are** says in how many places each file of the
  study is and what each one asks for. **Find missing files…**,
  **Collect the files from outside…** and the sending of the files to the room
  open it. **Fix a version** keeps the list of the files with their fingerprints,
  and **Export to a folder** writes a second copy of the whole study.
- ``File ▸ External data`` gathers **Find missing files…**,
  **Collect the files from outside…**, which copies files into the project, and
  **Arrange the project's folders by the standard…**, which moves the files
  already inside it.
- ``File ▸ Take the colour schemes out of the file…`` removes from the em.json
  the colour schemes alone, and the graphs do not change.
- ``Edit ▸ Tidy the graph`` normalises the spellings of the edges and sorts the
  lanes of the epochs by date.
- In the desktop application, **Pin version…** asks where to save the snapshot.
- The paths of the files inside the project are saved relative to the em.json,
  and those outside it are pointed out.
- A dot beside the name of the file marks unsaved changes, and a click on the dot
  saves.
- A GraphML file is read once into a new em.json. The drawing details of yEd stay
  out of the data, and only what EMStudio reads, such as the colour of an epoch,
  is kept.
- The date of a document lives in its own dating property, and the **Warnings**
  sheet offers to move an older copy of the date there.
- ``File ▸ Check and repair…`` reads any em.json with the repairer of the
  s3Dgraphy library: it lists the faults with the cure of each, says what is
  saved and what is lost, and writes the result as a new file beside the
  original, which stays as it is. A file that does not open offers
  **Repair the file…**, and a repaired file keeps a note under **Repairs** in the
  properties of the graph.
- In the desktop application, before a save writes over a file, EMStudio keeps
  the version that was on the disk; ``Settings… ▸ General ▸ Copies kept at each
  save`` shows these copies and deletes them.

Bringing data in: lists of sources and mappings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- ``File ▸ Import ▸ Source list…`` reads a list of the sources (.xlsx), and
  each name of the list, D.01, D.02 and so on, becomes a document of the graph.
- Before it applies the list, EMStudio shows which documents are new, which are
  already there and equal, and which are already there and different; the whole
  import is one step of undo, and dropping the .xlsx on a graph does the same.
- ``File ▸ Import ▸ Mapping editor…`` opens a mapping file in a window of its
  own, and two mappings can stand side by side.
- In the **Mapping editor** the source stands on the left and the arrivals on the
  right, grouped by family with their EM glyphs, and each connector is drawn by
  dragging.
- The line of a connector says its state: solid when certain, dashed when
  uncertain, dotted when it is still to validate.
- **Connect to…** on every field opens a selector of the EM classes, the CIDOC
  classes and properties and the qualia, searched by code, label and definition.
- A band below lists the relations, how the entries are bound in the source,
  and each relation can be given the edge or the property it becomes.
- A label can be composed from several columns, with a preview, and the code of
  the site is asked once at import.
- A package of records from an XML opens record by record, and
  **Save in the package** writes the mapping back into it; a file opened and
  saved untouched comes back the same.

Stratigraphy: the Matrix and the Graph
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- The **Matrix** is laid out on exactly what it draws, so it is much more compact
  than before, and the layout saved in the file stays as it was.
- A group dropped in the **Matrix** stays where you put it, and the other nodes
  make room around it. **Reorder the group** in its menu gives it back to the
  automatic layout.
- The **Graph** draws every node of the study, including those of the heritage
  model (study, heritage entity, digital twin, project), which now have their own
  glyphs. The view of the paradata is called **Paradata graph**, and it comes
  first among the views of the graph window.
- The **Matrix** is drawn in black and white by default, because the shape of a
  unit already says how certain its existence is; **Certainty colours** in its
  head brings the colours back.
- The **Graph** draws every family of nodes with its own glyph.
- An entity that comes in with a CIDOC class is drawn with the glyph of its
  class, and **Promote to** in the **Inspector** turns it into the EM node it
  stands for.
- A person who has the same identifier or the same name as an author is pointed
  out in the **Inspector**, and after a confirmation the two become one node.
- The values of a closed EM list, such as the nature of a layer, are shown in
  the language of the interface.
- A nature written at import from the genre of the recording sheet is marked in
  the **Inspector** as proposed, until you change it or confirm it.
- In the dialogue of the properties, the terms expected for the type of the unit
  open the list under **Expected for** that type; nothing is refused when they
  are not chosen.
- The relation is_after is read as time: the menus say that a unit is later than
  or earlier than another, never above or below it.
- The **Obliteration** section of the **Inspector** keeps the diary of a unit,
  with what it declares of its own and what it inherits.
- A unit declared without a number says so beside its type, and the
  **Warnings** ask for one; a person assigns the number, and nothing invents it.
- A unit without a proxy says it in the **Inspector**, with the state of the
  proxy and its candidate sources, as a placeholder for modelling from the
  sources.
- A unit, a model or a whole container can be moved to another epoch or extended
  to a further one, from the keyboard (M and Alt+M), from the **Outliner**, from
  the **Matrix** and from the tables. EMStudio shows the plan of the change before
  it applies it.
- The **Inspector** of every node shows which values are its own and which are
  inherited, and from which node they come. An inherited value can be made the
  node's own after a question. The limit of an epoch is never presented as the end
  of a unit.
- Between a property and a document there is always an extractor. When you link a
  property to a document, EMStudio creates the extractor in between and asks for
  its name and text.
- The **horizons** of a periodization follow their dates, the most recent on
  top; overlaps and gaps are said on the rows, and nothing is corrected for you.
- A relation of time that would close a cycle is refused, wherever it is drawn:
  the message says which relation already stands in the way, **Show the road**
  shows it, and **Turn it round** proposes the relation the other way. A cycle
  that arrives with a file, an import or a room opens all the same, and its
  warning leads to the relation to take away.
- The **Matrix** keeps one framing for each graph, and the labels of the phases
  never cover one another.
- In the recording sheet the reference place is chosen as a building, a
  structure or a burial; when none is chosen, the sheet says that it is a place
  with a function, without saying which.

Sources: documents, images and readings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- The **Viewer** shows a document whole: its file, its linked resources, the
  regions read by its extractors, and its 3D models as a small scene. It loads the
  lightest version first, and you choose a heavier version when you need it.
- Every node shows a strip of thumbnails under its title. A click opens the image
  viewer, where pictures can be assigned to units, gathered into groups with a
  role, recorded as documents or placed in the **Space**.
- The thumbnails come from a cache shared with EM Tools, so the same picture is
  prepared only once on your computer.
- On a 3D model you can take the height of a point, an impost height, a bedding plane, a
  line, a polyline or an alignment, and each reading becomes an extractor of the
  document. **Interpretation**
  turns a reading into the source of a property.
- A document named outside the series D.01, D.02… is pointed out, with a proposed
  name and a renaming that keeps the old name on record.

Space: 3D and GIS
~~~~~~~~~~~~~~~~~

The **Space** has become a place to work in, with the gestures of Blender.

- The mouse, the trackpad and the numeric keypad move the view as they do in
  Blender, and the **N** panel shows the 3D cursor, the transform of the selected
  object and the lens.
- A click selects the proxy under the pointer, Alt and a click select the model,
  and a double click flies towards the point, which becomes the centre of the
  view.
- The rows of the scene are in the **Outliner**. **Colours**
  and **Visibility ▾** stand at the left of its bar, **Globe**, **Plan** and
  **Site** in the column under the gizmo, and the hardware profile in the line
  above the scene.
- The position, rotation and scale of a model or a proxy are kept in the data, and
  the 3D file itself stays unchanged.
- Proxies can be sketched from fifteen base shapes and then associated with a
  unit.
- **Visibility ▾** in the head of each 3D view is the one place to switch the
  categories of the scene, with **Follow the Outliner** or a **Custom** choice.
- The **Georeferencing** card edits the georeference of one graph at a time and
  of each model: the coordinate system, found by its code or by its name, the
  shift, the azimuth and, when two models of the Earth meet, the datum
  transformation. One command applies the same values to all the graphs of the
  file as a single step of undo.
- The **Globe** button turns the territory on and off. When the georeference is
  missing, it opens **Georeferencing…** and says why.
- The terrain is cut along the outline of the models, and the pit it leaves is
  drawn with a wall and a floor.
- The sidebar of the **Space** (N) has the tabs **Item**, **Tool** and **View**,
  and one tab for each extension that brings panels.
- The toolbar of the **Space** draws proxies with **Wall from plan**,
  **From elevation** and **Seven-point box**, the proxy box of EM Tools.
- **Annotate surface** cuts out the area of a model under a contour, and
  **Alignment** records a line across the models of one document as an
  extractor of its own.
- The preview of **Annotate surface** follows the surface of the model. A drawn
  shape is selected with a click and changed in **Edit shape** (:kbd:`Tab`, a
  double click or the button of the **Item** tab), by points or by triangles,
  with box, lasso, islands, **Separate** and **Join**; the same mode reopens a
  shape already associated with a unit and replaces its proxy in one step of
  undo, whether it is an areal, a wall, a solid from an elevation or a box.
- When a model is brought in, its **Identity card of the model** says who made
  it, when, how and with which device, the unit of the file, the units visible
  in it and the four components of its placement. What the file says of itself is
  already written, the rest stays to be asked, and **Correct the card…** in the
  **Inspector** corrects it later as a new signed act.
- A model enters the scene when its scale, its levelling, its orientation and its
  position are known, each with where it comes from. Until then it is **to be
  completed**, and **Take up the placement** goes on from where you left it. The
  bar opens below the scene, in the Space and in the Viewer of a 3D document, and
  a study without georeferencing places its models in its local system.
- A representation model is the model of an epoch, and the units are visible in
  it: the **Inspector** says **Model of the epoch**, **Shows** and **Visible
  in**.
- The desk of the **Control points** reads the points of a survey, finds them on
  the model and on the photographs, and computes the registration with its
  residuals.
- **Wall from plan**, **From elevation** and **Seven-point box** propose the
  measures the unit already has, say where each number comes from, and ask when
  the points and the unit disagree. **Redo the shape** draws again a shape whose
  unit has changed its measure.
- When a correction of the card leaves nothing measured, the placement in force is
  withdrawn, the earlier one stays in the history, and the model is to be placed
  again.
- Gaussian splats can serve as representation models.
- **Smooth surfaces** smooths the shading of tilesets and models without
  changing their files.
- When the tiles reach the memory ceiling of the computer, the **Space** lowers
  the detail instead of loading and dropping tiles in a cycle.
- The pictures of the tiles are decoded in the background and sent to the
  graphics card a little at each frame, so the view stays fluid.
- In ``Settings… ▸ Connections``, **Blender's graph** makes the file in EMStudio
  the master by default: Blender sends its proxies into the graph, and a mirror
  of Blender's graph remains an option.

Archive: files, stamps and optimisation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- The **Files** window is organised as in Blender: the places on the left (the
  standard tree of the project, favourites, recent folders), the files in the
  centre with search, filters and thumbnails, and four tabs of tools on the right:
  **Stamp**, **Optimize**, **Room** and **Info**.
- **Optimize** makes lighter variants of a model for the web, for mobile devices,
  for Heriverse and ATON, and for print. Each variant is recorded as a version of
  its model and is stamped as derived from it.
- A tileset is packed as a single .3tz file, which is also recorded in the
  transformation chain. Building a tileset from a textured mesh is available as an
  experimental option.
- The tools that do this work are third-party tools, downloaded on request with their
  licence shown first. Their jobs run in the background, so you can go on working
  while they run.
- A tileset can be packed into a .3tz with no study open, and the packing can
  turn its pictures into compressed KTX2 textures, which take far less memory on
  the graphics card.
- In the **Archive**, the **Outliner** shows by default the documents and their
  files (``Outliner of ▸ Documents and files``), grouped by state: with files,
  without files, to stamp, changed since the stamp, missing from the disk.
- The **Versions** of a model or a container show its master, confirmed or
  proposed, and **Confirm as master** records who chose it and when.
- Every deposit into the bucket of a room asks for the
  **Source of the files (DTC)**, with its **Kind of act** and the day it was
  **Made on**, and writes it.
- From the window **Where the files are**, **Bring into the room** sends the files
  that the em.json cites, each with its record.
- A stamp is bound to the file it describes, and its history can be read back.
- The **Files** window has three tabs, **Disk**, **In the room** and
  **All mine**: the files you have on the node can be searched, put on the
  shelf and brought into the scene, and a file of another room is moved here
  with **Move here**. A model that comes from another site says so. The former
  view of the object store is called **Old view** and is shown only when
  ``Settings… ▸ Advanced`` turns it on.

Tables and warnings
~~~~~~~~~~~~~~~~~~~

- Every table can be sorted by a click on a heading and filtered column by column,
  and it remembers how you left it.
- The **Tabular** window has three new computed sheets: **Resources**,
  **Interpretations** and **Combiners**.
- With **Zoom to selection**, every open table scrolls to the row of the selected
  node.
- In the **Warnings** sheet you can select several rows and act on them together,
  for example to assign an author to several extractors or to apply a cure to
  many rows at once.

Narrative
~~~~~~~~~

- Two blocks show the evidence in the story. **Document** shows an image, a PDF
  page, a text or the models of a document, with its citation. **3D scene** shows
  a container, a document, an epoch or the whole graph, with a framing saved in
  the block.
- The **Matrix** of an epoch, the tables with a scope and filters, and the chapters
  created where you are writing make the story easier to build.
- Three standard blocks ask the graph and show its answer: **History of
  research**, **Bibliography** and **Heritage involved**. A new outline proposes
  them, and an existing story can add them from its **Index**.
- The title and subtitle of the story are written directly on the page.
- A story has a language, which is used when an AI draft is requested. A paragraph
  drafted by an AI carries a badge until you confirm that you have verified it.
- In the **Narrative** workspace a 3D view stands above the **Matrix** and
  follows the block you are writing or reading: it sets the epoch the block
  narrates and lights the units it cites.
- The exports render tables, scenes and document images as figures. The export
  formats are listed in :doc:`/reference/export-formats`.

Rooms, identity and the node
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- The chip of your identity, at the top right of the window, shows its state by
  its outline: dashed when the name is declared, solid when ORCID has verified it,
  and with the node's mark when a node has accredited it.
- The chip opens one panel in three tabs: **Me**, for the author and the
  login by ORCID or by the node's password; **Where you work**, on this
  computer, with an application such as Blender, or in a room; and
  **My space**, for your rooms on the node.
- **Publish…** opens a flow of its own, **Publish to the node**.
- ``File ▸ Room ▸ Bring this into a new room…`` uses the same engine as the s3Dgraphy library. It
  creates the room, sends each file once, hosts the resources at their own path,
  and seats the graph only at the end.
- When another person removes what you had just worked on, a notice offers **Put
  it back**.
- In a room shared by two nodes, a file that has not arrived yet says from which
  node it is on its way.
- The owner of a room and the operator of a node can delete a room, and the
  operator can review the files that no room uses any more.
- The **Settings** are arranged by topic in nine pages: General, Identity,
  Viewers, Connections, Colours, Vocabularies, Extensions, Third-party tools and
  Advanced (see :doc:`/reference/settings`).
- A room that does not open says so with **The room does not open**, and a
  room repaired on the node says **The room has been repaired**: the changes that
  had not arrived are saved apart and read in words.
- EMStudio sends its errors to the register of a node only if you agree. The
  question comes at the first login to the node, and
  ``Settings… ▸ Connections`` changes the answer; **See what is sent** shows the
  message before it leaves.

Language models and third-party services
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- The **AI provider** in the **Settings** can be Claude, a StratiGraph node that
  answers by role, or a model compatible with OpenAI, such as Ollama, llama.cpp
  or vLLM, for work without a node.
- The **Settings** list the models that the chosen source offers, and a model
  can still be written by hand.
- What a language model writes is marked as an AI draft, not yet validated,
  until a person verifies it.
- When a node would hand a request to a service outside the ecosystem, EMStudio
  asks **Send to a third party's service?**, naming the service, where it runs
  and the material of the study under embargo; **Cancel** is the default.
- The yes holds until the session closes, only for that node, that service and
  that study, and no plugin or script can give it in your place.
- Scripts and extensions can ask the language models from Python, and every
  call is recorded.

Python and scripts
~~~~~~~~~~~~~~~~~~

- **Scripting** is a workspace of its own, with the **Script Editor**, the
  **Python console** and the **Matrix**.
- The **Python console** and the **Script Editor** are windows, marked beta, that
  can be chosen in any area of any workspace.
- A script begins with ``import em``, as the **Python API reference** in the
  **Help** menu shows, and every change it makes to the graph is one step of
  undo.
- Commands take parameters and actions have a name, so what you do from the
  menus can also be done from a script.
- In the console, Tab completes names and methods as in Blender, and a double
  Tab lists them with a short description.

Training paths
~~~~~~~~~~~~~~

- ``Help ▸ Open a training path…`` opens a training path (.emtraining) from a
  file or from an address.
- **Training paths…** among the doors shows the paths already in the
  application beside the catalogue of the Extended Matrix training paths, each
  downloaded in one click.
- Each lesson opens in a trial study, apart from your projects, which stay as
  they are.
- The panel of the lesson puts the task of each step first and shows the gesture
  with a small animation; **Hand in** reads the graph you drew against the
  conditions of the step.
- A wrong answer says what you drew, in the words of the menus, together with
  the help of the lesson, and the attempt is kept.
- The progress through a path is kept on this computer.

Desktop and web
~~~~~~~~~~~~~~~

- The menus of the desktop application and of the web page come from one list of
  commands, so ``File`` holds the same entries on both and the shortcuts agree.
- The desktop application checks for updates on request. When a release carries a
  signed update, it installs the update after it has verified the signature.
- The differences between the two forms of EMStudio are described in
  :doc:`/reference/desktop-and-web`.

Earlier in the 1.6 line
~~~~~~~~~~~~~~~~~~~~~~~

Some themes of 1.6 came before the CHANGELOG began. They are described in the
pages of this manual.

- The workspaces, each with its question: **Stratigraphy**, **Sources**,
  **Archive**, **Narrative**, **Space** and **Sheets**, joined later by
  **Study setup** and **Scripting** (see
  :doc:`/explanation/workspaces-are-questions`).
- ``File ▸ Bring in…``: one window that turns a file into a document of the
  study, with its role and its dates (see :doc:`/how-to/bring-in/porta-dentro`).
- The three verbs, *open* a file, *enter* a room, *create* a room, in place of
  the former modes (see :doc:`/explanation/open-enter-create`).
- The **Sheets** workspace, with the recording sheet of a unit and the printing of
  sheets (see :doc:`/how-to/sheets/index`).
- Vocabularies installed on the computer like fonts, with a copy of the terms
  used in the file (see :doc:`/explanation/vocabularies`).
- Community packages, plugins, repositories and signatures, shared with EM Tools
  (see :doc:`/explanation/extensions-and-trust`).
- Colour schemes kept in the ``em.json``, beside the graph (see
  :doc:`/how-to/space/colours-and-legend`).
- The web version served by a StratiGraph node at ``/em/studio/`` (see
  :doc:`/reference/desktop-and-web`).
- An interface in nine languages: English, Italian, German, Greek, Hebrew
  (written from right to left), Spanish, Polish, Romanian and French.

The complete list
-----------------

Every change, with its date, the reason for it and the checks that accompany it,
is in the CHANGELOG file of the EMStudio repository:
https://github.com/ExtendedMatrix/EMStudio/blob/main/CHANGELOG.md
