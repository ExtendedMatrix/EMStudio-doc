.. _how-to-rooms-sign-in:

Log in with ORCID and to a node
===============================

*Declare who you are and reach your StratiGraph node.*

Two things are asked of whoever works online, and EMStudio keeps them apart.
The **author** is who signs, on this computer: the person whose ORCID iD goes on
the stamps, the versions and the paradata. The **node** is the StratiGraph
server that keeps the rooms, and your **account** on it is how the node knows
you. The two are tied by the same ORCID: when the node's account and the author
of this computer carry the same iD, they are one person.

Both live in one panel: click the chip at the top right of the window (it reads
**Who signs?** until an author is declared). Beside your name the chip shows
where you are working: **On this computer** with its sign, the application you
are linked to (**Blender**), or the room with the faces of who is in it. The
panel has three tabs, each with a dot in its title, green when it is done and
hollow when something is still to do: **Me** (the author and your account on
the node), **Where you work** and **My space**. The label at the left of the
status bar (:kbd:`⇧⌘L` on the Mac, :kbd:`Ctrl+Shift+L` elsewhere) opens the
same panel on the tab **Where you work**.

Say who signs
-------------

An author can be declared offline: nobody has to confirm it for you to start
working and saving.

.. image:: /_static/screens/menus/who.png
   :alt: The chip's panel with its three tabs, Me, Where you work and My space; the tab Me shows the section Author with the button Say who signs…, and below it the section Node and account.

#. Open the chip's panel. In the tab **Me**, section **Author**, press **Say who signs…**.
   The panel **Who you are** opens.
#. Under **Declare your ORCID iD**, type the iD (``0000-0000-0000-000X``) and,
   if you wish, your name. Press **Declare**. EMStudio checks the shape of the
   iD and its check digit: an iD with one wrong or two swapped digits is
   refused with the reason.

The chip now shows your name, with a dashed ring around the initials: the
identity is *declared*. You can work, stamp and save; publishing as that person
needs a verification. Once verified the ring is solid, and green when a node
has accredited you.

To change the name later, or to keep several people on one field laptop, use
**Edit in Settings ▸ Identity**: the **Identity** tab of ``Settings…`` lists the
identities known on this computer, with **Use** and **Forget** for each (see
:doc:`/reference/settings`).

Verify the iD with ORCID
------------------------

#. In the tab **Me** of the chip's panel, press **Verify with ORCID…**.
#. In the panel **Who you are**, the line **Verify with ORCID** says which way
   the verification will take, once EMStudio has checked that ORCID can be
   reached. Press **Verify with ORCID**.

   .. tab-set::
      :sync-group: platform

      .. tab-item:: Desktop
         :sync: desktop

         ORCID opens in the system's browser. Log in there; EMStudio comes
         back by itself and reads your verified iD. If it does not come back,
         the page shows a code: paste it in the field **Paste ORCID's answer**
         of the panel and press **Use it**.

      .. tab-item:: Web
         :sync: web

         In the web version on a node's default configuration, the
         verification goes through the node's own ORCID login: the line says
         **ORCID, through the node**, followed by the node's name. The page
         goes to the login page and comes back with the iD verified. A web page
         with an ORCID client of its own, set in **Settings… ▸ Identity**, goes
         straight to ORCID instead.

The identity is now *verified*. If ORCID verifies a different iD from the one
you declared, nothing is changed and EMStudio says so: only you know which of
the two is the mistake.

Choose your node
----------------

