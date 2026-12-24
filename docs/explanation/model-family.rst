.. _explanation-model-family:

The family of a model
=====================

*A model and its versions form a family; its master is a father without authority.*

A representation model is rarely one file. The survey of a wall produces a
dense textured mesh; from it come a lighter version for the web, one for a
phone, one for a realtime engine, sometimes a tileset that streams the whole
survey, or a geometry without colour for a 3D print. All of them show the same
thing. EMStudio reads them as one **family**, and reads the family from the
model's resource, the node that holds the files and their addresses. The model
itself carries no address of its own: the address belongs to the resource, so
that a file is named in one place.

The master
----------

At the head of the family stands the **master**: the most resolved version
*with colour*. EMStudio proposes it from what the graph says of each version,
and a person confirms it with **Confirm as master**, which records who
confirmed it and when. A family has one master; confirming another takes the
confirmation from the first.

The master is a *father without authority*. The versions descend from it, and
when it is there it says where to start from to remake a higher version. It
does not make the other versions less true, and its absence does not make the
family incomplete. A model received without its master, or an excavation too
large to be kept as one textured geometry at full resolution, has a family
whose master is not available, and EMStudio says so plainly: **master not
available: the head of the family is …**, naming the version from which the
family can be read.

This is why the master is proposed and then confirmed, and never imposed. Many
programs write *master* on every model they produce; EMStudio reads those
marks as proposals. Saying which version is the master is a judgement about the
survey, and it is signed by the person who makes it.

Versions and alternatives
-------------------------

Under the master stand its **Versions**: the geometries made for a use, each
with its level of detail and the uses it serves. A dense geometry without
colour is not a master, however many polygons it has: it is a version for
print, and **Mark as print** says so. A tileset is an **alternative**: another
way of showing the same thing, which can be read and streamed but cannot be
edited, and which does not enter Blender.

The density of a master follows one rule, so that a family stays usable as the
surveyed area grows: full density on a small area, a fixed weight for each
piece on a larger one, and beyond that the survey divided into tiles, each tile
with its own master. A container of tiles shows each of them with the state of
its master and its levels.

Where the family is read
------------------------

The family of a model or of a container opens at the head of its **Versions**
in the **Inspector** (see :doc:`/reference/inspector`). The versions for each
use are made in the **Archive** workspace (see
:doc:`/how-to/archive/versions-for-each-use`), and each one is stamped as
derived from the master it comes from, so that its chain can be read back to
the head of the family (see :doc:`dtc-and-em`).
