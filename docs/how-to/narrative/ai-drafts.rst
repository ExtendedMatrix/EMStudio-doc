.. _how-to-narrative-ai-drafts:

Draft with AI and validate
==========================

*Ask for a draft and validate it before it becomes yours.*

A model can write a first draft of a chapter from what the graph says about
what the chapter narrates: the actions of an activity in stratigraphic order, its epochs,
the evidence already recorded. The draft enters the story as a paragraph marked
**AI draft**, with the name of the model, the date and what was asked. It
becomes part of the story when a person reads it and puts their name on it.
Until then it stays out of the exported files.

Before you start
----------------

- The chapter must narrate an epoch or an activity: choose it in
  **Narrates** in the chapter's **Inspector** (see
  :doc:`write-the-narrative`). The **Introduction** of a proposed story
  narrates nothing, so it has no draft button.
- To validate you need an identity: an ORCID iD declared or verified in the
  panel **Who you are** (see :doc:`/how-to/rooms/sign-in`).
- The request passes through EMStudio's bridge, which holds the key and asks
  the model, or the node. When the bridge does not answer, EMStudio says so
  and nothing is written.

Choose who writes the draft
---------------------------

The provider is chosen once, in ``Settings… ▸ Advanced``, section
**AI provider**. If you ask for a draft before choosing one, EMStudio opens that
section by itself with the line **To ask for a draft you need an AI provider:
save it here and the draft starts by itself**.

#. In **Provider**, choose one of the four providers:

   **Claude (Anthropic)**
      An external service: what the model writes leaves this computer for
      Anthropic. It needs an API key (step 3).

   **Echo — local trial, no key**
      Writes a fixed text without a model and without a network: useful to try
      the gestures.

   **OpenAI-compatible model (Ollama, llama.cpp, vLLM…)**
      A model on this computer or on a project's server. Write its address in
      **Server address (OpenAI-compatible)**, for example
      ``http://localhost:11434/v1``. Without a node nobody has validated the
      model: what it writes is attributed with the model, the address and «not
      validated», even when it runs on this computer.

   **StratiGraph node (by role)**
      The node EMStudio is connected to, with your sign-in (see
      :doc:`/how-to/rooms/sign-in`). The node chooses the model for each task
      by its role, sovereign models first, and says who answered: a draft asks
      the role *long reasoning*, a translation the role *translation*.

   A line under the form says what the choice means for the sovereignty of
   the data.
#. Choose the model. With **Claude (Anthropic)**, leave
   **Model (empty = the provider's default)** empty, or write the name of a
   model. With an OpenAI-compatible server or a node, **Models offered** lists
   the models that answer: a node groups them under **Roles of the node** and
   **Models**, and its first choice, **— each task asks its own role —**,
   leaves the choice to the node. **Ask again** asks for the list once more,
   and **Write by hand…** brings back the field. The models of the Qwen family
   are excluded from StratiGraph: they appear under **Excluded** and cannot be
   chosen; a Qwen name written by hand is refused, and the page says so as soon
   as it is typed.
#. With **Claude (Anthropic)** only, paste the key into **API key** and press
   **Save key**. The key fields appear for this provider alone: the Anthropic
   key is never sent to another address.

   .. tab-set::
      :sync-group: platform

      .. tab-item:: Desktop
         :sync: desktop

         The key goes into the system keychain and stays there for the next
         sessions. EMStudio's bridge restarts to receive it, so the key
         cannot be saved while a draft is being written. Beside the field EMStudio shows
         **✓ key set**.

      .. tab-item:: Web
         :sync: web

         The key is kept in the memory of the bridge for this session only,
         and is not saved: you paste it again in a later session. Beside the
         field EMStudio shows **✓ session key — not saved**.

The key never enters the ``.em.json`` and cannot be read back from the window:
you can replace it or remove it with **Remove**. The provider and the model are
described in :doc:`/reference/settings`.

.. image:: /_static/screens/settings/ai-provider-node.png
   :alt: Settings, Advanced, AI provider with StratiGraph node (by role) chosen: the list Models offered drawn open, with each task asking its own role, the roles of the node and two models of an example node, and the lines under it on the models found and on sovereignty.

Before the request leaves
-------------------------

EMStudio says where the text goes before it goes:

- with **Claude (Anthropic)** or an OpenAI-compatible model, the first request
  of the session to that provider and model shows a message that begins
  **Before the first AI call of this session:** followed by what the choice
  means. It is said once, and nothing is asked;
- with a node, when the node would pass the task to a service of a third party,
  outside the ecosystem, EMStudio asks first in the window
  **Send to a third party's service?**. It names the service, where it runs and
  through which node, and the material under embargo in the study with who
  deposited it. **Cancel** is the default; **Send** holds until the session
  closes, for that node, that service and that study, and is asked again if
  the material under embargo changes. After **Cancel** nothing is sent. The
  whole gesture is described in :doc:`/how-to/rooms/third-party-ai-consent`.

Ask for a draft
---------------

#. In **Write**, move the pointer over the title of a chapter that narrates an
   epoch or an activity, for example *Virtual Activity 2: colonnade*, and press **AI draft**.
   The button is always visible on the chapter you are writing in.

   The same request starts from **ask for a draft** in an empty paragraph of
   the chapter, from **AI-assisted draft** in the **+** menu, and from the
   chapter's **Inspector**, section **AI support**.
#. The chapter shows **drafting «…» — the model is writing…** while the model
   works. A model takes some seconds; you can go on writing elsewhere.
#. The draft arrives as a new paragraph at the end of the chapter, and the
   message says how many paragraphs wait for a person.

The model receives only the context of what the chapter narrates. The draft is asked in
the language of the story: the story's **Inspector** has
**Language of the story**, and when none is declared the language is read from
the paragraphs already written. In the chapter's **Inspector**, **Draft in**
chooses another language for one request, and the button then reads
**Ask for a draft in** followed by that language.

Validate the draft
------------------

Under the paragraph a strip says **AI draft**, the name of the model, the date of
the request and **prompt**: a click on **prompt** selects the node that records
what was asked.

#. Read the paragraph and correct it in the page as you would any other text.
#. Press **✓ I checked it** on its strip. Your name is put on the paragraph: the
   strip now reads **endorsed** with a ✓ and your name.
#. When a chapter holds several drafts, **✓ Verify the chapter** in the
   chapter's bar, or in its **Inspector**, signs every one of them, one act per
   paragraph.

**retract** on the strip takes your name off: the paragraph reads as a draft
again. If a validated paragraph is changed later, the strip says that it was
changed after you verified it, and it waits for a new verification.

The **Index** counts, chapter by chapter, the AI paragraphs not verified yet.

What you get
------------

A paragraph that says who wrote it and who answers for it. The head of the story
lists the people who signed under **edited by**, and the models under
**with the assistance of**. The request is recorded in the graph as a node, with
the documents the briefing rested on, so that the question «how do I know this»
holds for the machine's text too. Paragraphs that nobody has verified stay out
of the exported files, unless you choose otherwise at export time (see
:doc:`export-the-narrative`).

See also
--------

- :doc:`/reference/settings` for the **AI provider** section.
- :doc:`/how-to/rooms/third-party-ai-consent` for the window
  **Send to a third party's service?**.
- :doc:`translate-the-texts` for the translations that the same provider
  proposes.
- :doc:`/reference/desktop-and-web` for where the key is kept.
- :doc:`/explanation/narrative-as-graph` on authorship made explicit.
- :doc:`/explanation/models-in-emstudio` on who asks, who answers and who
  writes.
- :doc:`/reference/api/em-ai` for asking a model from a script.
