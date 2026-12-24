.. _explanation-models-in-emstudio:

Models in EMStudio: who asks, who answers, who writes
=====================================================

*Why a language model in EMStudio proposes and never decides, and how the
study keeps track of what a model contributed.*

EMStudio asks language models for help in several places: a draft of the
Narrative, the reading of a value, the translation of a text, StratiMiner's
reading of an excavation diary, the search for the sources of a proxy, and any
script or plugin that uses ``em.ai``. In all of them three roles stay apart.

Who asks
--------

A person asks, through a command of EMStudio, or a script or a plugin asks on
the person's behalf. The question leaves from the bridge of EMStudio, never
from the page or from the code of an extension: the keys of the providers and
the token of the node stay there, and a plugin that asks a model declares it
with the permission ``models``, which the trust window shows before the plugin
is turned on.

Who answers
-----------

When EMStudio is connected to a StratiGraph node, the node answers. EMStudio
asks by **role** (a translation, a sheet and its commands, a long reasoning, the
reading of an image, a transcription) and the node chooses the model that
covers it, a *sovereign* one first: a model that runs within the project's
infrastructure and that the node vouches for. The node says each time who
answered, counts the call and gives a receipt.

Without a node, the provider chosen in ``Settings… ▸ Advanced ▸ AI provider``
answers, and EMStudio says plainly what that means: a service of a third party
reads what is sent to it; a model on a server of one's own is *not validated*
until someone vouches for it. Only a node can call a model sovereign.

When the model that would answer belongs to a third party, the person decides.
EMStudio shows the window **Send to a third party's service?**, which names the
service, where it runs and the material of the study still under embargo, with
who deposited it. The yes is the person's alone: no script and no plugin can
give it. The models of the Qwen family are excluded from StratiGraph and are
never asked.

Who writes
----------

A model writes nothing into the study. What it returns is a proposal on the
screen, or a value inside a script. It enters the graph only by a person's
gesture, or by an ``em.write`` of the script or the plugin that asked: one
undo step, and in a room a proposal that waits until a person accepts it.

The act that writes keeps the memory of the help it had. Its provenance node
names each model the act relied on, where the model ran, the receipt of the
call and, when there was one, the person's yes to a third party. A study read
years later still says which sentences a model proposed and who took the
responsibility of keeping them.

See also
--------

- :doc:`/reference/api/em-ai`, the models from a script.
- :doc:`/how-to/rooms/third-party-ai-consent`, the yes step by step.
- :doc:`/how-to/narrative/ai-drafts`, the drafts of the Narrative.
- :doc:`dtc-and-em`, the chain of provenance.
