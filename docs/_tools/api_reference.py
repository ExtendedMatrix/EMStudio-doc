#!/usr/bin/env python3
"""Generate the API reference of the manual from the code of one version.

    .venv/bin/python docs/_tools/api_reference.py ~/Documents/GitHub/EMStudio --ref v1.6.0-dev.220 \\
        --s3dgraphy ~/Documents/GitHub/s3Dgraphy

What a script, a plugin or another program can ask of EMStudio lives in two
places: the ``em`` module of s3Dgraphy (the common half, and the interfaces a
host gives: ``em.app``, ``em.ai``), and EMStudio's bridge (the host of ``em``
in EMStudio, the REST routes the page calls, the calls it makes to a
StratiGraph node). This script reads both, never by hand, and writes one page
per group under ``docs/reference/_generated/api/``:

* ``em.rst`` — the public names of ``em`` with their first line, then
  ``em.write`` (the act and its ``Transaction``) and the command line
  (``em.open``, ``em.use``, ``em.save``, ``em.help``);
* ``em-app.rst`` — ``em.app``: what every host gives (s3Dgraphy's protocol),
  then what EMStudio gives beyond it (``tools/em_py.py``), the views and the
  events;
* ``em-ai.rst`` — ``em.ai``: the interface (s3Dgraphy's protocol), what
  EMStudio adds (``tools/em_ai.py``), the roles, the refusals and the warnings;
* ``bridge-routes.rst`` — every route of the bridge, grouped, with its method,
  its gate, the bridge level it came with and what the code says of it;
* ``node-calls.rst`` — the routes of a StratiGraph node that EMStudio calls,
  with who calls them (the page or the bridge).

**The community build.** The manual describes what the public build has. The
routes of ``em_py_lab`` (not in the community sidecar) are never read; the
routes of the bridge that serve only functions under embargo are listed in
``EMBARGO_ROUTES`` below and left out, with their reason; the ``em.app`` APIs of
``em_py_lab`` are not read either.

Everything is read with ``ast`` and ``tokenize`` from the sources at the given
refs (``git show``): the EMStudio tag with ``--ref``, the s3Dgraphy release
EMStudio pins in ``tools/requirements.txt`` (its tag ``v<version>``) unless
``--s3dgraphy-ref`` names another. A shape the script does not know stops it
with its name, instead of guessing.
"""

import argparse
import ast
import inspect
import io
import os
import re
import subprocess
import sys
import tokenize

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.dirname(HERE)
OUT = os.path.join(DOCS, 'reference', '_generated', 'api')
sys.path.insert(0, HERE)
from emsource import Source, list_table, rst_text, write  # noqa: E402

TOOL = 'api_reference.py'

# ── what the community build does not have ──────────────────────────────────

#: routes of em_bridge.py that serve only functions under embargo (features.ts
#: EMBARGO, and what the manual already treats as lab): route or prefix → why
EMBARGO_ROUTES = {
    '/crowns': 'the crowned works (Work facet, lab since MICRO-PT106)',
    '/work-lives': 'the works in time (Work facet, lab since MICRO-PT106)',
    '/graph/paleo': 'palaeosurfaces (s3dgraphy.paleosurface, lab and known debt)',
    '/graph/boreholes-': 'the boreholes of the palaeosurfaces (lab)',
    '/graph/pattern': 'Pattern (lab)',
    '/spot-heights-': 'the spot heights of MICRO-PT16 (lab)',
    '/graph/landscape-surface': 'the ground of the Landscape (lab)',
}

#: routes of a function the community build has as experimental (features.ts OPEN)
EXPERIMENTAL_ROUTES = {
    '/graph/site-footprint': 'site',
}


def embargoed(route):
    return next((why for r, why in EMBARGO_ROUTES.items()
                 if route == r or (not r.endswith(('-surface',)) and route.startswith(r))), None)


# ── reading ─────────────────────────────────────────────────────────────────

class Library:
    """A file of s3Dgraphy at a git ref (or the working tree without one)."""

    def __init__(self, root, ref=None):
        self.root = os.path.abspath(os.path.expanduser(root))
        self.ref = ref
        if not os.path.isdir(os.path.join(self.root, 'src', 's3dgraphy')):
            raise SystemExit(f'{self.root}: not an s3Dgraphy checkout (no src/s3dgraphy)')

    def read(self, rel):
        rel = 'src/s3dgraphy/' + rel
        if self.ref:
            return subprocess.run(['git', '-C', self.root, 'show', f'{self.ref}:{rel}'],
                                  check=True, capture_output=True, text=True).stdout
        with open(os.path.join(self.root, rel), encoding='utf-8') as fh:
            return fh.read()

    def where(self):
        return self.ref or 'the working tree'


def pinned_s3dgraphy(src):
    """The s3Dgraphy release EMStudio pins (``s3dgraphy[…]==X`` in tools/requirements.txt)."""
    m = re.search(r'^s3dgraphy(?:\[[^\]]*\])?==(\S+)', src.read('tools/requirements.txt'), re.M)
    if not m:
        raise SystemExit('tools/requirements.txt: no pinned s3dgraphy== — give --s3dgraphy-ref')
    return m.group(1)


def literal(tree, name):
    for node in tree.body:
        targets = node.targets if isinstance(node, ast.Assign) else (
            [node.target] if isinstance(node, ast.AnnAssign) and node.value is not None else [])
        for t in targets:
            if isinstance(t, ast.Name) and t.id == name:
                try:
                    return ast.literal_eval(node.value)
                except ValueError:
                    return arithmetic(node.value, name)
    raise SystemExit(f'{name}: not found — teach {TOOL} where it went')


