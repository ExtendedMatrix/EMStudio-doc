# docs/_tools — the generated reference tables

Some pages of the reference are tables that EMStudio and s3Dgraphy already hold as
data or as code. They are generated from their sources, never typed by hand, so that
the manual says what the application draws and what its code answers.

| Script | Reads (EMStudio, read only) | Writes |
|---|---|---|
| `menus.py` | `frontend/src/menu-table.ts` (the menus, and the commands no menu draws with their `home`), `frontend/index.html` (the mode buttons; Tools, in the versions before MICRO-SEG29), the English labels of `frontend/src/i18n.ts` | `docs/reference/_generated/menus.rst` |
| `shortcuts.py` | `frontend/src/keymap.ts`, the accelerators of `menu-table.ts`, the English labels of `i18n.ts` | `docs/reference/_generated/shortcuts.rst` |
| `api_reference.py` | EMStudio: `tools/em_bridge.py` (the routes of `do_GET`/`do_POST`, `_geo_get`/`_geo_post`, `POST_ROUTES`, the note of `BRIDGE_LEVEL`), `tools/em_py.py` (the Python session, `EMStudioApp` and its parts), `tools/em_ai.py`, `tools/llm_provider.py`, `tools/em_vocab.py`, `tools/em_extensions.py`, `tools/em_pose.py`, the URLs of a node built in `frontend/src/*.ts`; s3Dgraphy at the release EMStudio pins: `em/__init__.py`, `em/host.py`, `em/write.py`, `em/events.py`, `em/messages.py` | `docs/reference/_generated/api/{em,em-app,em-ai,bridge-routes,node-calls}.rst` |
| `extending.py` | s3Dgraphy: `extensions/slots.py`, `profiles/package.py`, `contract/connector.py`, `extensions/wheels.py`, the validator's sentences | `docs/reference/_generated/extending-{slots,sets,messages}.rst` |

`emsource.py` holds what both share: reading a file of EMStudio (from the working
tree or from a git tag), a small reader for the literal data of a TypeScript module,
the English dictionary of `i18n.ts`, and the reStructuredText helpers.

## Regenerate

From the root of EMStudio-doc, with the repository's virtual environment:

```sh
.venv/bin/python docs/_tools/menus.py     ~/Documents/GitHub/EMStudio --ref v1.6.0-dev.223
.venv/bin/python docs/_tools/shortcuts.py ~/Documents/GitHub/EMStudio --ref v1.6.0-dev.223
.venv/bin/python docs/_tools/api_reference.py ~/Documents/GitHub/EMStudio --ref v1.6.0-dev.223 \
    --s3dgraphy ~/Documents/GitHub/s3Dgraphy
.venv/bin/python docs/_tools/extending.py ~/Documents/GitHub/s3Dgraphy --ref v1.6.0.dev248
.venv/bin/sphinx-build -W --keep-going -b html docs docs/_build/html
```

* The first argument is an EMStudio checkout. The scripts never write into it.
* `--ref` reads that tag (or commit) through `git show`, whatever the working tree
  holds: use the tag of the version the manual describes, the same as `version` in
  `docs/conf.py`. Without `--ref` they read the working tree.
* The generated files are committed: Read the Docs builds them as they are, without
  EMStudio.
* `api_reference.py` reads s3Dgraphy at the release EMStudio pins in
  `tools/requirements.txt` (its tag `v<version>`, here `v1.6.0.dev248`), unless
  `--s3dgraphy-ref` names another; `extending.py` takes the same tag with `--ref`.
  The docstrings and the notes of the code are taken as they are, without the ids of
  the MICRO that wrote them; a route of the bridge is described by the first sentence
  of the note beside it.
* `reference/api/*.rst` carry the prose of the API reference and `.. include::` the
  generated pages of `_generated/api/`.
* `reference/menus.rst` and `reference/shortcuts.rst` carry the prose and
  `.. include::` the generated tables; edit the prose there, never the files in
  `_generated/` (`conf.py` keeps them out of the build as pages of their own).

