.. _reference-api-em-app:

em.app in EMStudio
==================

*The application half of em: the selection, the views, the Space, the
Matrix, the Narrative, the workspaces and the windows, as a script reaches them
in EMStudio.*

``em.app`` is the part of ``em`` that the hosting program gives. s3Dgraphy
declares what every host offers (the selection, a view brought to the front, a
message, the camera of the Space, a point picked, the commands); EMStudio gives
all of it and more: the layers and the epoch of the Space, its sidebar and its
toolbar, a picture of an epoch drawn off screen, the Matrix of an epoch as an
SVG, the block of the Narrative the person is on, the workspaces and the
windows. In EM Tools for Blender ``em.app`` has the common part only; on the
command line every call answers *no application*, and ``em.app.available`` is
``False``.

Each call is a request that the page of EMStudio carries out, in the order the
script makes them. A call that reads the state of the page (the layers, the
active workspace) waits for the page's answer; a call that asks the person
(``em.app.space.pick``) waits until the person has answered.

.. code-block:: python

   em.app.workspaces.active = "Space"
   first = em.app.space.epochs[0]
   em.app.space.epoch = first["id"]
   heavy = [x.name for x in em.app.space.layers if (x.bytes or 0) > 200 * 2**20]
   em.app.notify(f"The Space shows {first['name']}; models over 200 MB: {len(heavy)}")

``em.app.features()`` lists the functions of this build that have a switch of
their own, with their state (*public* or *experimental*) and whether they are
on; ``em.app.feature_on(id)`` answers for one.

Reference
---------

The common part comes from s3Dgraphy, the part of EMStudio from its bridge,
both at the versions this manual describes.

.. include:: /reference/_generated/api/em-app.rst

See also
--------

- :doc:`em-python`, for ``em`` as a whole and the cycle of a write.
- :doc:`/reference/windows`, for the window types that ``em.app.windows.open``
  takes.
- :doc:`/reference/workspaces`, for the workspaces.