def arithmetic(node, name):
    """A number written as arithmetic of literals (``64 * 1024 * 1024``)."""
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Mult, ast.Add, ast.Sub, ast.Pow)):
        a, b = arithmetic(node.left, name), arithmetic(node.right, name)
        return {ast.Mult: a * b, ast.Add: a + b, ast.Sub: a - b, ast.Pow: a ** b}[type(node.op)]
    raise SystemExit(f'{name}: not a literal — teach {TOOL} its new shape')


def top(tree, name, kind=(ast.ClassDef, ast.FunctionDef)):
    for node in tree.body:
        if isinstance(node, kind) and node.name == name:
            return node
    raise SystemExit(f'{name}: not found — teach {TOOL} where it went')


def inner(cls, name):
    for node in cls.body:
        if isinstance(node, ast.ClassDef) and node.name == name:
            return node
    raise SystemExit(f'{cls.name}.{name}: not found')


def comments_by_line(text):
    """line number → the text of its comment (tokenize: never a # inside a string)."""
    out = {}
    for tok in tokenize.generate_tokens(io.StringIO(text).readline):
        if tok.type == tokenize.COMMENT:
            out[tok.start[0]] = tok.string.lstrip('#').strip()
    return out


# ── docstrings into reStructuredText ────────────────────────────────────────

_PARENS_NOTE = re.compile(r'\s*\((?:[^()]|\([^()]*\))*?(?:MICRO-|E\.D\.|SPEC|REPORT|W\d+\b|G-\d)(?:[^()]|\([^()]*\))*\)')
_MICRO_HEAD = re.compile(r'(?:—\s*)?MICRO-[A-Z0-9]+(?:[- ](?:p\.)?[A-Za-z0-9.]+)*\s*(?:\([^)]*\))?\s*[·—:]\s*')
_MICRO_WORD = re.compile(r'\s*\bMICRO-[A-Z0-9-]+(?:\s+p\.\d+)?\b')
_XREF = re.compile(r':(?:py:)?(?:class|meth|func|mod|attr|exc|data|obj):`~?([^`<]*?)(?:\s*<([^>]+)>)?`')

#: words of a docstring that speak of the laboratory build: out of the community's manual
COMMUNITY_TRIMS = [
    (re.compile(r',\s*and in\s+EMStudio lab embargo'), ''),
]


def tidy(text):
    """The notes of the code's history out (MICRO ids, dates of decisions), refs as literals."""
    text = _PARENS_NOTE.sub('', text)
    text = _MICRO_HEAD.sub('', text)
    text = _MICRO_WORD.sub('', text)
    text = re.sub(r'\s*—\s*W\d+ of [^.\n]*', '', text)
    for pattern, repl in COMMUNITY_TRIMS:
        text = pattern.sub(repl, text)
    text = text.lstrip()
    # a sentence whose head (a MICRO id) went out starts again with a capital
    if re.match(r'[a-z]+\b', text) and not re.match(r'[a-z]+[A-Z0-9_]', text):
        text = text[0].upper() + text[1:]

    def xref(m):
        title, target = m.group(1).strip(), m.group(2)
        name = title if title else (target or '')
        if not target and '.' in name and not title.startswith('em.'):
            name = name.rsplit('.', 1)[-1]
        return f'``{name}``'
    text = _XREF.sub(xref, text)
    return re.sub(r'[ \t]+\n', '\n', text)


def first_sentence(doc, cap=240):
    """The first sentence of a docstring: cut at a stop outside any bracket."""
    if not doc:
        return ''
    text = ' '.join(tidy(inspect.cleandoc(doc)).split('\n\n')[0].split())
    s = text
    for m in re.finditer(r'[.:;](?=\s|$)', text):
        head = text[:m.end()]
        if len(head) > 30 and head.count('(') == head.count(')') and head.count('[') == head.count(']') \
                and head.count('``') % 2 == 0:
            s = head.rstrip(':;')
            break
    return s if len(s) <= cap else s[:cap].rsplit(' ', 1)[0] + ' …'


_SECTION = re.compile(r'^(Args|Arguments|Parameters|Returns|Return|Raises|Yields|Example|Examples):\s*$')


def doc_rst(doc, indent=''):
    """A docstring as reStructuredText: paragraphs as they are, the Google
    sections as lists, the examples as a ``pycon`` block."""
    if not doc:
        return ''
    lines = tidy(inspect.cleandoc(doc)).splitlines()
    out, i = [], 0
    while i < len(lines):
        m = _SECTION.match(lines[i].strip())
        if not m:
            out.append(lines[i])
            i += 1
            continue
        name = m.group(1)
        i += 1
        block = []
        while i < len(lines) and (not lines[i].strip() or lines[i].startswith((' ', '\t'))):
            block.append(lines[i])
            i += 1
        while block and not block[-1].strip():
            block.pop()
        body = inspect.cleandoc('\n'.join(block)) if block else ''
        if name.startswith('Example'):
            out += ['', '.. code-block:: pycon', '']
            out += ['   ' + b if b.strip() else '' for b in body.splitlines()]
            out.append('')
            continue
        title = {'Args': 'Parameters', 'Arguments': 'Parameters', 'Return': 'Returns'}.get(name, name)
        items, cur = [], None
        for b in body.splitlines():
            mm = re.match(r'^(\*{0,2}[\w.\[\]|, ]+?):\s+(.*)$', b) if not b.startswith((' ', '\t')) else None
            if mm:
                cur = [mm.group(1).strip(), mm.group(2).strip()]
                items.append(cur)
            elif cur is not None and b.strip():
                cur[1] += ' ' + b.strip()
            elif b.strip():
                cur = ['', b.strip()]
                items.append(cur)
        out += ['', f'*{title}*', '']
        for k, v in items:
            out.append(f'- ``{k}`` — {v}' if k else f'- {v}')
        out.append('')
    text = '\n'.join(out).strip('\n')
    text = re.sub(r'\n{3,}', '\n\n', text)
    return '\n'.join((indent + ln) if ln.strip() else '' for ln in text.splitlines()) + '\n'