## The community build

The manual describes the community build (the embargo, MICRO-SEG30): what the
lab build alone has is left out. In `menu-table.ts` the readers take the
branch `LAB` false of every `...(LAB ? [ … ] : [])`; in `i18n.ts` the blocks
`...(LAB_TEXTS ? { … } : {})` are taken out before the dictionaries are read
(`emsource.community_i18n`). A command with `feature:` of the register
(`features.ts`) that is not under `LAB` is an `experimental` or `public` one,
and stays.

`api_reference.py` keeps the same rule for the APIs: `em_py_lab` (absent from the
community sidecar) is never read, the routes of the bridge that serve only functions
under embargo are listed in its `EMBARGO_ROUTES` with their reason and left out (the
script prints them), and the words of a docstring that speak of the lab build are
taken out by `COMMUNITY_TRIMS`. When a function leaves the embargo, take its routes
out of `EMBARGO_ROUTES` and regenerate.

## When a script stops

`api_reference.py` stops on a route that belongs to no group of the page (add its
prefix to `GROUPS`), on a member of `em.ai` that is not where it was, and on a
constant that is no longer a literal.

The readers refuse what they do not recognise instead of guessing: a new helper in
`menu-table.ts`, a row of `keymap.ts` written in another shape, an i18n key that the
English dictionary lacks (a `KeyError` names it). Teach the reader the new shape,
then regenerate. The rules of `menuRows()` and `keysFor()` are repeated in
`menus.py`: if they change in EMStudio, change them here too.

## The translated manuals

The generated tables are English, like the rest of the source. Their cells are
translated through gettext with the page that includes them. `ui_terms.py` fills
them, and every other string that is only a label of the interface, with the
labels of each language's block of `i18n.ts`, so that the reader finds the words
on the screen:

```sh
.venv/bin/python docs/_tools/ui_terms.py ~/Documents/GitHub/EMStudio --ref v1.6.0-dev.223
```

It fills only empty strings and marks *fuzzy* those whose context is uncertain.
`docs/translating.rst` describes the whole cycle of a language.

# The screenshots

`screenshots.mjs` takes every picture of the manual from the application itself:
it opens EMStudio in a headless Chromium, loads a copy of Templu Mare, brings each
workspace, menu, window and dialog to the state its page describes, and saves it
under `docs/_static/screens/<section>/<name>` (JPEG q85 for whole windows, PNG for
menus and dialogs, where the text must stay sharp). The window is 1600×1000, the
theme the default one, the profile clean. `--list` prints the shots (88 at
1.6.0-dev.223), `--only name,section` takes some of them.

## The bench

Nothing of EMStudio's repository is written, and the development stack is not
used: the bench is a build of the tag in a folder of its own. Every path the
pictures may show is a neutral one: no `/tmp`, no person's name.
The script shows the home folder as `/Users/Shared` in every picture, and waits
until no window says it is still reading (a ⚠ names a shot that never settled).

