#!/usr/bin/env python3
"""Render the library VibeTopology to html, with every name linked.

Typical use, from the folder VibeTopology:

    translation/render-html.py

which asks AnTT, by `antt tokens`, for the tokens of every module in
source/, each with its kind and the place where it is defined, and writes
one page per module into html/, named as TypeTopology names its pages,
together with an index. `--antt` says where the program antt is, and
`--tokens DIR` keeps the tokens in DIR, in a folder for each version of
the library, and reads them from there when an earlier run has rendered
the same version.

The pages follow TypeTopology's own, made by Agda's --html backend and
admin-utilities/agda-html.py: the same stylesheet and colors, the same
names for the classes of the tokens, every use of a name linked to its
definition, and buttons fixed in the top right corner of every page, here
leading to the index of the library and to the page of the Agda module of
TypeTopology that the page translates. The name of each declaration, where
the declaration is defined, leads back to its definition in TypeTopology's
pages, as ORIGINS.tsv, which origins.py writes, says where that is.

Each page holds every character of the module as AnTT checked it, and
shows it as TypeTopology writes its code. What is shown otherwise is
marked up, and Agda.css says which lines of the stylesheet to take out
to see the text as checked:

    universes      ◌̇ {𝓤} and Type 𝓤 read 𝓤, as in (X : 𝓤), and
                   𝓤 + 1 reads 𝓤⁺, 0 reads 𝓤₀, (𝓤 ⊔ 𝓥) + 1 reads (𝓤 ⊔ 𝓥)⁺
    operators      ◌＝◌ x y reads x ＝ y, and ◌＝⟨◌⟩◌ x p q reads
                   x ＝⟨ p ⟩ q, where the operator's explicit parameters
                   are its placeholders
    brackets       those that application, which binds tighter than any
                   operator, and TypeTopology's fixities, in FIXITIES.tsv,
                   make unnecessary
    pairs          record { pr₁ = a ; pr₂ = b } reads (a , b), and the
                   empty record value reads ⋆
    implicits      the implicit arguments of an application, {𝓤, 𝓥} and
                   {X = A}, which Agda's source leaves to Agda, and the
                   implicit binders of a clause that nothing shown uses
    qualifiers     the module qualifier of a name, as in
                   MLTT⋅Sigma-Type.Σ, which the link says
    markers        the translator's line -- @generated name

The level parameters of a declaration, its implicit binders and the
implicit binders of a clause that the clause uses stay. The page of
MLTT.Universes keeps its universes as they are, that being where the
notation is defined.
"""

import argparse, concurrent.futures, hashlib, html, json, os, re, shutil, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LIBRARY = "VibeTopology"
ORIGINAL = "https://www.cs.bham.ac.uk/~mhe/TypeTopology/{}.html"
NOTATION_PAGE = "MLTT.Universes"

# AnTT's kinds of tokens, by the classes of Agda's stylesheet.

CLASS = {
    "keyword": "Keyword", "comment": "Comment", "numeral": "Number",
    "level": "Generalizable", "binder": "Bound", "variable": "Bound",
    "definition": "Function", "data-type": "Datatype", "record": "Record",
    "constructor": "InductiveConstructor", "field": "Field",
    "projection": "Field", "module": "Module",
}

NAMES = {"definition", "data-type", "record", "constructor", "field"}

CORNER = ('<div class="Corner" style="position:fixed; top:8px; right:8px; '
          'z-index:1; display:flex; gap:6px">{}</div>')
BUTTON = ('<a class="CornerButton" href="{href}" title="{title}" '
          'aria-label="{title}" style="padding:6px; line-height:0; '
          'background:white; border:2px solid #008B00; border-radius:7px; '
          'color:#008B00; box-shadow:0 2px 6px rgba(0,0,0,0.25)">{glyph}</a>')
GLYPH = ('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" '
         'stroke="currentColor" stroke-width="2.5" stroke-linecap="round" '
         'stroke-linejoin="round">{}</svg>')
HOUSE = '<path d="M3 11 L12 3 L21 11"/><path d="M6 10 V20 H18 V10"/>'
ARROW = '<path d="M12 20 V5"/><path d="M5 12 L12 5 L19 12"/>'
AGDA = ('<path d="M5 4 H15 L19 8 V20 H5 Z"/><path d="M15 4 V8 H19"/>'
        '<path d="M8 13 H16"/><path d="M8 16 H14"/>')

SUBSCRIPT = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def page_of(module):
    return module.replace("/", ".")


ORIGINS = {}


def read_origins(path):
    "Where TypeTopology defines each declaration: (page, name) to (page, anchor)."
    for line in open(path, encoding="utf-8"):
        if line.startswith("#"):
            continue
        mod, name, page, anchor = line.rstrip("\n").split("\t")
        ORIGINS[(mod, name)] = (page, anchor)


