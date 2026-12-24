.. _explanation-workspaces-are-questions:

Workspaces are questions
========================

*Why the bar across the top lists questions about the study rather than steps of a procedure.*

The eight names across the top of EMStudio (**Study setup**, **Stratigraphy**,
**Sources**, **Archive**, **Narrative**, **Space**, **Sheets**, **Scripting**)
are not the stages of a procedure to follow in order. Each one is a **workspace**: an arrangement of
windows made to answer one question about the study.

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Workspace
     - The question it answers
   * - **Study setup**
     - What am I studying, of which heritage, from which sources?
   * - **Stratigraphy**
     - What is there, in what order, and does it hold?
   * - **Sources**
     - Where does this datum come from?
   * - **Archive**
     - Which files do I have, and what became a document?
   * - **Narrative**
     - How do I tell it, and what does it rest on?
   * - **Space**
     - Where is it, and what shape does it have in each epoch?
   * - **Sheets**
     - What does the recording sheet say of this unit?
   * - **Scripting**
     - What can a script do with this graph?

The question is written in the application too: hold the pointer on the name of
a workspace and it appears. For **Study setup** and **Scripting** the tooltip
goes on to name the windows that answer it.

Why questions
-------------

Archaeological work does not run in one direction. A unit drawn in the matrix
sends you to the photograph that shows it; the photograph sends you to the model
made from it; the model raises a doubt about the sequence, and you return to the
matrix. A row of stages would suggest an order that the work does not keep. A
row of questions follows the work as it moves: you go to the workspace whose
question you are asking at that moment, and the study is the same there.

A question also says what belongs in a workspace. *Where does this datum come
from?* needs the documents, the viewer that shows them and the matrix where
their extractions end up. Each workspace opens
the windows that answer its question, and only those.

One study, many windows
-----------------------

The windows of a workspace are views of the same study. A unit selected in the
Outliner is selected in the Graph, in the 3D scene, in the recording sheet and
in the Inspector, in this workspace and in the others. Moving from **Space** to
**Sheets** with SU001 selected brings you to the recording sheet of SU001.

The same window type can serve several questions. A **Graph** window in
**Matrix** mode appears in six of the eight workspaces, because the sequence is
the backbone of every question. In **Study setup** the Graph shows the
**Paradata graph**, because there the question is about the study and its
sources. In **Archive** the Graph stays on its **DTC** tab, because there the
question is about files.

Arrangements are yours
----------------------

The eight arrangements are a starting point. Any window can become another type,
any area can be divided or joined, and a workspace keeps the shape you give it.
A changed workspace shows its name in italics with a small ↺, which puts it back
as it came. An arrangement you use often can become a workspace of your own,
with the **+** at the end of the bar.

The arrangements belong to the person who works, not to the study: they are
kept on the computer (in the browser's storage on the web), apart from the
``em.json``. Two people can read the same study, each in the
arrangement that suits their own questions.

The window types, their modes and the eight starting arrangements are described
in :doc:`/reference/windows` and :doc:`/reference/workspaces`.