# ── signatures and members ──────────────────────────────────────────────────

def signature(fn, drop_self=True):
    a = fn.args
    pos = list(a.posonlyargs) + list(a.args)
    if drop_self and pos and pos[0].arg in ('self', 'cls'):
        pos = pos[1:]
    defaults = [None] * (len(pos) - len(a.defaults)) + list(a.defaults)
    parts = []
    for arg, d in zip(pos, defaults):
        parts.append(arg.arg if d is None else f'{arg.arg}={ast.unparse(d)}')
    if a.vararg:
        parts.append('*' + a.vararg.arg)
    elif a.kwonlyargs:
        parts.append('*')
    for arg, d in zip(a.kwonlyargs, a.kw_defaults):
        parts.append(arg.arg if d is None else f'{arg.arg}={ast.unparse(d)}')
    if a.kwarg:
        parts.append('**' + a.kwarg.arg)
    return f'({", ".join(parts)})'


def is_property(fn):
    return any((isinstance(d, ast.Name) and d.id in ('property', '_asks')) for d in fn.decorator_list)


def is_setter(fn):
    return any(isinstance(d, ast.Attribute) and d.attr == 'setter' for d in fn.decorator_list)


SKIP = {'__init__', '__repr__', '__iter__', '__bool__', '__getattr__', '__dir__', '__enter__', '__exit__'}


def members(cls, skip=()):
    """[(name, kind, signature, doc)] of the public members of a class, in order."""
    setters = {fn.name for fn in cls.body if isinstance(fn, ast.FunctionDef) and is_setter(fn)}
    out = []
    for node in cls.body:
        if isinstance(node, ast.FunctionDef):
            if node.name.startswith('_') or node.name in SKIP or node.name in skip or is_setter(node):
                continue
            if is_property(node):
                kind = 'property, settable' if node.name in setters else 'property'
                out.append((node.name, kind, '', ast.get_docstring(node) or ''))
            else:
                out.append((node.name, 'method', signature(node), ast.get_docstring(node) or ''))
        elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name.startswith('_') or name in skip:
                continue
            v = node.value
            if isinstance(v, ast.Call) and isinstance(v.func, ast.Name) and v.func.id == 'property':
                out.append((name, 'property', '', ''))
    return out


def member_block(prefix, mem, heading_char='~'):
    """One member as a small section: its call in a literal, then its doc."""
    name, kind, sig, doc = mem
    call = f'{prefix}{name}{sig}'
    out = [f'``{call}``', '']
    if kind != 'method':
        out += [f'   *{kind}*', '']
    body = doc_rst(doc, '   ')
    out.append(body if body.strip() else '   —\n')
    return '\n'.join(out) + '\n'


def banner(src, lib):
    where = f'tag {src.ref}' if src.ref else 'the working tree'
    return (f'..\n   GENERATED by docs/_tools/{TOOL} from EMStudio {src.version()} ({where})\n'
            f'   and s3Dgraphy {lib.where()}. Do not edit by hand: regenerate (docs/_tools/README.md).\n\n')


def title(text, char):
    return f'{text}\n{char * len(text)}\n\n'


# ── em: the module ──────────────────────────────────────────────────────────

def resolve_name(lib, init_tree, name, cache):
    """The first line of what ``em.<name>`` is, looked up where __init__ takes it from."""
    for node in init_tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return first_sentence(ast.get_docstring(node))
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            v = node.value
            if (isinstance(v, ast.Call) and isinstance(v.func, ast.Attribute)
                    and isinstance(v.func.value, ast.Name)):
                t = module_tree(lib, f'em/{v.func.value.id}.py', cache)
                return first_sentence(ast.get_docstring(top(t, v.func.attr)))
            if isinstance(v, ast.Call):
                fname = v.func.id if isinstance(v.func, ast.Name) else getattr(v.func, 'attr', '')
                inner_doc = resolve_name(lib, init_tree, fname, cache) if fname else ''
                return inner_doc
            if isinstance(v, ast.Constant):
                return f'``{v.value!r}``'
        if isinstance(node, ast.ClassDef) and node.name == name:
            return first_sentence(ast.get_docstring(node))
    for node in init_tree.body:
        if isinstance(node, ast.ImportFrom) and node.level == 1:
            for alias in node.names:
                if (alias.asname or alias.name) == name:
                    mod = (node.module or '').replace('.', '/')
                    if not mod:   # ``from . import events``: a module
                        t = module_tree(lib, f'em/{name}.py', cache)
                        return first_sentence(ast.get_docstring(t))
                    t = module_tree(lib, f'em/{mod}.py', cache)
                    for n in t.body:
                        if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name == alias.name:
                            return first_sentence(ast.get_docstring(n))
                        if isinstance(n, ast.Assign) and any(isinstance(x, ast.Name) and x.id == alias.name for x in n.targets):
                            try:
                                return '``' + ', '.join(ast.literal_eval(n.value)) + '``'
                            except Exception:   # noqa: BLE001
                                return ''
    return ''