def original_page(page, originals):
    """The page of TypeTopology that a page translates: the page of the same
    name, else the one that most of its declarations come from, else the
    nearest enclosing module or index module of TypeTopology, as for a page
    that lists a directory's modules."""
    if page in originals:
        return page
    counts = {}
    for (mod, _), (p, _) in ORIGINS.items():
        if mod == page:
            counts[p] = counts.get(p, 0) + 1
    if counts:
        return max(sorted(counts), key=counts.get)
    parts = page.split(".")
    for k in range(len(parts), 0, -1):
        p = ".".join(parts[:k])
        for q in (p, p + ".index"):
            if q in originals:
                return q
    return None


# Reading a module: the tokens that AnTT reports, and the text between
# them, which is white space and punctuation, cut into pieces.

GAP = re.compile(r"\n|[^\S\n]+|[(){}]|[^\s(){}]+")


class Seg:
    __slots__ = ("start", "end", "text", "kind", "href", "anchor", "name",
                 "line", "tok")

    def __init__(self, start, end, text, kind, line):
        self.start, self.end, self.text, self.kind = start, end, text, kind
        self.href = self.anchor = self.name = self.tok = None
        self.line = line

    def significant(self):
        return self.kind != "space"


class Module:
    """A module's text as a flat list of pieces, each a token or a run of
    white space or of punctuation, with the pieces' byte offsets."""

    def __init__(self, module, data):
        self.module = module
        self.page = page_of(module)
        self.raw = open(os.path.join(ROOT, "source", module + ".antt"),
                        "rb").read()
        lines = self.raw.split(b"\n")
        self.line_start = [0]
        for l in lines:
            self.line_start.append(self.line_start[-1] + len(l) + 1)
        self.lines = lines
        self.segs = []
        pos, line = 0, 1
        for t in data["tokens"]:
            s, e = t["token"]["span"]
            if s > pos:
                self.gap(pos, s)
            seg = Seg(s, e, self.raw[s:e].decode(), t["token"]["kind"],
                      self.line_of(s))
            seg.tok = t
            self.segs.append(seg)
            pos = e
        if pos < len(self.raw):
            self.gap(pos, len(self.raw))

    def line_of(self, offset):
        lo, hi = 0, len(self.line_start) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self.line_start[mid] <= offset:
                lo = mid
            else:
                hi = mid - 1
        return lo + 1

    def gap(self, s, e):
        text = self.raw[s:e].decode()
        off = s
        for m in GAP.finditer(text):
            piece = m.group()
            n = len(piece.encode())
            kind = "space" if piece.isspace() else "symbol"
            self.segs.append(Seg(off, off + n, piece, kind,
                                 self.line_of(off)))
            off += n

    def offset(self, line, column):
        "The byte offset of a line and a column counted in characters."
        text = self.lines[line - 1].decode()
        return self.line_start[line - 1] + len(text[:column - 1].encode())


# The structure that the hiding needs: matching brackets, and the left
# hand sides of clauses.

def brackets(segs):
    match, stack = {}, []
    for i, s in enumerate(segs):
        if s.kind == "symbol" and s.text in "({":
            stack.append(i)
        elif s.kind == "symbol" and s.text in ")}" and stack:
            j = stack.pop()
            match[j], match[i] = i, j
    return match


def left_hand_sides(segs, match):
    """The pieces on the left of the `=` of a clause: a line whose first
    piece is a name, as far as its first `=` outside brackets."""
    lhs = set()
    i, n = 0, len(segs)
    while i < n:
        at_line_start = i == 0 or segs[i - 1].text.endswith("\n") or (
            segs[i - 1].kind == "space" and "\n" in segs[i - 1].text)
        s = segs[i]
        if at_line_start and s.kind in ("space",) and "\n" not in s.text \
                and i + 1 < n:
            i += 1
            s = segs[i]
        if at_line_start and s.kind not in ("space", "symbol", "keyword",
                                            "comment"):
            j, depth, found = i, 0, None
            while j < n and not (segs[j].kind == "space"
                                 and "\n" in segs[j].text):
                t = segs[j]
                if t.kind == "symbol" and t.text in "({":
                    depth += 1
                elif t.kind == "symbol" and t.text in ")}":
                    depth -= 1
                elif t.kind == "symbol" and t.text == "=" and depth == 0:
                    found = j
                    break
                j += 1
            if found is not None:
                lhs.update(range(i, found))
            i = j + 1
            continue
        i += 1
    return lhs


def prev_sig(segs, i):
    i -= 1
    while i >= 0 and not segs[i].significant():
        i -= 1
    return i


def next_sig(segs, i):
    i += 1
    while i < len(segs) and not segs[i].significant():
        i += 1
    return i


# Levels: a level expression read from its pieces, and shown as
# TypeTopology writes it.

class Level:
    def __init__(self, op, args, seg=None):
        self.op, self.args, self.seg = op, args, seg


