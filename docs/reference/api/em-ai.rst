.. _reference-api-em-ai:

em.ai: language models from Python
==================================

*How a script or a plugin asks a language model in EMStudio: the sources, the
roles, the question and what it returns, the round of work, the count, the deposit
of a result, and the reference of the interface.*

``em.ai`` lets a script in the **Python console** or the **Script Editor**, or
a plugin, ask a language model without a client of its own and without a key.
s3Dgraphy declares the interface; EMStudio gives it through its bridge. Where
no host gives it (the command line, EM Tools), ``em.ai.available`` is
``False`` and every call raises ``em.NotAvailable``.

The rules
---------

- **The script asks, the bridge calls.** The key of a provider and the token of
  a node stay in the bridge. No answer, error or printed value carries them, so
  a plugin that uses ``em.ai`` declares no permission to reach the network.
- **A plugin declares the permission models.** ``ask``, ``job`` and ``deposit`` need the
  permission ``models`` in the envelope of the plugin; the trust window says it
  as «may send text to the language models». ``sources`` and ``models`` need
  nothing, and neither does the person's own code in the console or in the
  Script Editor.
- **The yes to a third party's service is the person's.** When the model that
  would answer is a service of a third party, EMStudio asks the person in its
  own window, **Send to a third party's service?** No argument of ``em.ai``
  and nothing a plugin or a script can call gives that yes. Without it,
  ``ask`` stops with the node's sentence, and EMStudio opens the window; after
  **Send**, run the script again (see
  :doc:`/how-to/rooms/third-party-ai-consent`).
- **The Qwen family is never asked.** Its models appear in ``em.ai.models()``
  as *excluded*, with the reason, and ``ask`` refuses them by name.
- **Nothing is written from em.ai.** What a model produces is text, or the
  JSON a schema asked for, inside the script. It reaches the graph only through
  an ``em.write`` of the script or of the plugin: one undo step, or a proposal
  in a room. The provenance node of that act names, by itself, each model the
  run asked, where it ran, its receipt and the person's yes when there was
  one.

The three sources
-----------------

``em.ai.sources()`` says where the models come from and which source ``ask``
uses now:

- **a StratiGraph node** EMStudio is connected to and logged in to: every
  question goes there, by role, and the node chooses the model (a sovereign
  one first), counts the call and gives its receipt;
- **an OpenAI-compatible server** (a project's server, vLLM, LiteLLM), at the
  address of ``Settings… ▸ Advanced ▸ AI provider``;
- **Ollama** on this computer.

Without a node, ``ask`` uses the provider chosen in ``Settings… ▸ Advanced ▸
AI provider``, with the same answer and a receipt kept on this computer.

Ask
---

.. code-block:: python

   job = em.ai.job("Units from the excavation diary", max_calls=5, max_tokens=40000)
   got = em.ai.ask(text, role="sheet_and_commands", job=job,
                   json_schema={"type": "object", "properties": {
                       "units": {"type": "array", "items": {"type": "object"}}}})
   if got["warning"]:
       print(got["warning"])
   with em.write("Units proposed by a model", volatile=bool(em.ai.room)) as tx:
       for u in got["answer"]["units"]:
           tx.add_node("US", u["name"], description=u.get("description", ""))

``em.ai.ask`` returns a dictionary:

``answer``
   The answer: the text, or, with ``json_schema``, the JSON value already read
   and checked against the schema. An answer that is not valid JSON for the
   schema is an error, and the call is counted all the same.
``text``
   The text as the model wrote it.
``answered_by``
   Who answered: the model, where it runs, whether it is sovereign, its
   provider and its standing.
``attribution``
   The same in one line, as EMStudio writes it beside the result.
``call_ref``
   The receipt of the call: the node's, or a local one (``local:…``) kept in
   ``~/.s3dgraphy/ai/receipts.jsonl``, which records the model, who called, the
   tokens and the fingerprint of the question, never its text.
``seconds``, ``tokens``
   How long the call took, and the tokens in and out; without a node they are
   estimated, and marked so.
``warning``
   The sentence to show before the answer travels further: for a model nobody
   has validated, or a service of a third party; it adds who deposited the
   material still under embargo, when the study holds some. ``None`` for a
   sovereign model.
``where``, ``role``, ``job``
   ``"node"`` or ``"local"``, the role asked, and the round with what it has
   spent.

The round, the count, the deposit
---------------------------------

``em.ai.job(name, max_calls, max_tokens)``
   Opens a round of work with a ceiling. Each ``ask`` that names the round
   counts against it; once the ceiling is reached, the next ``ask`` is refused
   with a sentence that suggests opening another round. On a node the node
   keeps the count; without a node the bridge keeps it while it runs.
``em.ai.usage()``
   How much was asked, and of which models: the node's count for this person,
   or this bridge's count since it started.
``em.ai.deposit(path, dtc, call_ref)``
   Deposits a file that a model produced in the room this session belongs to,
   with its provenance record (the profile ``em-bucket-dtc/1``) and the
   receipt of the call. The node writes the provenance from its own receipt.
   It needs a node, a room and a receipt of the node: a local receipt is
   refused, and so is a file over 64 MiB.
``em.ai.where``, ``em.ai.room``, ``em.ai.calls``
   ``"node"`` or ``"local"``; the room the session belongs to, or ``None``; the
   calls this run has made so far.

Reference
---------

.. include:: /reference/_generated/api/em-ai.rst

See also
--------

- :doc:`/explanation/models-in-emstudio`, who asks, who answers, who writes.
- :doc:`/how-to/extensions/python-console`, section *Ask a language model from
  a script*.
- :doc:`/extending/permissions-and-trust`, for the permission ``models``.
- :doc:`node-endpoints`, for the routes of the node that ``em.ai`` reaches
  through the bridge.
