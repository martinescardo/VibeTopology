#!/usr/bin/env python3
"""Find, for each declaration of VibeTopology, its definition in TypeTopology's html.

Typical use, from the folder VibeTopology:

    translation/origins.py --names WORK/emit-names.tsv --agda-html TT/html

where WORK is the folder in which regen.sh made the library, whose
emit-names.tsv the translator writes, one line for each Agda name with
the module and the name it has in AnTT, and TT/html is the html of
TypeTopology at the version translated, as Agda's --html backend writes
it. The result is ORIGINS.tsv, beside this script: for each declaration
of VibeTopology, its AnTT module, its AnTT name, the page of
TypeTopology that defines it and the anchor of its definition there.
render-html.py reads it, so that the name of each declaration at its
definition leads to the definition in TypeTopology.

Agda's html names an anchor for each name of a module that is in scope
from outside it, as `Monad.η-unit₀`, and numbers every other anchor by
its place in the file. A where-function or a definition of an
anonymous module `module _` has a numbered anchor only, and is found by
its name when the page defines that name once. A copy of a definition
made by applying a module, as `open Apartness pt` makes in
`Apartness.Negation`, has no definition in its page, and is found where
Agda's html links its uses, at the original. A declaration whose name
the page defines more than once, as where-functions `I` of several
proofs, is found from a declaration that uses it, its parent: a
where-function is defined after its parent and before the next
definition that Agda names, so it is the first definition of its name
after the parent's. A declaration found in none of these ways has the
page alone.
"""

import argparse, collections, html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))

NAMED = re.compile(r'<a id="([^"0-9][^"]*)"></a>')
SITE = re.compile(r'<a id="(\d+)" href="([^"#]*)\.html#(\d+)" class="(\w+)">([^<]*)</a>')
POS = re.compile(r'<a id="([^"0-9][^"]*)"></a><a id="(\d+)"')
TOKEN = re.compile(r'[^\s(){}]+')
USE = re.compile(r'<a id="\d+" href="([^"#]*)\.html#(\d+)" class="(\w+)">([^<]*)</a>')
DEFINING = {"Function", "Datatype", "Record", "InductiveConstructor",
            "CoinductiveConstructor", "Field", "Postulate", "Primitive"}


def read_page(path, page):
    text = open(path, encoding="utf-8").read()
    named = {html.unescape(n) for n in NAMED.findall(text)}
    sites = collections.defaultdict(list)
    for i, p, j, cls, name in SITE.findall(text):
        if p == page and i == j and cls in DEFINING:
            sites[html.unescape(name)].append(int(i))
    # where the uses of each name lead, when they all lead to one place
    uses = collections.defaultdict(set)
    for p, j, cls, name in USE.findall(text):
        if cls in DEFINING:
            uses[html.unescape(name)].add((p, j))
    # the places of the names that Agda names
    places = {html.unescape(n): int(i) for n, i in POS.findall(text)}
    return named, sites, uses, places


def blocks(root):
    "For each AnTT module of source/, its declarations and the tokens of each."
    out = {}
    for d, _, fs in os.walk(os.path.join(root, "source")):
        for f in fs:
            if not f.endswith(".antt"):
                continue
            mod = os.path.relpath(os.path.join(d, f), os.path.join(root, "source"))[:-5]
            mod = mod.replace(os.sep, ".")
            text = open(os.path.join(d, f), encoding="utf-8").read()
            parts = re.split(r"^-- @generated (\S+)\n", text, flags=re.M)
            out[mod] = {parts[k]: set(TOKEN.findall(parts[k + 1]))
                        for k in range(1, len(parts) - 1, 2)}
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--names", required=True)
    ap.add_argument("--agda-html", required=True)
    ap.add_argument("--out", default=os.path.join(HERE, "ORIGINS.tsv"))
    args = ap.parse_args()
    pages = {f[:-5] for f in os.listdir(args.agda_html) if f.endswith(".html")}
    rows = []
    for line in open(args.names, encoding="utf-8"):
        f = line.rstrip("\n").split("\t")
        if len(f) >= 5 and f[4] in ("whole", "override"):
            rows.append(f)

    def page_of(qname):
        parts = qname.split(".")
        for k in range(len(parts) - 1, 0, -1):
            p = ".".join(parts[:k])
            if p in pages:
                return p, ".".join(parts[k:])
        return None, None

    read = {}
    found = {}
    pending = []
    counts = collections.Counter()
    for f in rows:
        page, rel = page_of(f[0])
        if page is None:
            counts["no page"] += 1
            continue
        if page not in read:
            read[page] = read_page(os.path.join(args.agda_html, page + ".html"), page)
        named, sites, uses, places = read[page]
        local = rel.rpartition(".")[2]
        here = sites.get(local, [])
        key = (f[1], f[2])
        if rel in named:
            found[key] = (page, rel, places.get(rel))
            counts["named"] += 1
        elif len(here) == 1:
            found[key] = (page, str(here[0]), here[0])
            counts["only definition of its name"] += 1
        elif not here and len(uses.get(local, ())) == 1:
            p, j = next(iter(uses[local]))
            found[key] = (p, j, None)
            counts["copy, at the original"] += 1
        else:
            pending.append((key, page, local, here))
    # where-functions, from their parents, until nothing more is found
    decls = blocks(os.path.dirname(HERE))
    while True:
        left = []
        for key, page, local, here in pending:
            mod, name = key
            parents = [found[(mod, other)][2]
                       for other, toks in decls.get(mod, {}).items()
                       if other != name and name in toks
                       and (mod, other) in found and found[(mod, other)][0] == page
                       and found[(mod, other)][2] is not None]
            after = [x for x in here if parents and x > min(parents)]
            if after:
                start, pos = min(parents), after[0]
                named_between = any(start < q < pos for q in read[page][3].values())
                if not named_between:
                    found[key] = (page, str(pos), pos)
                    counts["where-function, after its parent"] += 1
                    continue
            left.append((key, page, local, here))
        if len(left) == len(pending):
            break
        pending = left
    for key, page, _, _ in pending:
        found[key] = (page, "", None)
        counts["page only"] += 1
    out = [(m, n, p, a) for (m, n), (p, a, _) in found.items()]
    with open(args.out, "w", encoding="utf-8") as o:
        o.write("# AnTT module\tAnTT name\tTypeTopology page\tanchor\n")
        for r in sorted(set(out)):
            o.write("\t".join(r) + "\n")
    print(", ".join("%s %d" % kv for kv in counts.most_common()))


if __name__ == "__main__":
    main()