def parse_level(segs, i, j):
    "The level expression in the significant pieces from i to j, or None."
    items = [k for k in range(i, j) if segs[k].significant()]
    pos = [0]

    def peek():
        return segs[items[pos[0]]] if pos[0] < len(items) else None

    def atom():
        s = peek()
        if s is None:
            return None
        if s.kind == "symbol" and s.text == "(":
            pos[0] += 1
            e = expr()
            t = peek()
            if e is None or t is None or t.text != ")":
                return None
            pos[0] += 1
            return e
        if s.kind == "level" or (s.kind == "variable" and
                                 s.text.startswith("𝓤")):
            pos[0] += 1
            return Level("var", [], s)
        if s.kind == "numeral":
            pos[0] += 1
            return Level("num", [], s)
        return None

    def term():
        a = atom()
        if a is None:
            return None
        s = peek()
        while s is not None and s.kind == "symbol" and s.text == "+":
            pos[0] += 1
            k = peek()
            if k is None or k.kind != "numeral":
                return None
            pos[0] += 1
            a = Level("succ", [a], k)
            s = peek()
        return a

    def expr():
        a = term()
        if a is None:
            return None
        s = peek()
        while s is not None and s.kind == "symbol" and s.text == "⊔":
            pos[0] += 1
            b = term()
            if b is None:
                return None
            a = Level("max", [a, b])
            s = peek()
        return a

    e = expr()
    return e if e is not None and pos[0] == len(items) else None


def show_level(lv, link):
    "The html of a level, with its variables linked by `link`."
    if lv.op == "var":
        return link(lv.seg)
    if lv.op == "num":
        return '<a class="Generalizable">𝓤%s</a>' % lv.seg.text.translate(
            SUBSCRIPT)
    if lv.op == "succ":
        inner = show_level(lv.args[0], link)
        if lv.args[0].op == "max":
            inner = '<a class="Symbol">(</a>%s<a class="Symbol">)</a>' % inner
        return inner + '<a class="Generalizable">%s</a>' % (
            "⁺" * int(lv.seg.text))
    return '%s <a class="Symbol">⊔</a> %s' % (show_level(lv.args[0], link),
                                             show_level(lv.args[1], link))


OPENERS = {"(", ":", "→", "=", ",", "{", ";", "λ"}
CLOSERS = {")", "}", "→", ",", ";", "="}


# What is shown otherwise than written. Each is a region of pieces, from a
# first to a last: hidden, or hidden with something shown after it, or an
# application of an operator shown in infix form.

class Marks:
    def __init__(self, n):
        self.opens = [[] for _ in range(n)]
        self.closes = [[] for _ in range(n)]
        self.after = [""] * n
        self.covered = [False] * n
        self.infix = {}

    def hide(self, first, last, tag):
        self.opens[first].append("<%s>" % tag)
        self.closes[last].append("</%s>" % tag)
        for k in range(first, last + 1):
            self.covered[k] = True

    def replace(self, first, last, shown):
        self.hide(first, last, "as-checked")
        self.after[last] += "<shown>%s</shown>" % shown


def with_space_before(segs, i):
    "i, or the run of spaces before it on the same line."
    if i > 0 and segs[i - 1].kind == "space" and segs[i - 1].text != "\n":
        return i - 1
    return i


def inside(segs, i, j):
    return [k for k in range(i + 1, j) if segs[k].significant()]


def top_level(segs, items, match, text):
    "The items at depth 0 whose text is `text`."
    out, skip = [], -1
    for k in items:
        if k <= skip:
            continue
        if segs[k].kind == "symbol" and segs[k].text in "({":
            skip = match.get(k, k)
            continue
        if segs[k].kind == "symbol" and segs[k].text == text:
            out.append(k)
    return out


def clause_ends(segs, lhs):
    "For each piece on a left hand side, the last piece of its clause."
    ends, n = {}, len(segs)
    order = sorted(lhs)
    k = 0
    while k < len(order):
        start = order[k]
        run = [start]
        while k + 1 < len(order) and order[k + 1] == run[-1] + 1:
            k += 1
            run.append(order[k])
        e = run[-1] + 1
        while e < n:
            if segs[e].text == "\n" and e + 1 < n and not (
                    segs[e + 1].kind == "space" or segs[e + 1].text == "\n"):
                break
            e += 1
        for r in run:
            ends[r] = min(e, n - 1)
        k += 1
    return ends


