.. _how-to-extensions-python-console:

Use the Python console
======================

*Run Python on the open study, with every change one step of undo and its code recorded.*

The **Python console** runs Python on the study open in EMStudio, through the
``em`` library of s3Dgraphy, the same that EM Tools and the plugins use. It
reads the graph, the selection and the vocabularies, and it writes through
``em.write``: each write is one step of ``Edit ▸ Undo``, a line in the Log, and
an act whose chain keeps the code that ran. The console is marked *beta*, a
young function, and a Python script has the powers of your user on this
computer.

Before you start
----------------

- Use the desktop application: the console works through its bridge.
- Open a study. The console works on the open one, the study whose graph the
  Matrix shows, and follows it when you open another; with none, it says
  **Open a document: the console works on the open one**, and **Run** stays
  off until a study is open.

Open the console
----------------

#. Choose ``Window ▸ Python console… · beta``. A window **Python console** opens
   under the active window, or the one this workspace already has comes
   forward. It is a type of window like the others: any area of any workspace
   can become a console from the window type menu of its header, and the
   **Scripting** workspace has one ready, under the **Script Editor**:
   ``Window ▸ Scripting workspace`` brings that workspace to the front.
#. Its head says **Python · em on «…»** with the name of the open study, and
   **beta**. The first line reminds you that ``em`` is imported, that
   ``g`` is ``em.graph``, the graph shown, and that ``sel`` is the selection.

Read the study
--------------

.. image:: /_static/screens/windows/console.png
   :alt: The Python console after the line sel: the identifier of the selected unit printed under it.

#. Select SU001 in the Matrix.
#. In the field at the bottom, write ``sel`` and press :kbd:`Enter`. The console
   prints, under your line, the list of the selected nodes (their identifiers):
   ``sel`` is read again at every run.
#. Press **Help** to print ``em.help()``: what ``em`` offers here.

:kbd:`Enter` runs a complete line; for a block of several lines, end it with an
empty line, or press :kbd:`⌘Enter` (:kbd:`Ctrl+Enter`) to run at once.
:kbd:`Shift+Enter` starts a new line.

Complete a name with Tab
------------------------

Tab works as in Blender's console.

- The first :kbd:`Tab` completes the name when only one fits, or the part that
  all the names share. When several remain, the line under the prompt says how
  many, and that a second :kbd:`Tab` lists them.
- A second :kbd:`Tab` in a row, on the same text, repeats your line in the
  console and prints under it every possible name, in green, one per row: the
  mark of its kind (**ƒ** a function or a method, **•** a property, **◆** a
  class, **▣** a module, **=** a value; the word is in the tooltip of the mark),
  the name whole, never cut, and beside it a short description, the first
  sentence of its help. The whole help is in the tooltip of the row. Your line
  and the cursor stay where they were.
- When only one name fits, the first :kbd:`Tab` completes it and the second
  prints it with its description: ``g.i`` becomes ``g.id``, then ``id`` is
  printed with *The graph's id, or None.*
- A list is printed once. Pressed again on the same line, :kbd:`Tab` prints
  nothing, and the line under the prompt says **already listed above · change
  the line to ask again**.
- After the name of a function and a dot, ``g.chronology.``, :kbd:`Tab` says
  **chronology is a function: call it with ( )**.