def module_tree(lib, rel, cache):
    if rel not in cache:
        cache[rel] = ast.parse(lib.read(rel))
    return cache[rel]


def em_page(src, lib):
    cache = {}
    init = module_tree(lib, 'em/__init__.py', cache)
    allnames = literal(init, '__all__')
    version = literal(init, 'API_VERSION')
    out = [banner(src, lib)]
    out.append(f'The version of the API is ``em.API_VERSION`` = ``{version}``.\n\n')
    out.append(title('The public names of em', '-'))
    rows = []
    for name in allnames:
        if name == 'graph':
            line = 'The study open now, read again at every use (a ``GraphView``, read only).'
        else:
            line = resolve_name(lib, init, name, cache)
        rows.append([f'``em.{name}``', line])
    out.append(list_table(['Name', 'What it is'], rows, [26, 74]))
    out.append('\n')
    wt = module_tree(lib, 'em/write.py', cache)
    out.append(title('em.write: one act, one step', '-'))
    w = top(wt, 'write', ast.FunctionDef)
    out.append(member_block('em.', ('write', 'method', signature(w, False), ast.get_docstring(w))))
    out.append(title('The Transaction', '~'))
    out.append(doc_rst(ast.get_docstring(top(wt, 'Transaction'))) + '\n')
    for m in members(top(wt, 'Transaction'), skip=('delta', 'commit', 'abandon')):
        out.append(member_block('tx.', m))
    out.append(title('The WriteResult', '~'))
    out.append(doc_rst(ast.get_docstring(top(wt, 'WriteResult'))) + '\n')
    for m in members(top(wt, 'WriteResult')):
        out.append(member_block('result.', m))
    out.append(title('On the command line', '-'))
    for name in ('open', 'use', 'save', 'help'):
        fn = top(init, name, ast.FunctionDef)
        out.append(member_block('em.', (name, 'method', signature(fn, False), ast.get_docstring(fn))))
    return ''.join(out)


# ── em.app ──────────────────────────────────────────────────────────────────

def em_app_page(src, lib, empy):
    cache = {}
    host = module_tree(lib, 'em/host.py', cache)
    init = module_tree(lib, 'em/__init__.py', cache)
    events = module_tree(lib, 'em/events.py', cache)
    out = [banner(src, lib)]
    out.append(title('What every host gives', '-'))
    app_cls = top(init, '_App')
    out.append(doc_rst(ast.get_docstring(app_cls)) + '\n')
    for m in members(app_cls):
        out.append(member_block('em.app.', m))
    out.append(title('em.app.space, in every host', '~'))
    for m in members(inner(app_cls, '_Space')):
        out.append(member_block('em.app.space.', m))
    out.append(title('em.app.commands', '~'))
    for m in members(inner(app_cls, '_Commands')):
        out.append(member_block('em.app.commands.', m))

    out.append(title('What EMStudio gives beyond it', '-'))
    app = top(empy, 'EMStudioApp')
    out.append(doc_rst(ast.get_docstring(app)) + '\n')
    protocol = {m[0] for m in members(top(host, 'App'))}
    for m in members(app, skip=protocol | {'command_catalog'}):
        out.append(member_block('em.app.', m))
    views = literal(empy, 'VIEWS')
    out.append('``em.app.view(name)`` in EMStudio takes one of these names (the window types; '
               '``scene`` is the Space): ' + ', '.join(f'``{v}``' for v in views) + '.\n\n')
    parts = [('em.app.space', 'EMStudioSpace', ('camera', 'set_camera', 'frame', 'pick')),
             ('em.app.space.sidebar', 'EMStudioSidebar', ()),
             ('em.app.space.tools', 'EMStudioTools', ()),
             ('a layer of em.app.space.layers', 'Layer', ()),
             ('em.app.matrix', 'EMStudioMatrix', ()),
             ('em.app.narrative', 'EMStudioNarrative', ()),
             ('em.app.workspaces', 'EMStudioWorkspaces', ()),
             ('em.app.windows', 'EMStudioWindows', ())]
    for label, cname, skip in parts:
        cls = top(empy, cname)
        out.append(title(label, '~'))
        out.append(doc_rst(ast.get_docstring(cls)) + '\n')
        prefix = 'layer.' if cname == 'Layer' else label + '.'
        for m in members(cls, skip=skip):
            out.append(member_block(prefix, m))
    out.append(title('The events', '-'))
    names = literal(events, 'EVENTS')
    out.append('``em.on(event, fn)``, ``em.app.on(event, fn)`` and, in a plugin, ``ctx.on(event, fn)`` '
               'listen to: ' + ', '.join(f'``{e}``' for e in names) + '.\n')
    return ''.join(out)


# ── em.ai ───────────────────────────────────────────────────────────────────