def mark(mod):
    segs = mod.segs
    n = len(segs)
    match = brackets(segs)
    lhs = left_hand_sides(segs, match)
    ends = clause_ends(segs, lhs)
    m = Marks(n)

    def is_here(s, d):
        return os.path.realpath(os.path.join(ROOT, d["file"])) == \
            os.path.realpath(os.path.join(ROOT, "source",
                                          mod.module + ".antt"))

    def declared_here(s):
        if s.tok is None or s.kind not in NAMES:
            return False
        return any(is_here(s, d) and mod.offset(d["line"], d["column"])
                   == s.start for d in s.tok["definitions"])

    implicit = [False] * n

    def used(binder, first, last):
        for k in range(first, last + 1):
            t = segs[k].tok
            if t is None or segs[k].kind == "binder" or implicit[k]:
                continue
            for d in t["definitions"]:
                if is_here(segs[k], d) and mod.offset(
                        d["line"], d["column"]) == binder.start:
                    return True
        return False

    # The translator's markers, `-- @generated name`, with their line.
    for i, s in enumerate(segs):
        if s.kind == "comment" and s.text.startswith("-- @generated"):
            last = i + 1 if i + 1 < n and segs[i + 1].text == "\n" else i
            m.hide(i, last, "generated")

    # Implicit arguments, and then implicit binders on the left of a
    # clause, which are hidden where nothing shown uses them.
    for i, s in [(i, s) for i, s in enumerate(segs) if i not in lhs] + \
            [(i, s) for i, s in enumerate(segs) if i in lhs]:
        if m.covered[i] or s.kind != "symbol" or s.text != "{":
            continue
        j = match.get(i)
        if j is None:
            continue
        p = prev_sig(segs, i)
        if p < 0:
            continue
        ps = segs[p]
        if ps.kind == "keyword" or (ps.kind == "symbol"
                                    and ps.text not in (")", "}")):
            continue
        if ps.text == "◌̇" or declared_here(ps):
            continue
        items = inside(segs, i, j)
        if top_level(segs, items, match, ":"):
            continue
        named = len(items) >= 3 and segs[items[1]].text == "=" \
            and segs[items[0]].text not in "(){}"
        levels_only = all(segs[k].kind in ("level", "numeral")
                          or segs[k].text in (",", "⊔", "+", "(", ")")
                          for k in items)
        if not (named or levels_only):
            continue
        if i in lhs:
            if not (named and len(items) == 3
                    and segs[items[2]].kind == "binder"):
                continue
            binder = segs[items[2]]
            if not used(binder, j + 1, ends.get(i, n - 1)):
                m.hide(with_space_before(segs, i), j, "implicit")
            elif segs[items[0]].text == binder.text:
                m.hide(items[0], items[2] - 1, "implicit")
            continue
        first = with_space_before(segs, i)
        m.hide(first, j, "implicit")
        for k in range(first, j + 1):
            implicit[k] = True

    # Universes.
    universes = []
    if mod.page != NOTATION_PAGE:
        for i, s in enumerate(segs):
            if m.covered[i]:
                continue
            lv, j = None, None
            if s.kind in NAMES and s.text == "◌̇":
                b = next_sig(segs, i)
                if b < n and segs[b].text == "{" and b in match:
                    j = match[b]
                    lv = parse_level(segs, b + 1, j)
            elif s.kind == "keyword" and s.text == "Type":
                b = next_sig(segs, i)
                if b < n and segs[b].text == "(" and b in match:
                    j = match[b]
                    lv = parse_level(segs, b, j + 1)
                elif b < n and segs[b].kind in ("level", "numeral"):
                    j, lv = b, parse_level(segs, b, b + 1)
            if lv is not None:
                universes.append((i, j, lv))
                for k in range(i, j + 1):
                    m.covered[k] = True
    uni_at = {i: (j, lv) for i, j, lv in universes}

    # Pairs, record { pr₁ = a ; pr₂ = b }, shown (a , b), and the empty
    # record value, shown ⋆.
    pairs = []
    for i, s in enumerate(segs):
        if s.kind != "keyword" or s.text != "record" or m.covered[i]:
            continue
        b = next_sig(segs, i)
        if b >= n or segs[b].text != "{" or b not in match:
            continue
        j = match[b]
        items = inside(segs, b, j)
        if not items:
            pairs.append((i, j, None))
            continue
        semis = top_level(segs, items, match, ";")
        if len(semis) != 1:
            continue
        f1 = [k for k in items if k < semis[0]]
        f2 = [k for k in items if k > semis[0]]
        if len(f1) < 3 or len(f2) < 3 or segs[f1[0]].text != "pr₁" or \
                segs[f2[0]].text != "pr₂" or segs[f1[1]].text != "=" or \
                segs[f2[1]].text != "=":
            continue
        pairs.append((i, j, (f1[2], f1[-1], f2[2], f2[-1])))

    # Applications of operators, ◌＝◌ x y, shown x ＝ y.
    def atom(k):
        "The last piece of the argument that starts at k, or None."
        s = segs[k]
        if k in uni_at:
            e = uni_at[k][0]
        elif s.kind == "symbol" and s.text == "(" and k in match:
            e = match[k]
        elif s.kind == "keyword" and s.text == "record":
            b = next_sig(segs, k)
            if b >= n or b not in match:
                return None
            e = match[b]
        elif s.kind in ("variable", "binder", "level", "numeral") or (
                s.kind in NAMES and ("◌" not in s.text or s.text == "◌̇")):
            e = k
        else:
            return None
        while e + 1 < n and segs[e + 1].kind == "projection":
            e += 1
        return e

    def binds_tighter(h, parts, t, count, inner, e):
        """Whether the operator applied at `inner`, the t-th argument of
        the one at h, needs no brackets there, by TypeTopology's
        fixities."""
        if inner not in m.infix or m.infix[inner][3]:
            return False
        if m.infix[inner][1][-1][1] != prev_sig(segs, e):
            return False
        left = t == 0 and not parts[0]
        right = t == count - 1 and not parts[-1]
        if not (left or right):
            return False
        fo, fi = fixity(mod, segs[h]), fixity(mod, segs[inner])
        if fo is None or fi is None:
            return False
        if fi[0] != fo[0]:
            return fi[0] > fo[0]
        return (left and fo[1] == fi[1] == "l") or (
            right and fo[1] == fi[1] == "r")

    def application(a, e):
        "Whether what shows between the brackets a and e is f x y."
        k, count = a + 1, 0
        while k < e:
            if not segs[k].significant() or (m.covered[k]
                                             and k not in uni_at):
                k += 1
                continue
            s = segs[k]
            if k in m.infix or (s.kind in NAMES and "◌" in s.text
                                and k != next_sig(segs, a)):
                return False
            if s.kind in NAMES and "◌" in s.text:
                count += 1
                k += 1
                continue
            if k in uni_at and uni_at[k][1].op == "max":
                return False
            end = atom(k)
            if end is None:
                return False
            count += 1
            k = end + 1
        return count >= 2

    for h, s in enumerate(segs):
        if s.kind not in NAMES or "◌" not in s.text or s.text == "◌̇":
            continue
        if m.covered[h]:
            continue
        name = s.text.rpartition(".")[2] if "." in s.text else s.text
        parts = name.split("◌")
        arity = len(parts) - 1
        explicit = explicit_parameters(s)
        if explicit is None or explicit < arity or (
                explicit > arity and leading_types(s, arity)):
            continue
        p = prev_sig(segs, h)
        while p >= 0 and m.covered[p] and not segs[p].text == "\n" \
                and p not in uni_at:
            p = prev_sig(segs, p)
        if p >= 0 and not (segs[p].kind == "symbol" and (
                segs[p].text in OPENERS or segs[p].text == ".")
                or segs[p].kind == "keyword"):
            if not any("\n" in segs[k].text for k in range(p + 1, h)):
                continue
        args, k, gaps = [], h + 1, []
        while len(args) < arity and k < n:
            if m.covered[k] and k not in uni_at:
                g = k
                while k < n and m.covered[k] and k not in uni_at:
                    k += 1
                gaps.append((g, k - 1))
                continue
            if segs[k].kind == "space":
                k += 1
                continue
            e = atom(k)
            if e is None:
                break
            args.append((k, e))
            k = e + 1
        if len(args) < arity or not args:
            continue
        q = next_sig(segs, args[-1][1])
        while q < n and m.covered[q] and q not in uni_at:
            q = next_sig(segs, q)
        more = q < n and atom(q) is not None and not any(
            segs[k].text == "\n" for k in range(args[-1][1] + 1, q))
        m.infix[h] = (parts, args, gaps, more)

    for h, (parts, args, gaps, more) in m.infix.items():
        for t, (a, e) in enumerate(args):
            if not (segs[a].text == "(" and match.get(a) == e):
                continue
            inner = next_sig(segs, a)
            enclosed = bool(parts[t]) and bool(parts[t + 1])
            if enclosed or application(a, e) or binds_tighter(
                    h, parts, t, len(args), inner, e):
                m.hide(a, a, "implicit")
                m.hide(e, e, "implicit")
                m.hide(a, a, "implicit")
                m.hide(e, e, "implicit")

    return m, universes, pairs


