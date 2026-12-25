.. _how-to-narrative-translate-the-texts:

Translate the texts of the graph
================================

*Add a translation beside a text of the graph, have it verified, and keep it
in line with the original.*

The texts of a study are written in the language of whoever wrote them: the
description of a unit, the reading of a document, the history of a find. A
translation does not replace them. It is a node of its own beside the
original, which says into which language it goes, who made it, when and how:
by hand, from a published edition, or proposed by an AI. The original never
changes. When the original is corrected later, the translation says that it
has to be realigned.

Before you start
----------------

- Open a study and select a node whose description is written, for example a
  document such as *D.04* of the Templu Mare file.
- The translation carries the name of the translator: declare or verify your
  ORCID iD in the panel **Who you are** (see :doc:`/how-to/rooms/sign-in`).
  Without an identity, EMStudio opens that panel and saves nothing anonymous.
- To have a translation proposed by an AI, choose a provider in
  ``Settings… ▸ Advanced ▸ AI provider`` (see :doc:`ai-drafts`).

Declare the language of the original
------------------------------------

Under every text that the datamodel marks as written in a natural language,
the **Inspector** shows a row of languages: the description of a node, and the
value of a property such as a history of interventions. The names are never
translated: a name is an identity, not a text.

The first pill of the row is the original:

- **la · original** when the node declares its language;
- **it · original · from the study** when the node declares none and the study
  has a working language;
- **? · language not declared** when neither says it. EMStudio never guesses
  it.

#. Click the pill of the original. A menu offers **— declare the language —**,
   the common languages and **other… (type a tag)**, which asks for
   **A BCP 47 language tag (it, en-GB, grc, und…)**.
#. Choose the language. It is written on the node, as one step of the history.
   **— as the study —** takes the node's own language away, and the text takes
   the study's language again.

When texts have no language and the study declares none, the **Warnings** sheet of the
**Tabular** window says how many, with **declare the study's language…**: a
language chosen there becomes the working language of the study, and every
text without a language of its own takes it. When EMStudio can recognise the
languages from the words of the texts, a second row offers
**Recognise the languages…**. The window **The languages of** followed by the
number of texts groups them by language, each group ticked, with the names of
the nodes; **Apply** writes the language on the ticked nodes, in one step of
the history. The recognition is made by EMStudio on this computer: no AI
provider is asked, and the language written is cleaning, with no mark of
assistance.

Add a translation
-----------------

#. In the row of languages, press **+ translate**. The window
   **Facing text** opens, with the name of the node in its title.

   On the left, under **Original**, the text as it was born, which you read
   but do not change. On the right, under **Translation**, the language of
   the translation, proposed from the language you show the texts in, and the
   field **Write the translation…**.
#. Choose the language of the translation, if it is not the proposed one.
   The original's own language is not offered: a translation goes into
   another language.
#. In **Method**, choose how the translation is made:

   **by hand**
      You write it.

   **from an edition**
      You copy it from a published translation. Choose
      **the document of the edition…** among the documents of the graph: the
      translation is linked to it. When the graph has no document that can be
      the edition, the window says **No document of the graph can be the
      edition: add the edition as a document first.**

   **AI**
      Press **Propose with AI**. The window shows **Asking the AI…** while the
      model works, then puts the proposal in the field, where you correct it.
      The button stays grey until the language of the original is declared.
#. Tick **ask for a review («to review»)** if the translation should be read
   by somebody else before it counts. For an AI translation the box is ticked
   and cannot be cleared: it always waits for a person.
#. Check the **Translator** line: it shows your name and your ORCID iD. When
   no identity is active it reads **say who you are**, which opens the panel.
#. Press **Add the translation**. A message confirms it, with
   ``Edit ▸ Undo`` to take it back.

The row of languages now holds a pill for the translation, with its language
and a sign of its state: **✓** verified, **◐** to review, **✦** AI, to verify,
**↻** to realign. A pill with no sign is a translation that waits for nobody.
Hovering a pill shows its language, its state, its method and its translator;
a click opens it again in **Facing text**, where **Save changes** keeps a
correction.

.. image:: /_static/screens/narrative/facing-text.png
   :alt: The window Facing text on D.11: the Italian original on the left, the English translation on the right, the Method AI chosen, the box ask for a review ticked and greyed, the Translator line, and the buttons Close and Add the translation.