```sh
# the web build of the version the manual describes (the community build:
# `npm run build`, not build:lab), and s3Dgraphy at the release the tag pins
T=v1.6.0-dev.223
mkdir -p /tmp/emstudio-bench /tmp/s3d-bench
git -C ~/Documents/GitHub/EMStudio archive $T | tar -x -C /tmp/emstudio-bench
git -C ~/Documents/GitHub/s3Dgraphy archive v1.6.0.dev248 src | tar -x -C /tmp/s3d-bench
cd /tmp/emstudio-bench/frontend && npm ci && npm run build
npx vite preview --port 5336 --strictPort --host localhost &   # localhost:5336/em/studio/

# a COPY of Templu Mare in a folder with a speaking name (the pictures show its
# path): EM/ with DosCo and proxies, RM/, and the lightest tileset of RB/cesium
D=~/EMStudio-examples/TempluMare
mkdir -p "$D/RB/cesium"
cp -R ".../TempluMare_v2_for_3DR_2026-10-06/"{EM,RM,LEGGIMI.md,SHIFT.txt} "$D/"
cp ".../TempluMare_v2_for_3DR_2026-10-06/RB/cesium/Survey_2015_egm2008.3tz" "$D/RB/cesium/"

# the inputs Templu Mare does not carry, in a folder with a neutral name
# (EM_EXAMPLES): a source list made from Templu Mare's documents
# (TempluMare_sources.xlsx: the header of em_sourcelist_en, D.08 retold, D.11
# with a note, D.44 and D.45 new), the pyArchInit fixture of s3Dgraphy's tests
# (tests/sync/fixtures/mini_volterra.sqlite) with the shipped mapping
# (mappings/pyarchinit/pyarchinit_us_mapping.json), a training path
# (em-academy training/dist/vr2dch-2027.emtraining), and a file cut in the
# middle for File ▸ Check and repair… (s3Dgraphy's
# tests/fixtures/repair/file-truncated.em.json, copied as Sacello.em.json)
X=/Users/Shared/EMStudio-examples

# a bridge of the same tag on the copy and on the inputs, with a HOME of its own
# (its path shows in the Extensions window, so a neutral one), so that the
# person's ~/.s3dgraphy is never read or written; the secret opens the console
cd /tmp/emstudio-bench && HOME=/Users/Shared/EMStudio EM_BRIDGE_TOKEN=bench-local \
  PYTHONPATH=~/Documents/GitHub/dtcstamp \
  ~/Documents/GitHub/s3Dgraphy/.venv/bin/python tools/em_bridge.py \
  --port 8937 --s3dgraphy /tmp/s3d-bench/src --fs-root "$D" --fs-root "$X" &

# the example package of the Extensions and Vocabularies windows, in that HOME
python -m s3dgraphy.extensions build ~/Documents/GitHub/em-profiles/examples/example-toolmarks --out /Users/Shared/EMStudio-machine/pkgs
HOME=/Users/Shared/EMStudio python -m s3dgraphy.extensions install /Users/Shared/EMStudio-machine/pkgs/example-toolmarks-0.1.0.zip
```

For the pages of the extensions (`settings/extensions`,
`settings/extensions-repositories`, `extending/development-folder`), the machine of
the bench also has the official repository, read, and **Geofisica with its data
only**, as a person's computer has it before the code is installed. Start a second
bridge (port 8938) with folders of its own for the extensions, so that the
bench's HOME is not changed, and ask it, with the bridge's secret for the last call:

```sh
M=/Users/Shared/EMStudio-machine # S3DGRAPHY_EXTENSIONS_DIR=$M/extensions,
                                 # S3DGRAPHY_PROFILES_DIR, S3DGRAPHY_PLUGINS_DIR,
                                 # EM_VOCABULARIES_DIR, S3DGRAPHY_CONSOLE_DIR under $M,
                                 # set where the bridge starts
B=http://127.0.0.1:8938; O="Origin: http://localhost:5336"; J="Content-Type: application/json"
curl -s -X POST -H "$J" -H "$O" -d '{"path":"/Users/Shared/EMStudio-machine/pkgs/example-toolmarks-0.1.0.zip","parts":"all","trust":false}' $B/extensions/install
curl -s -X POST -H "$J" -H "$O" -d '{"on":true}' $B/extensions/online
curl -s -X POST -H "$J" -H "$O" -d '{"url":"https://extensions.extendedmatrix.org/index.json","name":"extendedmatrix","check_on_startup":true,"trust_reviews":true}' $B/extensions/repos/add
curl -s -X POST -H "$J" -H "$O" -d '{"name":"extendedmatrix"}' $B/extensions/repos/sync
curl -s -X POST -H "$J" -H "$O" -d '{"repo":"extendedmatrix","id":"geofisica","parts":"data","trust":false,"with_requires":true,"trust_requires":false}' $B/extensions/repos/install
# the development folder: a copy of docs/_includes/extending/volto-esempio-misto
# as /Users/Shared/EMStudio-packages/volto-esempio (its path shows in the picture)
curl -s -X POST -H "$J" -H "$O" -H "Authorization: Bearer bench-local" -d '{"dir":"/Users/Shared/EMStudio-packages","dev":true}' $B/py/plugins/dev
```