- ``em.`` lists the public names of ``em`` alone, the same as its ``__all__``.
- :kbd:`Ctrl+Space` lists at once, as a double :kbd:`Tab`.
- After ``(``, and when :kbd:`Tab` completes the name of a function
  (``g.chrono`` becomes ``g.chronology(``), the console prints its signature and
  the first line of its help, in green. On a name that is also the start of
  others (``g.node`` and ``g.nodes``), the double :kbd:`Tab` lists them and gives
  the signature of the one written.

Inside a string, :kbd:`Tab` offers the values of the domain (the types of
node, for example).

The colours
-----------

.. image:: /_static/screens/windows/console-colours.png
   :alt: The Python console: sel and its result in blue, 1/0 and its traceback in red, g.node followed by the double Tab, with node and nodes, each with its mark and a short description, and the signature of node in green.

Each kind of line has its colour, taken from the theme, light or dark:

- the line you ran is repeated after the prompt ``>>>`` (or ``...``), coloured
  as in the Script Editor: keywords, strings and numbers;
- what your code prints is in the colour of the text;
- the value of an expression (``sel``, ``1 + 1``) is in blue;
- a warning of Python (``…Warning:``, with its source line) is in amber;
- an error, with its whole traceback, is in red, once;
- the list of the double :kbd:`Tab`, a signature and its help are in green;
- what the console itself says (the first line, ``em.help()``) is in grey.

The head of the window also has the link **Python API reference** (the same
entry is in the ``Help`` menu): it opens the complete reference of ``em``, the
`EMStudio Python API <https://docs.extendedmatrix.org/projects/emstudio-python-api/en/latest/>`__, in the browser on
the desktop and in a new tab on the web.

Write into the study
--------------------

A write is a block opened by ``em.write`` with a label. The label names the step
in the Log and in ``Edit ▸ Undo``.

.. code-block:: python

   with em.write("Description of the selected unit") as tx:
       tx.update(sel[0], "description", "Foundation of the colonnade")

#. Before writing, press **Try** (:kbd:`⌘⇧Enter`, :kbd:`Ctrl+Shift+Enter`). The
   same code runs with every write made a proof: the console shows, line by
   line, what it would add or change, and that nothing was applied.
#. Press **Run**. The console says **written** with the label, the number of
   nodes, and that its code is in the chain of the act. The **Inspector** shows
   the new description at once.
#. ``Edit ▸ Undo`` takes the whole block back as one step.

The history
-----------

:kbd:`↑` and :kbd:`↓` bring back the code you ran, also from earlier sessions:
the history belongs to this computer. :kbd:`Ctrl+R` searches it; :kbd:`Enter`
takes the line found and :kbd:`Esc` goes back. **Clear** (:kbd:`Ctrl+L`) empties
the console's lines and keeps the history.

Write a script
--------------

The **Script Editor** is the other window of Python, beside the console in the
**Scripting** workspace (see :doc:`/reference/workspaces`). It keeps a script in
a ``.py`` file of the ``scripts/`` folder beside the ``em.json``; a study with no
folder keeps its scripts in the browser.

- **New**, **Open**, **Save** and **Save as…** in its header work on the
  scripts of the project; a ● in the title marks a script with unsaved changes.
- **▶ Run Script** (:kbd:`Alt+P`, as in Blender) runs the script in the
  console's session: what it prints goes to the console.
- **Try** (:kbd:`Alt+Shift+P`) runs the same script with every ``em.write`` as a
  proof: what it would write, nothing applied.
- **Templates** offers examples from the Python API reference to start from.

Like the console, the Script Editor is marked **beta**.

Ask a language model from a script
----------------------------------

A script, in the console or in the Script Editor, can ask a language model
through ``em.ai``, a part of the same ``em`` library. The script has no key and
no client of its own: EMStudio makes the call, with the provider chosen in
``Settings… ▸ Advanced``, section **AI provider**, or with the models of the
StratiGraph node you work with. What a model answers is text in the script; it
reaches the graph only through an ``em.write`` of the script, one step of undo
whose act names the model and where it ran. Inside a room, what a model writes
stays a proposal until a person accepts it. ``em.help()`` and the Python API
reference list what ``em.ai`` offers; the pages for whoever writes extensions
are in :doc:`/extending/index`.

When the model the script asks for is a third party's service, reached through
the node, EMStudio asks you first. The window
**Send to a third party's service?** names the service, where it runs, the
node it is asked through and the material of the study still under embargo,
with **Send** and **Cancel**; **Cancel** is the button already chosen. Nothing
is sent before your answer, and no script can give it in your place.

#. The first time, the script stops with the node's sentence and the window
   opens.
#. Press **Send**. A message says
   **Yes given for this session: run the script or the command again**: the
   script does not start again by itself, because it may already have done
   part of its work.
#. Run the script again. The call leaves, and your yes is recorded with it.

Your yes holds until this session closes, only for that node, that service and
that study, and it is asked again if the material under embargo changes.
**Cancel** sends nothing. With a provider on this computer, or one reached with
your own key, nothing is asked: the console prints the provider's warning once,
before the first call of the session. See
:doc:`/how-to/rooms/third-party-ai-consent` for the same question asked by the
other AI actions of EMStudio.

A plugin that asks a model declares the permission **models** (see
:doc:`install-packages-and-plugins`); your own code, in the console and in the
Script Editor, needs no permission.

What you get
------------

Python on the study, with the safety of the rest of EMStudio: every change one
step of undo, a line in the Log, and an act that records the code that made it,
so that a script's work can be read and checked like any other.


See also
--------

- :doc:`install-packages-and-plugins`, for the plugins, and the development
  folder for a plugin you are writing.
- :doc:`/how-to/sources/declare-provenance`, to read the chain of an act.
- :doc:`/how-to/rooms/third-party-ai-consent`, for the yes to a third party's
  service.
- :doc:`/extending/em-api`, for the ``em`` library seen by whoever writes
  extensions.
- :doc:`/reference/api/em-python`, :doc:`/reference/api/em-app` and
  :doc:`/reference/api/em-ai`, the reference of EM Python, of ``em.app`` and
  of ``em.ai`` in EMStudio.