def em_ai_page(src, lib, emai, llm):
    cache = {}
    host = module_tree(lib, 'em/host.py', cache)
    init = module_tree(lib, 'em/__init__.py', cache)
    msgs = module_tree(lib, 'em/messages.py', cache)
    out = [banner(src, lib)]
    out.append(title('The interface (every host that gives em.ai)', '-'))
    proto = top(host, 'AI')
    out.append(doc_rst(ast.get_docstring(proto)) + '\n')
    ai = top(init, '_AI')
    for m in members(ai):
        out.append(member_block('em.ai.', m))

    out.append(title('What EMStudio gives', '-'))
    cls = top(emai, 'EMStudioAI')
    out.append(doc_rst(ast.get_docstring(cls)) + '\n')
    want = ('where', 'room', 'calls', 'sources', 'models', 'ask', 'job', 'usage', 'deposit')
    got = {m[0]: m for m in members(cls)}
    for name in want:
        if name not in got:
            raise SystemExit(f'EMStudioAI.{name}: not found — teach {TOOL} where it went')
        out.append(member_block('em.ai.', got[name]))

    out.append(title('Values', '-'))
    roles = literal(llm, 'NODE_ROLES')
    rows = [['role asked when none is named', f'``{literal(emai, "DEFAULT_ROLE")}``'],
            ['the roles of a node', ', '.join(f'``{r}``' for r in roles)],
            ['a deposit in one piece, at most', f'{literal(emai, "DEPOSIT_MAX") // (1024 * 1024)} MiB'],
            ['model calls named in the DTC of one act, at most', str(literal(emai, 'CALLS_IN_DTC'))]]
    out.append(list_table(['What', 'Value'], rows, [40, 60]))
    out.append('\n')

    words = literal(emai, 'WORDS')
    lib_words = literal(msgs, 'MESSAGES')
    out.append(title('Refusals', '-'))
    out.append('Each refusal is an ``em.EmError`` with its sentence in English and in Italian; the '
               'sentence below is the English one, with its placeholders.\n\n')
    rows = []
    if 'ai_needs_models' in lib_words:
        rows.append(['``no_models_permission`` (s3Dgraphy)', rst_text(lib_words['ai_needs_models']['en'])])
    for k, v in words.items():
        if k.startswith('w_'):
            continue
        rows.append([f'``{k}``', rst_text(v['en'])])
    out.append(list_table(['Key', 'Sentence'], rows, [26, 74]))
    out.append('\n')
    out.append(title('Warnings', '-'))
    out.append('A warning is said, not asked: it is the ``warning`` of the answer.\n\n')
    rows = [[f'``{k}``', rst_text(v['en'])] for k, v in words.items() if k.startswith('w_')]
    out.append(list_table(['Key', 'Sentence'], rows, [26, 74]))
    return ''.join(out)


# ── the bridge's routes ─────────────────────────────────────────────────────

#: groups, in the order of the page: (title, prefixes); the first that matches wins
GROUPS = [
    ('The bridge itself', ['/health', '/machine/', '/nodes', '/node/']),
    ('Python and plugins', ['/py/']),
    ('Extensions and profiles', ['/extensions/', '/profiles/']),
    ('Vocabularies and authorities', ['/vocab/', '/resolve-authority', '/orcid-name']),
    ('Language models', ['/llm-', '/set-llm-', '/clear-llm-', '/ai-consent/', '/generate-narrative-draft',
                         '/propose-reading', '/propose-translation', '/stratiminer-', '/place-reading']),
    ('The graph: reading and checking', ['/validate', '/chronology', '/narrative-report', '/obliteration',
                                         '/visibility', '/proxy-status', '/geometry-', '/property-source',
                                         '/graph/publishable', '/repair/']),
    ('The graph: writing (answered as a delta)', ['/graph/']),
    ('Importing and exporting', ['/import-', '/graphml', '/export-', '/mapping-', '/room-import',
                                 '/scan-resources', '/list-resources', '/resolve-resource', '/resource-preview',
                                 '/training/', '/sheet/']),
    ('Files on this computer', ['/fs/', '/file-', '/files-', '/project-', '/master/', '/places/']),
    ('Stamps and provenance', ['/stamp/', '/bake-dtc', '/detach-dtc', '/inject-dtc']),
    ('Archive, versions and models', ['/assets/', '/consolidate', '/optimize/', '/addons', '/jobs', '/blender',
                                      '/blend/', '/shelf-', '/web-meta', '/bucket', '/ingest-s3', '/presign']),
    ('Georeferencing, GIS and the globe', ['/geo/', '/tiles/', '/gis/', '/reproject', '/georeference-scene',
                                           '/read-shift']),
    ('Measures on models', ['/pose/', '/annotate']),
]


def group_of(route):
    for title_, prefixes in GROUPS:
        if any(route == p or route.startswith(p) for p in prefixes):
            return title_
    return None


def routes_in_test(test, var=('route', 'path')):
    """The literal routes an ``if`` test compares with: [(kind, value)]."""
    out = []
    for c in ast.walk(test):
        if isinstance(c, ast.Compare) and isinstance(c.left, ast.Name) and c.left.id in var:
            for op, cmp in zip(c.ops, c.comparators):
                if isinstance(op, ast.Eq) and isinstance(cmp, ast.Constant):
                    out.append(('=', cmp.value))
                elif isinstance(op, ast.In) and isinstance(cmp, (ast.Tuple, ast.Set, ast.List)):
                    out += [('=', e.value) for e in cmp.elts if isinstance(e, ast.Constant)]
        if (isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute) and c.func.attr == 'startswith'
                and isinstance(c.func.value, ast.Name) and c.func.value.id in var and c.args):
            a = c.args[0]
            vals = [a] if isinstance(a, ast.Constant) else list(getattr(a, 'elts', []))
            out += [('prefix', v.value) for v in vals if isinstance(v, ast.Constant)]
    return [(k, v) for k, v in out if isinstance(v, str) and v.startswith('/')]


def branch_comment(lines, comments, node):
    """What the code says of a branch: the comment lines right after the test, else right before it."""
    first = node.body[0].lineno if node.body else node.lineno + 1
    got = [comments[n] for n in range(node.test.end_lineno + 1, first) if n in comments]
    if not got:
        n = node.lineno - 1
        while n in comments and lines[n - 1].strip().startswith('#'):
            got.insert(0, comments[n])
            n -= 1
    return ' '.join(got)


