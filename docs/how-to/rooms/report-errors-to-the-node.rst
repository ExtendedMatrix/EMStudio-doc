.. _how-to-rooms-report-errors-to-the-node:

Send EMStudio's errors to the node's register
=============================================

*Decide whether the errors that EMStudio meets go to the register of problems of your node, and give the node's case number to whoever looks after it.*

A StratiGraph node can keep a register of problems: the errors that the tools
meet while they work with it, each under a case number, so that whoever looks
after the node can find them and correct them. EMStudio sends its errors to that
register only if you say yes, node by node. Until you answer, nothing is sent.

Before you start
----------------

The question comes only from a node that receives the errors of the tools. A
node that does not receive them asks nothing, and EMStudio sends it nothing.
The question comes after you have logged in to the node (see :doc:`sign-in`),
because the node takes a report only from a person who has logged in.

Answer the question
-------------------

.. image:: /_static/screens/dialogs/error-consent.png
   :alt: The question about EMStudio's errors to the register of a node: what is sent, what is never sent, to whom and for how long, with See what is sent, No and Yes.

#. Log in to the node. The first time, the window **EMStudio's errors to the
   register of …?**, followed by the node's name, opens. It says why the node
   asks, and then:

   - **What is sent**: the error and its trace, the version of EMStudio, the
     system, and what you were doing, as the name of the gesture;
   - **Never**: names of files or units, disk paths, the graph's contents,
     tokens;
   - **To whom**: the operator of that node, and nobody else;
   - **For how long**: the number of days the node keeps a report after the last
     time, before it deletes it.

#. To read the exact message before you answer, press **See what is sent**. It
   shows the message built from the last error met in this session, or from an
   example, by the same function that sends it.
#. Press **Yes** or **No**. The two buttons weigh the same and neither is chosen
   in advance: :kbd:`Enter` does not answer for you.

The **✕** of the window, **Answer later (nothing is sent)**, and :kbd:`Esc` leave
the question without an answer: nothing is sent, and the node asks again at the
next access. The **Log** records each answer.

What is never sent
------------------

Before a report leaves, EMStudio takes out of its text the names and identifiers
of the units, graphs, files and rooms you have open, the paths on the disk, the
addresses (keeping only the name of the file of code where the error happened),
the text between quotation marks, e-mail addresses, ORCID iDs and every kind of
token or password. The node cleans the report again when it arrives.

When an error is met
--------------------

Every error that EMStudio meets leaves a line in the **Log**, beginning with
**Error:**, already cleaned. The same error is said once a minute at most.

With your **Yes**, the report also goes to the node, and a message gives its case
number: **Error: … — sent to the register of …, case …**, for example case
``P-1A2B3C4D``. Give that number to whoever looks after the node: it is how they
find the report.

Without network, or before you have logged in again, the report waits on this
computer, and the message says that it will go when the node answers. Up to
twenty reports wait, the oldest going first when there are more; they leave when
the network comes back or at the next access to the node, and a message says how
many were sent. A report that the node refuses is not sent again, and the
**Log** says why.

When the node answers with an error
-----------------------------------

When a request to the node fails on the node's side, the node writes the problem
in its own register, whatever you answered to the question. When its answer
carries the case number, EMStudio writes it once in the **Log**: **… answered … on …: the
problem is recorded in its register as …. Give that number to whoever looks after
the node.** The line names the node, the status of the answer and the route of
the request, never the name of a room. Keep the number for whoever looks after
the node.

Change your answer
------------------

#. Open ``Settings… ▸ Connections`` and find **EMStudio's errors to the node's
   register**.
#. Each node that has asked is listed with its state (**Yes, since …**, **No,
   since …** or **Not answered yet**), and with how many reports are waiting for
   the network.
#. Press **No** or **Yes**. **See what is sent** shows the exact message, as in
   the question.

A **No** after a **Yes** takes back what you sent: the reports you sent to that
node are deleted from its register, and the **Log** says how many. If you are
not logged in to that node, the withdrawal is made at the next access, and the
list marks it as **to be taken back at the next access**. Until a node has asked,
the section says that no node has asked yet.

What you get
------------

The errors of EMStudio reach the register of a node only with your yes, given to
that node and changed whenever you wish, cleaned of every name of your work; and
a case number, for each problem of the node, to give whoever looks after it.

See also
--------

- :doc:`sign-in`, to log in to a node.
- :doc:`/reference/settings`, section **EMStudio's errors to the node's
  register**.
- :doc:`third-party-ai-consent`, the other yes that belongs to you.
- :doc:`enter-and-share-a-room`, for a room that does not open.