.. tab-set::
   :sync-group: platform

   .. tab-item:: Desktop
      :sync: desktop

      The desktop application has no node until you choose one.

      #. In the tab **Me** of the chip's panel, under **Node and account**,
         press **Choose a node…**. The list **Choose the node** opens inside
         the panel.
      #. EMStudio looks in four places, and groups what it finds: **This
         computer**, **The local network (found by themselves)**, **Saved**, and
         **By hand**. Each node says whether it answers, its version and the
         ways in it offers. To use a node that is not listed, type its address
         under **By hand** (``https://…``) and press **Try**.
      #. Press **Use this node** beside the node you want. A saved node can be
         chosen even when it does not answer now: the status bar says when it
         answers again.

      Under **This computer**, **Turn on a node on this computer** starts a
      personal node: it listens to this computer only, and the files
      stay in your folders. **Open to the local network…** lets the other
      computers of the network reach it, after a question that says who will be
      able to come in; **Close to the network** and **Turn it off** undo it.

   .. tab-item:: Web
      :sync: web

      The node is the one that serves the page, found from its address
      (``…/em/studio/``): the step **Node** is already done. **Another node…**
      opens the list **Choose the node**, where the saved nodes and an address
      typed under **By hand** are checked. The search of the local network and
      the personal node of this computer belong to the desktop application: the
      list says that they are not available here.

The nodes this computer knows are kept in the **Connections** tab of
``Settings…`` (**List of nodes…** in the tab **Me** of the chip's panel opens it):
each one can be made the default, edited, tested and removed, and **Add a
node…** opens the same list to add one.

While something is still missing, the tab **Me** says it in one line at its top,
and marks the section concerned: *To do: say who signs*, *To do: choose a node*,
or *To do: log in to the node … — with ORCID or with the node's password*.

Log in to the node
------------------

#. In the tab **Me**, under **Node and account**, one line says the node,
   whether it answers and how you logged in (at first **not logged in**), with
   the buttons to log in beside it. **Another node…** below it opens the node
   selector in place.
#. Press **Log in with ORCID**: the node logs you in through ORCID and accredits
   you, so that you may publish on it. Where the node has no internet, press
   **Log in with the node's password** instead and give your iD and the password
   that the node's manager gave you: the node attests who you are, without
   ORCID.

   .. tab-set::
      :sync-group: platform

      .. tab-item:: Desktop
         :sync: desktop

         The node's login page opens in the system's browser. Log in there:
         EMStudio comes back by itself. If it does not, copy the address the
         browser was sent to (it starts with
         ``org.extendedmatrix.emstudio:/oidc-return``) and paste it in the
         field **Paste the node's answer** of the panel **Who you are**, then
         press **Use it**. The desktop application logs in only when you ask.

      .. tab-item:: Web
         :sync: web

         The page goes to the node's login page and comes back to where you were,
         with the study you had open still on it. While the node's session is
         alive, EMStudio renews the access by itself.

#. Back in the panel, the node's line reads **accredited** (with ORCID) or
   **logged in as declared** (with the node's password), followed by the name the
   node knows you by. The tabs **Me** and **My space** get their green dot, and
   **My space** lists your rooms on the node. Before you log in, **My space** is
   a single line that says so, with the button to log in.

If the node knows you by another name than the author of this computer, the
panel says so in one line: in a room, what you do is signed by the node's
person.

At the first login to a node that receives the errors of the tools, EMStudio asks
whether its errors may go to that register: **EMStudio's errors to the register
of …?**. Nothing is sent until you answer, and the answer holds for that node
only (see :doc:`report-errors-to-the-node`).

Log out
-------

**Log out of this node**, in the tab **Me**, forgets this session's access and
closes the room you are in; your identity on this computer stays. **Log in as another user** logs out of the node and asks for user and password again. **Log out of this identity**, at the foot of the panel **Who you are**, forgets the author
on this computer; what was already signed keeps its signature.

What you get
------------

An author who signs what you do, declared or verified, and a session on a node
with the access the node gave you. Creating a room and bringing a study into
one need them: when one is missing, the gesture opens this panel on the tab
that holds it, says what it needs, and goes on by itself once it is done.

Publishing is not a step of this panel: **Publish…**, at the top right, opens
its own flow, in three parts: **What** (the study and what is held back as
study-only), **Who signs, and where** (the node and the room) and **Licence
and embargo**. When something is missing (nobody signs, the iD is not
verified, you have not logged in to the node, no room is chosen) the flow says it in
its own place with the button that does it, and goes on from where it was once
it is done; after a login to the node it opens again by itself. **Publish…**
in the tab **My space** opens the same flow (see :doc:`publish-to-the-node`).

See also
--------

- :doc:`create-a-room` and :doc:`enter-and-share-a-room`, the next steps.
- :doc:`report-errors-to-the-node`, the question about EMStudio's errors.
- :doc:`/reference/settings`, the tabs **Identity** and **Connections**.
- :doc:`/reference/desktop-and-web`, for the other differences between the
  desktop application and the web version.
- :doc:`/explanation/open-enter-create`, on where the copy you edit lives.
