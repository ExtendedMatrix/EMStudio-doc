.. _how-to-rooms-third-party-ai-consent:

Say yes to a third party's service
==================================

*Decide, in the window* Send to a third party's service?, *whether the material of a study may go to a language model outside the node.*

A StratiGraph node chooses a language model for each task by its role:
translation, reading images, long reasoning, and so on. Some roles can be
covered by a service of a third party, which runs outside the node and outside
your computer. Before anything of a study goes there, EMStudio asks you. The
answer is yours: no script and no plugin can give it in your place (see
:doc:`/explanation/extensions-and-trust`).

Before you start
----------------

The question comes only when the **AI provider** is the StratiGraph node, in
``Settings… ▸ Advanced`` (see :doc:`/reference/settings`), and only when the
node says that the task would go to a service of a third party. A model that
the node runs itself is used without the question.

The window appears for every request of EMStudio that asks a language model:

- the drafts of the narrative (see :doc:`/how-to/narrative/ai-drafts`);
- the table drafted by StratiMiner (see
  :doc:`/how-to/bring-in/build-a-graph-with-stratiminer`);
- the translations proposed with **Propose with AI** (see
  :doc:`/how-to/narrative/translate-the-texts`);
- the readings proposed with **Propose with AI**, the passage of a document
  that a property reads;
- the search for the sources of a proxy with **Look with the AI**, in the
  **Inspector** (see :doc:`/reference/inspector`);
- the scripts and plugins that ask a model through ``em.ai`` (see
  :doc:`/how-to/extensions/python-console`).

Answer the question
-------------------

#. Start the action as usual, for example ask for the draft of a chapter.
#. If the node would pass the task to a third party, the window **Send to a
   third party's service?** opens. It begins with the node's own sentence, as
   the node writes it, and then lists:

   - **Service:**, the model and who provides it;
   - **Where it runs:**, and the node the request goes through;
   - **Material under embargo in this study:**, how many items and who
     deposited them, or «Nothing of this study is under embargo»;
   - how long the yes holds.

#. Press **Send** to let the material go, or **Cancel** to keep it. **Cancel**
   is the button already chosen: pressing :kbd:`Enter` without reading keeps the
   material where it is.

After **Send**, an action of EMStudio repeats its request at once and goes on.
A script or a command of ``em.ai`` has already stopped when the question
comes: a message says «Yes given for this session: run the script or the
command again», and the script runs only when you start it again.

After **Cancel**, nothing is sent, the action ends with the node's sentence,
and the **Log** says «You said no to», followed by the service. The answer, yes
or no, is also written in the receipts that EMStudio keeps on this computer of
the calls to a language model (see :doc:`/reference/file-locations`).

How long the yes holds
----------------------

A yes holds for one session, one node, one service and one study together:

- **the session**: the yes lives only in the memory of this window of
  EMStudio, and is never written on the disk;
- **that node**: another node asks again;
- **that service**: another model, or another provider, asks again;
- **that study**: another study, or another room, asks again.

It is also asked again when the material under embargo in the study changes,
for example when a document under embargo is added.

Take the yes back
-----------------

The yes ends with the session. To take it back before then, do one of these:

- close EMStudio, or reload the page in the web version;
- choose another node, in the chip's panel;
- leave the node (**Log out of this node**, in the tab **Me** of the chip's panel)
  or log in as another user (see :doc:`sign-in`).

At the next request the window asks again.

The warning for a model outside the node
----------------------------------------

When the **AI provider** is not a node, there is no node to ask, and EMStudio
says what the choice means instead of asking. Before the first call of the
session to a given model, a message begins with «Before the first AI call of
this session:». For Claude, it says that Claude is an external service and that
what it writes leaves this computer for Anthropic. For an OpenAI-compatible
model, it says that without a node nobody has validated the model, and that
what it writes is attributed with the model, the address and «not validated»,
even when it runs on this computer. The message is said once per model and
session, and nothing waits for an answer.

What you get
------------

The material of the study goes to a third party's service only with your yes,
given for that node, that service and that study, until the session closes.

See also
--------

- :doc:`/reference/settings`, section **AI provider**.
- :doc:`/explanation/extensions-and-trust`, on the permission **models** of the
  plugins and the yes that belongs to the person.
- :doc:`/how-to/extensions/python-console`, for ``em.ai`` in scripts.