Then, from the root of EMStudio-doc:

```sh
export EM_DOC=~/EMStudio-examples/TempluMare/EM/TempluMare_v11.em.json EM_BRIDGE_TOKEN=bench-local
EM_BRIDGE=http://127.0.0.1:8937 EM_NODE=https://node.example.org/em EM_NODE_STUB=1 \
  node docs/_tools/screenshots.mjs --lang en
EM_BRIDGE=http://127.0.0.1:8938 node docs/_tools/screenshots.mjs --lang en \
  --only settings/extensions,settings/extensions-repositories,extending/development-folder
```

`EM_NODE_STUB=1` makes the script answer the page's `/v1/health` for `EM_NODE`
itself, as a node answers it: the chip's menu (`menus/who`) and the panel
Publish to the node show a neutral name and no real node is asked. The list of
the models of `settings/ai-provider-node` is answered by the script in the same
way (an example node with two example models), and so is the question of
`dialogs/error-consent` (the node of example says it receives EMStudio's errors,
and who is logged in). `EM_SHOTS_FAILED=<folder>` keeps
the whole window of a shot that fails, for whoever mends it.

Some shots act on the copy as a person would, in the page only: they put seven
files on the Shelf, trace two regions on D.11, open the stamp form, add an
English translation to D.11, open a training path in its trial study. Nothing is
saved: the `.em.json` of the copy is never written. The shots that sign (the
facing text, the panel Publish to the node) use a neutral author, *Example
Author*, with an ORCID iD that is nobody's.

## Languages

`--lang` is the language of the interface (one of `LOCALES` in `i18n.ts`). English
pictures are the source, at the path the pages name. Another language writes to
`<section>/<lang>/<name>`, and `figure_language_filename` in `conf.py` makes the
build of that language take it when it is there, the English one otherwise. The
pages never change: a translated manual needs only the run with its `--lang`.

## What the script cannot take

Pictures of the desktop alone (the macOS menu bar, a window detached from the main
one, the system's file and print dialogs) are not taken here: the bench is the web
build in a browser. A room on a node (it needs a sign-in) and the live sync with
Blender are not taken either. They are listed in the reports of MICRO-MAN06,
MICRO-MAN08 and MICRO-MUP06 for a person to take by hand.

Eleven pictures of the Space, of the window Where the files are and of the
entrance of an asset need the graphics card: on the software renderer the cut of
an areal on the survey's tileset runs out of time. Run them with `EM_GPU=1` (macOS,
Metal). To run groups in parallel, start **one bridge for each**, on a port of its
own: a single bridge serving several pages falls behind, and the windows are taken
while they still read:

```sh
EM_GPU=1 EM_BRIDGE=http://127.0.0.1:8937 node docs/_tools/screenshots.mjs --lang en \
  --only space/place-bar,space/control-points,space/wall-measures,space/wall-handles,space/elevation-solid,space/shape-edit,space/surface-handles
```

They act on the copy in the page only, as the others do: a unit SU051 with its
measures and a document D.90 with a small foundation scan are added in memory, so
that there is a model still to be placed and a unit with measures of its own.

The other pictures of the drawing tools (`space/box-*`, `space/align-*`,
`space/splat-*`, `space/sidebar-*` and the first steps of `space/wall-*`,
`space/elevation-*` and `space/surface-*`), of Geofisica (`geophysics/*`) and three
of `extending/` were taken by the benches of the MICROs that built those functions,
with their own data; this script does not take them yet.