def calls_fs_gate(node):
    return any(isinstance(c, ast.Attribute) and c.attr == '_fs_gate' for c in ast.walk(ast.Module(body=node.body, type_ignores=[])))


def scan_function(fn, lines, comments, method, seen, out, module):
    for node in ast.walk(fn):
        if not isinstance(node, ast.If):
            continue
        found = routes_in_test(node.test)
        if not found:
            continue
        exact = [v for k, v in found if k == '=']
        # a test that only dispatches by prefix to another module is read there
        if not exact:
            for k, v in found:
                out.setdefault(('prefix', method, v), {'comment': branch_comment(lines, comments, node),
                                                       'fs': calls_fs_gate(node), 'module': module})
            continue
        text = branch_comment(lines, comments, node)
        fs = calls_fs_gate(node)
        for r in exact:
            key = (method, r)
            if key in seen:
                continue
            seen.add(key)
            out[('route', method, r)] = {'comment': text, 'fs': fs, 'module': module}


def levels_from(comment):
    """route (or prefix ending with *) → the lowest bridge level whose note names it."""
    found = {}
    for m in re.finditer(r'(?:^|;\s*)(\d+)(?: also)? = (.*?)(?=;\s*\d+(?: also)? = |$)', comment):
        level, text = int(m.group(1)), m.group(2)
        for tok in re.findall(r'(?<![\w.])(/[a-z][a-z0-9\-/]*(?:\|[a-z0-9\-]+)*\*?)', text):
            if '|' in tok:
                head, *alts = tok.split('|')
                base = head.rsplit('/', 1)[0] + '/'
                names = [head] + [base + a for a in alts]
            else:
                names = [tok]
            for nm in names:
                nm = nm.rstrip('/') if not nm.endswith('/*') else nm
                found[nm] = min(level, found.get(nm, level))
    return found


def level_of(route, levels):
    if route in levels:
        return levels[route]
    best = None
    for k, v in levels.items():
        base = k.rstrip('*')
        if k.endswith('*') and route.startswith(base.rstrip('/')):
            best = v if best is None else min(best, v)
    return best


def py_routes_doc(doc):
    """The /py/* routes as em_py's docstring writes them: route → (method, what it takes → answers)."""
    got = {}
    cur = None
    for ln in doc.splitlines():
        m = re.match(r'^(GET|POST)\s+(/py/[\w/\-]+)\s*(.*)$', ln)
        if m:
            cur = m.group(2)
            if cur in got:      # a route written twice (a later level): the later text adds
                got[cur] = (m.group(1), got[cur][1] + ' ' + m.group(3).strip())
            else:
                got[cur] = (m.group(1), m.group(3).strip())
        elif cur and ln.startswith(' ' * 10) and ln.strip():
            got[cur] = (got[cur][0], got[cur][1] + ' ' + ln.strip())
        else:
            cur = None
    return got


def clean_route_text(s, cap=260):
    """The first sentence of what the code says, without the tags of its history."""
    s = tidy(s or '')
    s = ' '.join(s.split())
    tag = re.compile(r'^(?:MICRO [^·]{1,40}|[A-Z][\w/-]*(?:\s(?:p\.)?[A-Z0-9][\w./-]*)*|\(W\d+\)|p\.\d+)\s*·\s*')
    while tag.match(s):
        s = tag.sub('', s, count=1)
    s = re.sub(r'^\s*[·—:]\s*', '', s).replace(' (below)', '')
    m = re.match(r'(.{40,}?[.!?])\s+(?=[A-Z«"`(])', s)
    if m:
        s = m.group(1)
    if len(s) > cap:
        s = s[:cap].rsplit(' ', 1)[0] + ' …'
    return s


