.. _how-to-archive-bucket-data:

Send the bucket data to the node
================================

*Every file the open study cites, into its room's bucket, each one with its record.*

Once a study is in a room, its em.json lives on the node, but the files it cites
are still on your computer: the documents, the models and their versions, the
proxies, the tilesets. This window sends them into the room's bucket. Every file goes with its record (a DTC: who made it,
how it came here, under which licence), and a file without a record does not
go. The sending runs in the background, can be paused, and resumes where it
stopped, also after EMStudio has been closed.

Before you start
----------------

- Bring the study into a room (``File ▸ Room ▸ Bring this into a new room…``)
  and stay in that room. The bucket belongs to a room: outside a room the
  window offers **Bring into a room…**, which brings the study into one.
- Log in to the node. You need to be an editor of the room.
- The files are read on this computer, through the bridge. A
  file only in the cloud (OneDrive «online only») or missing is listed and
  left as it is.

Open the window
---------------

#. Choose ``File ▸ Room ▸ Upload the cited files to the room's bucket…``. The
   window **Where the files are** opens on the files that are only on this
   computer (see :doc:`where-the-files-are`).
#. Press **Bring into the room**, on that group, to send those files. To send
   every file the study cites, open **All the files, one by one** and press
   **Upload the cited files to the room…**.

What you see: the inventory
---------------------------

The window first reads where every cited file is, then the digest (sha256) of
each file found here, then asks the node what it already holds. For each file
it shows what it is (master, version, a file of a set, a document link), how
many files its family has (the master and its versions), its size, its digest,
and its state on the node:

- **to send**: the node does not have these bytes;
- **already there: reused**: the node holds the same bytes, with their record
  and a stamp that speaks for them. Nothing is sent: the em.json is pointed at
  them. The node says who uploaded them and which room is their home;
- **already there, without its record**: the bytes are on the node (sent by an
  older upload, for example by the room import) but nobody has said where they
  come from. Only the record and the stamp go, no byte.

The same bytes cited by several resources (a proxy and the files of its set,
for example) are one row: they go up once, and every resource cites the one
object.

The record: no file goes without it
-----------------------------------

Under **The record (DTC)** the window counts the files that carry their own
stamp (a ``.stamp.json`` beside the file, accepted only when its digest is the
file's), those already stamped on the node, and those without a stamp. For the
last ones the record below speaks, and an ingestion stamp is made from it.

The record is filled in from what the em.json already says: the licence of the
graph, the first author with an ORCID iD, the kind **ingest** («entered here»),
a lot named after the graph and the day. Read it, correct what is wrong, and
click **These are right: confirm for N files**. Until you confirm, nothing goes
into the queue. A licence the em.json does not state is left empty, not guessed.

The same rule holds for every deposit into a room's bucket: files dropped one by
one in the **Room** tab of the **Files** window also go with their **Source of
the files (DTC)** (see :doc:`storage`).

Time and plan
-------------

The window measures the speed towards the node (it sends a few megabytes into
an upload it then abandons, so nothing is stored) and says how long each part
takes at that speed:

#. first, the masters not yet anywhere else;
#. then the other data that exist only on this computer;
#. last, the versions, which can be made again from their masters.

It proposes a plan: on a node on this computer or on the local network,
everything at once; on a slow link, the masters and the unique data now and
the rest tonight. You choose: **Send everything**, **Only masters and unique
data**, or **Only the light versions**. You can add the rest later.

The queue
---------

The queue sends one file at a time, in that order. A file up to 64 MiB goes in
one request with its record; a larger one goes in pieces of 16 MiB, then its
record. You can pause a single file or the whole queue: it stops between two
pieces. When the network fails EMStudio tries again after 2, 4, 8 and 16
seconds; after the fifth failure the file stops and the Log says why. Resume it
when the network is back. A file the node refuses (a licence missing, a
responsible it does not know) is marked **refused** with the node's own words,
and is never sent another way.

The queue is kept on this computer. If EMStudio closes while a large file is
on its way, the next time you enter the room it offers to resume: the file
continues from the bytes the node already has, in the same upload, and no
piece is sent twice.

What you get
------------

- Every file is in the room's bucket, with its record in the node's register
  and its stamp bound to it.
- The em.json on the node cites each file in the bucket: the resource's address
  becomes the bucket's (it names the room and the digest), its digest is
  written, and the path on your computer stays as a second address of the same
  bytes. Anybody who opens the room finds the files there.

.. note::

   On StratiGraph Server 1.6.0-dev.107 the node can name, for an object, the
   stamp of another file of the same delivery. EMStudio checks that a stamp
   speaks for its file before trusting it, and says in the Log when it does
   not; until the server is fixed, such a file arrives with its record but
   without a stamp of its own.

See also
--------

- :doc:`where-the-files-are`, for which files are in one place only.
- :doc:`storage`, for the files on disk and in the room.
- :doc:`/how-to/rooms/bring-a-file-into-a-room`, to bring a file into a room.
- :doc:`consolidate-for-a-target`, to prepare the files for a destination.