The same window opens from other places:

- **Facing text** in the **Viewer & card**, beside the row of languages, for
  a document whose medium is a text: when the document is read through a
  passage, the window opens on that passage;
- **Facing text** in the **Inspector** of a translation that waits for a
  person, and in the **Warnings** sheet beside its row.

How the AI is asked
~~~~~~~~~~~~~~~~~~~

**Propose with AI** uses the provider chosen in ``Settings… ▸ Advanced ▸ AI provider``, the same one that
writes the narrative drafts, and the request passes through EMStudio's bridge.
With **StratiGraph node (by role)** the node is asked for the role
*translation* and chooses the model. If no provider is ready, EMStudio opens
``Settings… ▸ Advanced ▸ AI provider``, and the facing text opens again once
the provider is saved.

Before the request leaves, the same notices as for a draft apply: the message
**Before the first AI call of this session:** for Claude or an
OpenAI-compatible model, and the window **Send to a third party's service?**
when a node would pass the text to a service outside the ecosystem (see
:doc:`/how-to/rooms/third-party-ai-consent`). After **Cancel** nothing is
sent, and the facing text says that the AI did not answer.

The proposal enters the graph as made with AI, with the name of the model:
**Made with AI: it stays among the warnings, and out of what is published,
until a person verifies it.**

Verify a translation
--------------------

A translation made with AI, or one for which a review was asked, waits for a
person.

#. Open it in **Facing text** and read it beside the original.
#. Press **✓ Verify and sign**. The window shows **Verified by** with your
   name, your ORCID iD and the date, and the pill takes the sign **✓**.

The **Warnings** sheet of the **Tabular** window collects what waits, under the
tab **To do**, which says how many are to verify: «the translation en was made
with AI, to verify», «the translation it asks for a review». Each row has
**Facing text**, and **Verify** signs it from there; **Verify all**, with the
number, signs them together. The tab **Verified** lists what has been
verified, by whom and when, under **What**, **Verified by** and **When**: a
verification is a signature, which stays in the graph and leaves with it. The
**Inspector** of the translated node says the same in one line: **Verified
by** followed by the name and the date, or **Waits for a person:** followed by
the reason.

.. image:: /_static/screens/narrative/warnings-to-do.png
   :alt: The Warnings sheet of the Tabular window, magnified, on the tab To do: the row of D.11 says that its English translation was made with AI and is to verify, with the buttons Verify and Facing text.

Realign a translation with the original
---------------------------------------

When the original is changed after a translation, the translation no longer
says what the original says. Its pill takes the sign **↻**, and beside it the
row offers **↻ Realign**. Only a translation brought in line with the new text closes this state.

#. Press **↻ Realign**. **Facing text** opens with
   **The original that was translated** above **The original today**, and the
   translation to touch up on the right. When the old text is no longer in
   the history of this session, the window says so and shows only its digest.
#. Correct the translation.
#. Press **Realign with the original**. The corrected text becomes a new
   translation of today's original; the previous one stays in the graph as its
   history, with its translator and its signature.

A translation to realign is among the warnings too: «the translation en is to
realign — the original changed».

Show the texts in another language
----------------------------------

In ``Settings… ▸ General``, section **Texts of the graph**,
**Show the texts in** chooses the language in which the texts of the graph are
shown where a translation exists. It starts from
**the interface language** (with its name). Where a translation exists, the
**Inspector** shows it under the row of languages, marked **translated from**
with the language of the original and the sign of its state; elsewhere it
shows the original. The originals never change.

A value taken from a vocabulary and not reconciled yet keeps the language of
its label: a translation by hand of it is a bridge, and the row says that it
is withdrawn when you reconcile the value (see
:doc:`/how-to/extensions/vocabularies`).

What you get
------------

Texts that can be read in more than one language without losing the original:
each translation says who made it, how and when, whether a person has verified
it, and whether it still says what the original says. A translation made with
AI stays among the warnings, and out of what is published, until somebody signs
it.

See also
--------

- :doc:`ai-drafts` for the AI provider and the drafts of the narrative.
- :doc:`/how-to/rooms/third-party-ai-consent` for the window
  **Send to a third party's service?**.
- :doc:`/reference/settings` for **Texts of the graph** and **AI provider**.
- :doc:`/reference/inspector` for the Inspector of the nodes.