def bridge_routes(src):
    files = {name: src.read(f'tools/{name}.py') for name in
             ('em_bridge', 'em_py', 'em_vocab', 'em_extensions', 'em_pose', 'em_training')}
    trees = {k: ast.parse(v) for k, v in files.items()}
    lines = {k: v.splitlines() for k, v in files.items()}
    comments = {k: comments_by_line(v) for k, v in files.items()}
    found, seen = {}, set()
    b = trees['em_bridge']
    methods = {}
    for node in ast.walk(b):
        if isinstance(node, ast.FunctionDef) and node.name in ('do_GET', 'do_POST', 'do_HEAD', 'do_PUT',
                                                               'do_DELETE', '_geo_get', '_geo_post'):
            methods[node.name] = node
    for name, method in (('do_GET', 'GET'), ('_geo_get', 'GET'), ('do_POST', 'POST'), ('_geo_post', 'POST'),
                         ('do_HEAD', 'HEAD'), ('do_PUT', 'PUT'), ('do_DELETE', 'DELETE')):
        if name in methods:
            scan_function(methods[name], lines['em_bridge'], comments['em_bridge'], method, seen, found, 'em_bridge')
    for mod in ('em_vocab', 'em_extensions', 'em_pose'):
        for node in trees[mod].body:
            if isinstance(node, ast.FunctionDef):
                method = 'GET' if node.name == 'get' else 'POST'
                scan_function(node, lines[mod], comments[mod], method, seen, found, mod)
    # the table of POST routes (MICRO-PL15): route → handler; its docstring says what it does
    handlers = {n.name: n for n in ast.walk(b) if isinstance(n, ast.FunctionDef)}
    post_table = {}
    for node in b.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            t = node.targets[0]
            if (isinstance(t, ast.Subscript) and isinstance(t.value, ast.Name) and t.value.id == 'POST_ROUTES'
                    and isinstance(t.slice, ast.Constant) and isinstance(node.value, ast.Name)):
                post_table[t.slice.value] = node.value.id
            if isinstance(t, ast.Name) and t.id == 'POST_ROUTES' and isinstance(node.value, ast.DictComp):
                for r in ast.literal_eval(node.value.generators[0].iter):
                    post_table[r] = node.value.value.id
    py_doc = py_routes_doc(ast.get_docstring(trees['em_py']) or '')
    for r, h in post_table.items():
        if ('POST', r) in seen:
            continue
        seen.add(('POST', r))
        if r.startswith('/py/'):
            text = py_doc.get(r, ('POST', ''))[1]
        else:
            fn = handlers.get(h)
            text = ast.get_docstring(fn) if fn is not None else ''
            # the docstring of a handler that hands the work on says it in its first paragraph
            if not text:
                worker = h.replace('_route', '_answer').lstrip('_')
                fn2 = handlers.get(worker)
                text = ast.get_docstring(fn2) if fn2 is not None else ''
            text = (text or '').split('\n\n')[0]
        found[('route', 'POST', r)] = {'comment': text, 'fs': False, 'module': 'em_bridge'}
    # /py/layer-image: GET, described in em_py's docstring
    if ('GET', '/py/layer-image') in seen and '/py/layer-image' in py_doc:
        found[('route', 'GET', '/py/layer-image')]['comment'] = py_doc['/py/layer-image'][1]
    # the prefixes read in their module must have given routes
    for (kind, method, r), meta in list(found.items()):
        if kind != 'prefix':
            continue
        del found[(kind, method, r)]
        if not any(k[0] == 'route' and k[1] == method and k[2].startswith(r) for k in found):
            # a prefix whose routes are not literal here (a path in the URL): listed as it is
            found[('route', method, r + '<path>')] = meta
    comment_level = re.search(r'^BRIDGE_LEVEL\s*=\s*(\d+)', files['em_bridge'], re.M)
    if not comment_level:
        raise SystemExit('BRIDGE_LEVEL: not found in em_bridge.py')
    lvl_line = files['em_bridge'][:comment_level.start()].count('\n') + 1
    levels = levels_from(comments['em_bridge'].get(lvl_line, ''))
    rows, left_out = [], []
    for (kind, method, r), meta in found.items():
        why = embargoed(r)
        if why:
            left_out.append((method, r, why))
            continue
        gate = 'secret' if r.startswith('/py/') else ('files' if meta['fs'] or r.startswith('/fs/') else 'origin')
        text = clean_route_text(meta['comment'])
        feat = EXPERIMENTAL_ROUTES.get(r)
        if feat:
            text = (text + ' ' if text else '') + '*Experimental* (the function ``' + feat + '``).'
        rows.append({'method': method, 'route': r, 'gate': gate, 'level': level_of(r, levels),
                     'text': text, 'group': group_of(r)})
    return int(comment_level.group(1)), rows, left_out


def bridge_page(src, lib):
    level, rows, left_out = bridge_routes(src)
    empy = src.read('tools/em_py.py')
    py_level = re.search(r'^LEVEL\s*=\s*(\d+)', empy, re.M).group(1)
    main = src.read('frontend/src/main.ts')
    wanted = re.search(r'const BRIDGE_LEVEL_WANTED\s*=\s*(\d+)', main)
    out = [banner(src, lib)]
    out.append(f'Bridge level of this version: **{level}** (``BRIDGE_LEVEL`` of the bridge; the '
               f'Python session follows it, ``LEVEL`` = {py_level}; the page expects '
               f'{wanted.group(1) if wanted else "?"}). {len(rows)} routes.\n\n')
    unknown = sorted({r['route'] for r in rows if r['group'] is None})
    if unknown:
        raise SystemExit('routes in no group (add their prefix to GROUPS): ' + ', '.join(unknown))
    for title_, _ in GROUPS:
        mine = sorted((r for r in rows if r['group'] == title_), key=lambda r: (r['route'], r['method']))
        if not mine:
            continue
        out.append(title(title_, '-'))
        table = [[f'``{r["method"]}``', f'``{r["route"]}``', r['gate'],
                  str(r['level']) if r['level'] else '—', r['text'] or '—'] for r in mine]
        out.append(list_table(['Method', 'Route', 'Gate', 'Since level', 'What the code says'],
                              table, [8, 26, 9, 8, 49]))
        out.append('\n')
    print(f'  bridge: {len(rows)} routes, {len(left_out)} left out (embargo)')
    for m, r, why in sorted(left_out, key=lambda x: x[1]):
        print(f'    left out {m} {r}: {why}')
    return ''.join(out)


# ── the calls to a node ─────────────────────────────────────────────────────

#: a route of the node as the code NAMES it, with its method (in a comment or a string)
_NAMED = re.compile(r'\b(GET|POST|PUT|PATCH|DELETE|HEAD)\s+(?:\{node\}|<hub>|\{base\}|\$\{\w+\})?(/v1/[^\s`"\'),;]+)')
#: a URL the page builds: `${base}/v1/…`
_TS_URL = re.compile(r'`\$\{([^}`]*)\}(/v1/[^`]*)`')
#: a call of the bridge: _node_call("POST", "/v1/…") or an f-string "{base}/v1/…"
_PY_CALL = re.compile(r'_node_call\(\s*"(\w+)",\s*f?"(/v1/[^"]*)"')
_PY_URL = re.compile(r'f"\{([^}"]*)\}(/v1/[^"\s]*)"')