FIXITIES = {}
FIXITIES_BY_NAME = {}


def read_fixities(path):
    for line in open(path, encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        module, op, prec, assoc = line.rstrip("\n").split("\t")
        FIXITIES[(module, op)] = (int(prec), assoc)
        FIXITIES_BY_NAME.setdefault(op, set()).add((int(prec), assoc))


def fixity(mod, s):
    """The fixity of the operator s, as the module that defines it
    declares it, or Agda's default, infix 20, for an operator that has no
    declaration anywhere, or None where that cannot be told."""
    name = s.text.rpartition(".")[2] if "." in s.text else s.text
    d = s.tok["definitions"][0] if s.tok and s.tok["definitions"] else None
    if d is not None:
        module = os.path.relpath(os.path.realpath(os.path.join(
            ROOT, d["file"])), os.path.realpath(os.path.join(
                ROOT, "source")))[:-len(".antt")].replace("/", ".")
        if (module, name) in FIXITIES:
            return FIXITIES[(module, name)]
    known = FIXITIES_BY_NAME.get(name)
    if known is None:
        return (20, "n")
    return next(iter(known)) if len(known) == 1 else None


def leading_types(s, count):
    """Whether one of the first `count` explicit parameters of the name s
    is a type or a family of types, which the translator made explicit
    where Agda has it implicit, as X and A in ◌∼◌ X A f g."""
    t = s.tok["hover"]["declared"]
    found = re.findall(r"\((\S+) : ((?:[^()]|\([^()]*\))*)\)", t)
    for _, ty in found[:count]:
        if re.search(r"(◌̇ \{[^}]*\}|Type \S+)\s*$", ty):
            return True
    return False


def explicit_parameters(s):
    """How many explicit parameters the declared type of the name s has,
    named as AnTT's signatures name them, (x : A) →, before its result."""
    hover = s.tok.get("hover") if s.tok else None
    if not hover or not hover.get("declared"):
        return None
    t = hover["declared"]
    depth, i, colon = 0, 0, None
    while i < len(t):
        c = t[i]
        if c in "({[":
            depth += 1
        elif c in ")}]":
            depth -= 1
        elif c == ":" and depth == 0:
            colon = i
            break
        i += 1
    if colon is None:
        return None
    t = t[colon + 1:]
    count, depth, i = 0, 0, 0
    at_binder = True
    while i < len(t):
        c = t[i]
        if at_binder and not c.isspace():
            if c == "(" and re.match(r"\(\S+ :", t[i:]):
                count += 1
            elif c != "{":
                break
            at_binder = False
        if c in "({[":
            depth += 1
        elif c in ")}]":
            depth -= 1
        elif depth == 0 and t.startswith("→", i):
            at_binder = True
        i += 1
    return count


OPENERS = {"(", ":", "→", "=", ",", "{", ";", "λ", "×"}
CLOSERS = {")", "}", "→", ",", ";", "="}


def single_atoms(mod, m, universes):
    """Brackets around what shows as one name only, as `(𝟘)` once the
    level argument of 𝟘 {𝓤} is hidden: the brackets are hidden too."""
    segs = mod.segs
    match = brackets(segs)
    uni = {i: j for i, j, _ in universes}
    maxes = {i for i, _, lv in universes if lv.op == "max"}
    for i, s in enumerate(segs):
        if s.kind != "symbol" or s.text != "(" or m.covered[i] \
                or i not in match:
            continue
        j = match[i]
        if j + 1 < len(segs) and segs[j + 1].kind == "projection":
            continue
        shown, k = [], i + 1
        while k < j:
            if k in uni:
                shown.append(k)
                k = uni[k] + 1
                continue
            if segs[k].significant() and not m.covered[k]:
                shown.append(k)
            k += 1
        if len(shown) == 1 and segs[shown[0]].kind not in ("symbol",
                                                           "keyword") \
                and shown[0] not in m.infix and shown[0] not in maxes:
            m.hide(i, i, "implicit")
            m.hide(j, j, "implicit")


# Writing a page.

def link_of(mod, seg, pages, modules_by_file):
    "The href and the class of a token."
    cls = CLASS.get(seg.kind, "Symbol")
    if seg.kind == "module":
        name = seg.text
        if name.startswith(LIBRARY + "."):
            name = name[len(LIBRARY) + 1:]
        return (name + ".html" if name in pages else None), cls
    if seg.tok is None or not seg.tok["definitions"]:
        return None, cls
    d = seg.tok["definitions"][0]
    path = os.path.realpath(os.path.join(ROOT, d["file"]))
    target = modules_by_file.get(path)
    if target is None:
        return None, cls
    off = target.offset(d["line"], d["column"])
    return "%s.html#%d" % (target.page, off), cls


class Writer:
    def __init__(self, mod, pages, modules_by_file, targets):
        self.mod, self.pages, self.by_file = mod, pages, modules_by_file
        self.targets = targets
        self.names_done = set()

    def anchor(self, seg, body=None, with_id=True):
        mod = self.mod
        href, cls = link_of(mod, seg, self.pages, self.by_file)
        text = seg.text
        if body is None:
            body = html.escape(text)
            if seg.kind in NAMES and "." in text and not \
                    text.startswith("."):
                q, _, last = text.rpartition(".")
                if q and last:
                    body = "<qualifier>%s.</qualifier>%s" % (
                        html.escape(q), html.escape(last))
        pre, attrs = "", ""
        if with_id and seg.start in self.targets:
            attrs = ' id="%d"' % seg.start
            if seg.kind in NAMES and href == "%s.html#%d" % (mod.page,
                                                             seg.start):
                bare = text.rpartition(".")[2] if "." in text else text
                if bare not in self.names_done:
                    self.names_done.add(bare)
                    pre = '<a id="%s"></a>' % html.escape(bare, quote=True)
        title = ""
        if seg.kind in NAMES and href == "%s.html#%d" % (mod.page, seg.start):
            # the definition: its name leads back to TypeTopology
            bare = text.rpartition(".")[2] if "." in text else text
            origin = ORIGINS.get((mod.page, bare))
            if origin:
                page, anchor = origin
                href = ORIGINAL.format(page) + ("#" + anchor if anchor else "")
                title = ("The definition in TypeTopology" if anchor else
                         "The module of TypeTopology that defines this")
        if href:
            if href.startswith(mod.page + ".html#"):
                href = href[len(mod.page) + 5:]
            attrs += ' href="%s"' % html.escape(href, quote=True)
        if title:
            attrs += ' title="%s"' % title
        return '%s<a%s class="%s">%s</a>' % (pre, attrs, cls, body)

    def piece(self, k):
        s = self.mod.segs[k]
        if s.kind == "space":
            return s.text
        if s.kind == "symbol":
            return '<a class="Symbol">%s</a>' % html.escape(s.text)
        return self.anchor(s)


def render(mod, pages, modules_by_file, originals, targets):
    segs = mod.segs
    m, universes, pairs = mark(mod)
    w = Writer(mod, pages, modules_by_file, targets)

    def link(seg):
        return w.anchor(seg, with_id=False)

    for first, last, lv in universes:
        p, q = prev_sig(segs, first), next_sig(segs, last)
        shown = show_level(lv, link)
        if lv.op == "max":
            ps = segs[p].text if p >= 0 else "("
            qs = segs[q].text if q < len(segs) else ")"
            line_end = q >= len(segs) or any(
                segs[k].text == "\n" for k in range(last + 1, q))
            if not (ps in OPENERS and (qs in CLOSERS or line_end)):
                shown = ('<a class="Symbol">(</a>%s<a class="Symbol">)</a>'
                         % shown)
        m.replace(first, last, shown)

    sym = '<a class="Symbol">%s</a>'
    for i, j, fields in pairs:
        if fields is None:
            m.replace(i, j, sym % "⋆")
            continue
        a1, e1, a2, e2 = fields
        m.replace(i, a1 - 1, sym % "(")
        m.replace(e1 + 1, a2 - 1, " " + sym % "," + " ")
        m.replace(e2 + 1, j, sym % ")")

    single_atoms(mod, m, universes)

    def emit(i, j, out):
        k = i
        while k <= j:
            if k in m.infix:
                parts, args, gaps, more = m.infix[k]
                last = args[-1][1]
                if last <= j:
                    infix(k, parts, args, gaps, more, out)
                    k = last + 1
                    continue
            out.extend(m.opens[k])
            out.append(w.piece(k))
            out.extend(reversed(m.closes[k]))
            out.append(m.after[k])
            k += 1

    def infix(h, parts, args, gaps, more, out):
        s = segs[h]
        out.extend(m.opens[h])
        if more:
            out.append('<shown><a class="Symbol">(</a></shown>')
        shown = []
        for n, part in enumerate(parts):
            if part:
                body = "<shown>%s</shown>" % html.escape(part)
                if not any(kind == "op" for kind, _ in shown):
                    body = "<as-checked>%s</as-checked>%s" % (
                        html.escape(s.text), body)
                shown.append(("op", w.anchor(s, body, with_id=not any(
                    kind == "op" for kind, _ in shown))))
            if n < len(args):
                shown.append(("arg", args[n]))
        hidden_gaps = []
        for g, e in gaps:
            sub = []
            emit(g, e, sub)
            hidden_gaps.append("".join(sub))
        first = True
        for kind, x in shown:
            if not first:
                out.append("<shown> </shown>")
            first = False
            if kind == "op":
                out.append(x)
                if hidden_gaps:
                    out.extend(hidden_gaps)
                    hidden_gaps = []
            else:
                emit(x[0], x[1], out)
        out.extend(hidden_gaps)
        if more:
            out.append('<shown><a class="Symbol">)</a></shown>')
        out.extend(reversed(m.closes[h]))
        out.append(m.after[h])

    out = []
    emit(0, len(segs) - 1, out)
    return ('<!DOCTYPE HTML>\n<html><head><meta charset="utf-8">'
            '<title>%s</title><link rel="stylesheet" href="Agda.css">'
            '</head><body>%s<pre class="Agda">%s</pre></body></html>\n'
            % (html.escape(mod.page), corner(mod.module, originals),
               "".join(out)))


def index_above(module):
    return "index.html#" + module.split("/")[0]


def corner(module, originals):
    buttons = []
    page = original_page(page_of(module), originals)
    if page:
        buttons.append(BUTTON.format(href=ORIGINAL.format(page),
                                     title="The Agda module in TypeTopology",
                                     glyph=GLYPH.format(AGDA)))
    buttons.append(BUTTON.format(href=index_above(module),
                                 title="The modules of this directory",
                                 glyph=GLYPH.format(ARROW)))
    buttons.append(BUTTON.format(href="index.html",
                                 title="The index of the library",
                                 glyph=GLYPH.format(HOUSE)))
    return CORNER.format("".join(buttons))


def link_targets(mods, pages, by_file):
    "For each page, the offsets that some link leads to."
    targets = {mod.page: set() for mod in mods.values()}
    for mod in mods.values():
        for s in mod.segs:
            if s.tok is None or s.kind in ("module", "comment", "keyword"):
                continue
            href, _ = link_of(mod, s, pages, by_file)
            if href:
                page, _, off = href.rpartition(".html#")
                targets[page].add(int(off))
    return targets


def index_page(modules, originals):
    tops = {}
    for m in modules:
        tops.setdefault(m.split("/")[0], []).append(m)
    out = ['<a class="Background">VibeTopology\n\n'
           'TypeTopology was created by people, for people. Martin Escardo\n'
           'started it around 2010, and its contributors have written it with\n'
           'him ever since. The definitions, the theorems, the proofs and the\n'
           'ideas behind them are all theirs, and TypeTopology itself is the\n'
           'place to read, learn from and cite this mathematics: </a>'
           '<a href="%s" class="Background">TypeTopology</a>'
           '<a class="Background">\n\n'
           'This is a mechanical translation of their work into AnTT, made at\n'
           'Martin\'s request by Claude, Anthropic\'s AI model, and by the\n'
           'translator agda2antt, and checked by AnTT. Every module below is\n'
           'checked by AnTT in full, and the name of each declaration, where\n'
           'it is defined, leads back to its definition in TypeTopology.\n'
           'Universes are shown as TypeTopology shows them, as in (X : 𝓤),\n'
           'and implicit arguments are hidden, as in the Agda source.\n\n'
           'How the translation was done: </a>' % ORIGINAL.format("index"),
           '<a href="https://github.com/'
           'martinescardo/VibeTopology/blob/main/docs/how-it-was-done.md" '
           'class="Background">docs/how-it-was-done.md</a>\n\n']
    for top in sorted(tops):
        out.append('<a id="%s"></a><a class="Keyword">%s</a>\n\n' % (
            html.escape(top, quote=True), html.escape(top)))
        for m in sorted(tops[top]):
            p = page_of(m)
            out.append('  <a href="%s.html" class="Module">%s</a>\n' % (
                html.escape(p, quote=True), html.escape(p)))
        out.append("\n")
    return ('<!DOCTYPE HTML>\n<html><head><meta charset="utf-8">'
            '<title>VibeTopology</title><link rel="stylesheet" '
            'href="Agda.css"></head><body><pre class="Agda">%s</pre>'
            '</body></html>\n' % "".join(out))


def tokens(module, antt, tokdir):
    path = tokdir and os.path.join(tokdir, page_of(module) + ".json")
    if path and os.path.exists(path):
        raw = open(path, "rb").read()
    else:
        r = subprocess.run([antt, "tokens", "--type-limit", "4096",
                            "source/%s.antt" % module], cwd=ROOT,
                           capture_output=True, check=True)
        raw = r.stdout
        if tokdir:
            open(path, "wb").write(raw)
    return json.loads(raw[raw.index(b"{"):])


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--antt", default="antt")
    ap.add_argument("--tokens", default=None,
                    help="a folder for the tokens, kept for each version "
                    "of the library and read when there")
    ap.add_argument("--out", default=os.path.join(ROOT, "html"))
    ap.add_argument("--originals", default=None,
                    help="a list of TypeTopology's pages, one per line")
    ap.add_argument("--origins", default=os.path.join(HERE, "ORIGINS.tsv"),
                    help="where TypeTopology defines each declaration, "
                    "as origins.py writes it")
    args = ap.parse_args()
    modules = sorted(os.path.relpath(os.path.join(d, f),
                                     os.path.join(ROOT, "source"))[:-5]
                     for d, _, fs in os.walk(os.path.join(ROOT, "source"))
                     for f in fs if f.endswith(".antt") and not (
                         f == "Lib.antt" and d == os.path.join(ROOT,
                                                               "source")))
    tokdir = args.tokens
    if tokdir:
        # the tokens of one version of the library, whose links lead into
        # other modules, so every module's text counts
        digest = hashlib.sha256()
        for m in modules:
            digest.update(m.encode() + b"\0")
            digest.update(open(os.path.join(ROOT, "source", m + ".antt"),
                               "rb").read() + b"\0")
        tokdir = os.path.join(tokdir, digest.hexdigest()[:16])
        os.makedirs(tokdir, exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(8) as ex:
        data = dict(zip(modules, ex.map(
            lambda m: tokens(m, args.antt, tokdir), modules)))
    mods = {m: Module(m, data[m]) for m in modules}
    by_file = {os.path.realpath(os.path.join(ROOT, "source", m + ".antt")): x
               for m, x in mods.items()}
    pages = {page_of(m) for m in modules}
    originals = set()
    if args.originals:
        originals = {l.strip() for l in open(args.originals) if l.strip()}
    if os.path.isdir(args.out):
        shutil.rmtree(args.out)
    os.makedirs(args.out)
    shutil.copy(os.path.join(HERE, "Agda.css"), args.out)
    read_fixities(os.path.join(HERE, "FIXITIES.tsv"))
    if os.path.exists(args.origins):
        read_origins(args.origins)
    targets = link_targets(mods, pages, by_file)
    for m, mod in mods.items():
        with open(os.path.join(args.out, mod.page + ".html"), "w") as f:
            f.write(render(mod, pages, by_file, originals,
                           targets[mod.page]))
    with open(os.path.join(args.out, "index.html"), "w") as f:
        f.write(index_page(modules, originals))
    print("%d pages in %s" % (len(modules) + 1, args.out))


if __name__ == "__main__":
    main()