def normal_path(p):
    p = p.split('?', 1)[0].rstrip('.…*').rstrip('/')
    p = re.sub(r'\$\{[^}]*?(\w+)\)*\}', lambda m: '{' + m.group(1) + '}', p)
    p = re.sub(r'\{urllib\.parse\.quote\((\w+)[^}]*\}', r'{\1}', p)
    p = re.sub(r'<([^>]+)>', r'{\1}', p)
    p = re.sub(r'\{\{(\w+)\}\}', r'{\1}', p)
    p = re.sub(r'(/v1/rooms/)\{(?:id|rid|room_id|this room|room)\}', r'\1{room}', p)
    p = re.sub(r'/(asset(?:-home)?)/(?:sha256:)?\{(?:hex|hexd|sha256|digest|digestKey|ref|sha)\}', r'/\1/{digest}', p)
    p = re.sub(r'/asset\(-home\)', '/asset', p)
    p = p.replace('{job_id}', '{id}').replace('{encodeURIComponent}', '{room}')
    return p.rstrip('/…') or p


def node_calls(src):
    if src.ref:
        names = subprocess.run(['git', '-C', src.root, 'ls-tree', '--name-only', src.ref, 'frontend/src/'],
                               check=True, capture_output=True, text=True).stdout.split()
    else:
        names = [os.path.join('frontend/src', f) for f in os.listdir(os.path.join(src.root, 'frontend/src'))]
    ts = [n for n in names if n.endswith('.ts') and '.test.' not in n and not n.endswith('.d.ts')]
    calls = {}

    def add(method, path, who, f, built=True):
        path = normal_path(path)
        if not path.startswith('/v1/') or path.startswith('/v1/messages') or ' ' in path or path == '/v1':
            return
        e = calls.setdefault(path, {'methods': set(), 'who': set(), 'files': set(), 'named': set()})
        if method:
            e['methods'].add(method)
        if built:
            e['who'].add(who)
            e['files'].add(os.path.basename(f))
        else:
            e['named'].add((who, os.path.basename(f)))

    for f in ts:
        text = src.read(f)
        for m in _NAMED.finditer(text):
            add(m.group(1), m.group(2), 'page', f, built=False)
        for m in _TS_URL.finditer(text):
            base, path = m.group(1), m.group(2)
            add('WebSocket' if 'ws' in base.lower() and path.endswith('/ws') else None, path, 'page', f)
    for f in ('tools/llm_provider.py', 'tools/em_bridge.py', 'tools/em_ai.py'):
        text = src.read(f)
        for m in _PY_CALL.finditer(text):
            add(m.group(1), m.group(2), 'bridge', f)
        for m in _PY_URL.finditer(text):
            tail = text[m.end(): m.end() + 300]
            mm = re.search(r'method="(\w+)"', tail)
            add(mm.group(1) if mm else None, m.group(2), 'bridge', f)
    # a route only NAMED (in a comment) is called by whoever names it, when nobody builds it
    for e in calls.values():
        if not e['who']:
            e['who'] = {w for w, _ in e['named']}
            e['files'] = {f for _, f in e['named']}
    # a path that ends with a placeholder and only begins others is a base the code builds on
    for p in [p for p, e in calls.items() if not e['methods'] and p.endswith('}')]:
        if any(q != p and q.startswith(p + '/') for q in calls):
            del calls[p]
    return calls


def node_page(src, lib):
    calls = node_calls(src)
    out = [banner(src, lib)]
    rows = []
    order = ('GET', 'HEAD', 'POST', 'PUT', 'PATCH', 'DELETE', 'WebSocket')
    for path, meta in sorted(calls.items()):
        methods = ' '.join(f'``{m}``' for m in order if m in meta['methods']) or '—'
        who = ' and '.join(w for w in ('page', 'bridge') if w in meta['who'])
        rows.append([f'``{path}``', methods, who, ', '.join(f'``{f}``' for f in sorted(meta['files']))])
    out.append(list_table(['Route of the node', 'Method, as the code names it', 'Who calls it',
                           'Where in the code'], rows, [34, 20, 12, 34]))
    print(f'  node: {len(rows)} routes')
    return ''.join(out)


# ── main ────────────────────────────────────────────────────────────────────

def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('emstudio', help='an EMStudio checkout (read only)')
    ap.add_argument('--ref', help='a tag or commit of EMStudio (git show); the working tree without it')
    ap.add_argument('--s3dgraphy', required=True, help='an s3Dgraphy checkout (read only)')
    ap.add_argument('--s3dgraphy-ref', help='a tag or commit of s3Dgraphy; default: v<the release EMStudio pins>')
    ap.add_argument('--out', default=OUT)
    a = ap.parse_args()
    src = Source(os.path.expanduser(a.emstudio), a.ref)
    lib = Library(a.s3dgraphy, a.s3dgraphy_ref or ('v' + pinned_s3dgraphy(src)))
    empy = ast.parse(src.read('tools/em_py.py'))
    emai = ast.parse(src.read('tools/em_ai.py'))
    llm = ast.parse(src.read('tools/llm_provider.py'))
    pages = {
        'em.rst': em_page(src, lib),
        'em-app.rst': em_app_page(src, lib, empy),
        'em-ai.rst': em_ai_page(src, lib, emai, llm),
        'bridge-routes.rst': bridge_page(src, lib),
        'node-calls.rst': node_page(src, lib),
    }
    for name, text in pages.items():
        write(os.path.join(a.out, name), text.rstrip('\n') + '\n')


if __name__ == '__main__':
    main()
