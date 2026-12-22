# VibeTopology

**TypeTopology was created by people, for people.** Martin Escardo
started it around 2010, and its contributors have written it with him
ever since, as a blackboard for new mathematics and, in its own words,
"to explain mathematics to people, not only to computers". The
definitions, the theorems, the proofs and the ideas behind them are all
theirs. The people who made it are listed in
[TypeTopology's README](https://github.com/martinescardo/TypeTopology/blob/master/README.md#current-typetopology-contributors-in-alphabetical-order-of-first-name)
and in
[`TT-AUTHORS.md`](https://github.com/martinescardo/TypeTopology/blob/master/TT-AUTHORS.md),
and [TypeTopology](https://github.com/martinescardo/TypeTopology) itself
is the place to read, learn from and cite this mathematics.

VibeTopology is a mechanical translation of their work into the proof
assistant AnTT, made at Martin's request by Claude, Anthropic's AI
model, and by the translator `agda2antt`, from Agda's elaborated syntax,
and checked by AnTT. It restates TypeTopology so that a second checker
can read it, and its html links each declaration back to the original.
It
holds the modules under `MLTT` and those of `source/TypeTopology`,
`source/Ordinals`, `source/Groups`, `source/Factorial`, `source/Fin`,
`source/Various`, `source/UF`, `source/InjectiveTypes`,
`source/DomainTheory` and `source/Locales`, those of the ten directories
that `source/InjectiveTypes` rests on, listed below, and everything that
all of these use.

## Contents

- [`source/`](source/) is the AnTT library `VibeTopology`, which
  [`antt-project.json`](antt-project.json) names. A module keeps its
  TypeTopology name, so `MLTT.Id` is
  [`source/MLTT/Id.antt`](source/MLTT/Id.antt), used as
  `from VibeTopology.MLTT.Id use ap`. Every declaration in it is admitted
  by AnTT.
- [`residue/`](residue/) lists, module by module, each declaration that
  was generated and left out because AnTT does not admit it, with AnTT's
  reason or the translator's. [`residue/SUMMARY.md`](residue/SUMMARY.md)
  has the totals.
- [`translation/`](translation/) has what the translation is made from:
  - [`ROOTS`](translation/ROOTS), the TypeTopology modules translated;
  - [`TYPETOPOLOGY-VERSION`](translation/TYPETOPOLOGY-VERSION), the
    version of TypeTopology used;
  - [`builtins.patch`](translation/builtins.patch),
    [`ir-codes.patch`](translation/ir-codes.patch) and
    [`splitting.patch`](translation/splitting.patch), changes made to
    that version before translating (below);
  - [`SPELLINGS.tsv`](translation/SPELLINGS.tsv), names that the
    translation spells otherwise than the translator would;
  - [`overrides/`](translation/overrides/), declarations written by hand
    in place of generated ones (below), and
    [`retired/`](translation/retired/), those that the translator has
    since learned to write itself;
  - [`regen.sh`](translation/regen.sh), which regenerates `source/` and
    `residue/` from scratch in about an hour and a half on a Mac mini with an
    Apple M6, with Agda working on several modules at once;
  - [`check-linux.sh`](translation/check-linux.sh), which checks the
    library on x86-64 Linux with AnTT's main kernel and then with its
    proved kernel, and which the workflow
    [`check-linux.yml`](.github/workflows/check-linux.yml) runs on
    GitHub's machines when it is started by hand;
  - [`render-html.py`](translation/render-html.py), which writes `html/`
    from `source/`, with AnTT's `antt tokens`, in about a quarter of an
    hour. It reads [`FIXITIES.tsv`](translation/FIXITIES.tsv), the
    fixities of TypeTopology's operators, which it uses for brackets,
    [`Agda.css`](translation/Agda.css), the stylesheet, and
    [`ORIGINS.tsv`](translation/ORIGINS.tsv), the place of each
    declaration's definition in TypeTopology's pages, which
    [`origins.py`](translation/origins.py) finds from the translator's
    table of names and from Agda's html of TypeTopology.
- [`html/`](html/) renders the library for reading, one page per module,
  named as TypeTopology names its pages, with every name linked to its
  definition and an index in [`html/index.html`](html/index.html). The
  pages follow TypeTopology's own, with its stylesheet, and show the code
  as TypeTopology writes it: universes as `(X : 𝓤)`, operators in infix
  form, pairs as `(a , b)`, and implicit arguments hidden. Each page
  holds the text that AnTT checked, and
  [`html/Agda.css`](html/Agda.css) says how to show it. A button on each
  page leads to the Agda module of TypeTopology that the page
  translates, and the name of each declaration, where it is defined,
  leads to its definition in TypeTopology's pages.
- [`translator/`](translator/) has the changes made to AnTT's translator
  `agda2antt` for this translation:
  [`README.md`](translator/README.md) names the version of AnTT used and
  says how to apply the changes,
  [`agda2antt-changes.patch`](translator/agda2antt-changes.patch) is
  the patch against that version, and
  [`CHANGES.md`](translator/CHANGES.md) describes each change.
- [`docs/`](docs/) tells how the translation was done:
  - [`changes-needed.md`](docs/changes-needed.md) lists in one place
    every change that was needed, to TypeTopology, to the translator and
    by hand;
  - [`highlights.md`](docs/highlights.md) lists the important steps;
  - [`difficulties-and-decisions.md`](docs/difficulties-and-decisions.md)
    gives the main difficulties and the decisions taken, and by whom;
  - [`how-it-was-done.md`](docs/how-it-was-done.md) is the account of
    the work, with its ups and downs;
  - [`log.md`](docs/log.md) is the dated log kept along the way, which
    ends with the mistakes made;
  - [`martin-on-corporate-ai.md`](docs/martin-on-corporate-ai.md)
    records, in Martin's own words, why he is not particularly fond of
    corporate AI.

The translation of a module includes everything that it uses, so
`source/` also has parts of `Integers`, `Rationals`, `Slice` and other
directories: exactly the definitions that the translated modules use,
and not those modules whole. The module `Agda.Builtin` holds the types that
TypeTopology binds to Agda's built-in notions (below).

## Where it stands

Translated from TypeTopology version 949fc5d5, from the modules of
`MLTT`, of `source/TypeTopology`, `source/Ordinals`, `source/Groups`,
`source/Factorial`, `source/Fin`, `source/Various`, `source/UF`,
`source/InjectiveTypes` and the ten directories that it rests on,
`source/DomainTheory` and `source/Locales`, listed in
[`translation/ROOTS`](translation/ROOTS). The first two were complete on
2026-12-20. Those from `source/Ordinals` to `source/InjectiveTypes` were
added on 2026-12-21, complete but for 64 declarations of
`source/Various` and 6 of `source/Lifting`, and `source/DomainTheory`
and `source/Locales` were added complete on 2026-12-22.

| | declared | admitted | refused | holes | blocked |
|---|---|---|---|---|---|
| the [MLTT modules](source/MLTT/) | 514 | 514 | 0 | 0 | 0 |
| the modules of [`source/TypeTopology`](source/TypeTopology/) | 4,384 | 4,384 | 0 | 0 | 0 |
| the modules of [`source/Ordinals`](source/Ordinals/) | 6,251 | 6,251 | 0 | 0 | 0 |
| the modules of [`source/Groups`](source/Groups/) | 1,639 | 1,639 | 0 | 0 | 0 |
| the modules of [`source/Factorial`](source/Factorial/) | 171 | 171 | 0 | 0 | 0 |
| the modules of [`source/Fin`](source/Fin/) | 502 | 502 | 0 | 0 | 0 |
| the modules of [`source/Various`](source/Various/) | 1,369 | 1,305 | 7 | 1 | 56 |
| the modules of [`source/UF`](source/UF/) | 4,823 | 4,822 | 0 | 1 | 0 |
| the modules of [`source/InjectiveTypes`](source/InjectiveTypes/) | 1,917 | 1,917 | 0 | 0 | 0 |
| the modules of [`source/Notation`](source/Notation/) | 105 | 105 | 0 | 0 | 0 |
| the modules of [`source/Naturals`](source/Naturals/) | 760 | 760 | 0 | 0 | 0 |
| the modules of [`source/NotionsOfDecidability`](source/NotionsOfDecidability/) | 793 | 793 | 0 | 0 | 0 |
| the modules of [`source/W`](source/W/) | 156 | 156 | 0 | 0 | 0 |
| the modules of [`source/Quotient`](source/Quotient/) | 340 | 340 | 0 | 0 | 0 |
| the modules of [`source/Apartness`](source/Apartness/) | 216 | 216 | 0 | 0 | 0 |
| the modules of [`source/CoNaturals`](source/CoNaturals/) | 405 | 405 | 0 | 0 | 0 |
| the modules of [`source/Lifting`](source/Lifting/) | 786 | 780 | 4 | 0 | 2 |
| the modules of [`source/Taboos`](source/Taboos/) | 492 | 492 | 0 | 0 | 0 |
| the modules of [`source/MGS`](source/MGS/) | 2,238 | 2,238 | 0 | 0 | 0 |
| the modules of [`source/DomainTheory`](source/DomainTheory/) | 4,991 | 4,991 | 0 | 0 | 0 |
| the modules of [`source/Locales`](source/Locales/) | 6,697 | 6,697 | 0 | 0 | 0 |
| what they use from elsewhere | 2,655 | 2,655 | 0 | 0 | 0 |
| the [built-in types](source/Agda/) | 5 | 5 | 0 | 0 | 0 |
| all | 42,209 | 42,138 | 11 | 2 | 58 |

[`source/`](source/) holds the 42,138 declarations that AnTT admits, in
1,259 modules. The 71 others belong to two parts of `source/Various`,
one of `source/Lifting` and one record of `source/UF`:

- the section on formulas of `Various.RootsOfBooleanFunctions`, 61
  declarations. Its data type `E` is nested: the constructor `𝕗` takes a
  vector of formulas, where AnTT asks a constructor to mention the type
  directly. The rest of the module is translated, including the theorem
  that `ε` gives the infimum of the roots;
- `global-invariance-under-≃-false` of `Various.LawvereFPT`, with its
  two where-functions. Its hypothesis takes an argument that is itself a
  function of universes, for which AnTT, whose levels are quantified at
  the head of a signature, has no type;
- the open questions of `Lifting.AnAlgebraWhichIsNotAlwaysFree-blackboard`,
  6 declarations. `Question₀` and its two variations are types with a
  conclusion in `𝓤ω`, that a certain algebra is free, and `Question₁` is
  a type with this as its hypothesis. The other two are `of-course` and
  `positive-answer-to-Question₁`, whose types use these names. The
  theorem behind the positive answer,
  `stronger-consequence-of-Ω∀-being-freely-generated`, is translated;
- the record `propositional-truncations-exist` of `UF.PropTrunc`, which
  lives in `𝓤ω` and has entered the translation with
  `source/DomainTheory` and `source/Locales`. It is rendered by two
  records over levels, as described below, and these are admitted, so
  every use of propositional truncation in the library is translated.

A declaration is refused when AnTT rejects it, it has a hole where the
translator found nothing to write, and it is blocked when it uses a
declaration that is refused or has a hole. The declarations counted are
those of the translation, so they include the helpers of the hand
repairs below and leave out the where-helpers that those repairs
replace.
The modules of `source/TypeTopology` count two declarations fewer than
on 2026-12-20, because the where-helpers `h'` and `i` of
`TypeTopology.GenericConvergentSequence2` now take both of their pairs
in one clause, and so need one helper each where they needed two. The
modules of `source/Ordinals` and `source/Groups` count one declaration
more each than on 2026-12-21, because `f-lemma` in
`Ordinals.WellOrderingPrinciple` and `empty-gives-equal-𝟘ⱽ` in
`Groups.GroupStructureGivesEM` now take a pair argument through a
helper on its two components.

Hypotheses and types in the universe `𝓤ω`, such as `FunExt` and
`propositional-truncations-exist`, are translated at the levels at which
they are used. AnTT quantifies levels only at the head of a signature, so
a hypothesis `fe : FunExt` becomes one argument for each pair of levels
that the definition uses it at, and the record
`propositional-truncations-exist` becomes two records over levels,
`propositional-truncations-exist₁ {𝓤}`, which holds `∥_∥`, `∥∥-is-prop`
and `∣_∣`, and `propositional-truncations-exist₂ {𝓤 𝓥}`, which holds
`∥∥-rec` and takes an instance of the first record as its parameter.
A name for such a record and a definition whose value is such a
record are translated in the same way: `Definition-2-16`, which names
`set-quotients-exist` in `TypeTopology.CompactTotallySeparatedTypesArticle`,
becomes `Definition-2-16₂ {𝓤 𝓥}` and `Definition-2-16₃ {𝓤 𝓥 𝓦}`, and
`set-quotients-from-set-replacement` becomes two definitions, which
build the fields of the two records over levels that render
`set-quotients-exist`. A record in `𝓤ω` with a field that is another
such record, as `Id-Sys` of `UF.IdentitySystems` has the field `sys :
Has-Id-Sys A a fam`, takes the fields of the inner record in its place:
`sys-ctr`, `sys-ind` and `sys-ind-β`. Each declaration in `𝓤ω` is rendered by its
family over levels in this way, and so does not appear under its own
name.

## Hand repairs

The files in [`translation/overrides`](translation/overrides/) are
declarations written by hand, each beginning with a comment that says
why. The translator puts each one where it would have written its own
declaration, after checking that it repeats the generated statement
exactly, so every repair proves the statement that TypeTopology proves.
The repairs follow Agda's own clauses, except the repairs of
`mult-commutativity` and of `backward-is-order-preserving'`, which give
proofs of their own.

- `remove-length` in `MLTT.List` recurses through its where-helper `h`,
  at the tail of its list. The translator passes that call to `h` as an
  argument abstracted over the list, which hides the structural
  recursion from AnTT, and the repair passes it fixed at the tail.
- `filter-member→`, `filter-member←` and `filter'-member←` in
  `MLTT.List` recurse through a where-helper that also calls itself. In
  the repairs the helper calls only itself, taking at the tail of the
  list the step that the function's own clauses take there. The results
  agree by computation at every list built from `[]` and `_∷_`, and at
  a list variable the helper waits for the list, where Agda's reduces
  to a call of the function.
- `nth-is-surjection` in the module `list-indexing` of
  `MLTT.List-Properties` recurses through its where-helper `†`, which
  matches on a membership proof and makes the recursive call through a
  where-helper `IH`. In the case `in-tail p` Agda binds the tail of the
  list afresh, so the translator cannot see that the call is made at
  the tail. In the repair the helper `nth-is-surjection-†` matches with
  the tail of its own arguments and takes the recursive call as an
  argument, which `nth-is-surjection` supplies at the tail. It replaces
  `†` and `IH`.
- `mult-commutativity` in `Naturals.Multiplication` calls itself in the
  case `(succ x , succ y)` at `(succ x , y)`, at `(y , x)` and at
  `(succ y , x)`. Agda accepts this by size-change termination, and
  AnTT accepts structural recursion, at which no single argument
  decreases here. The repair recurses on `y` alone, since `x * succ y`
  is `x + x * y` by definition, with a lemma `x + y * x ＝ succ y * x`
  proved by recursion on `x` from the laws of addition that Agda's
  where-helpers use. It replaces `γ`, `γ₁` and the steps `i` to `viii`.
  Everything that depends on multiplication being commutative, which
  includes the rationals, rests on this repair.
- `𝔻-sequence-unfolds` in `TypeTopology.SquashedCantor` recurses
  through its where-helper `II`, which binds the number afresh and makes
  the recursive call at its predecessor. The translator passes that
  call to `II` abstracted over the number, which hides the structural
  recursion from AnTT. In the repair `𝔻-sequence-unfolds` matches on
  the number, as `II` does, and uses the two clauses of `II` as two
  helpers, the second taking the recursive call as an argument.
- `id-is-vv-equiv` in `UF.Equiv` gives the second component of its pair
  as a pattern-matching λ that matches `refl` inside a pair, `λ (.y ,
  refl) → refl`. In the repair the match is made by a helper
  `id-is-vv-equiv-γ` defined by clauses, which takes the two components
  of the pair as arguments.

The folder also holds the repairs for `source/Ordinals`, in
`Ordinals.Exponentiation.DecreasingList`,
`Ordinals.Exponentiation.DecreasingListProperties-Concrete` and
`Ordinals.Exponentiation.Taboos`. Most of
them concern clauses that match `refl` inside a pair under the
constructors of the lexicographic order on lists, which the repairs
replace by transport along each identification. The lemmas
`forward-left-on-lists-preserves-decreasing-pr₂` and
`forward-right-on-lists-preserves-decreasing-pr₂` each take four files,
one for each of the functions into which the translator splits the
lemma: the first defines the lemma by recursion on the list as a helper,
and each of the four calls it with its exact generated statement.
`forward-is-order-preserving` recurses on the lexicographic order in a
helper on the lists, and helpers without recursion split the cases of
the heads, the one for a shared head taking the recursive result as an
argument. Agda accepts `backward-is-order-preserving'` by size-change
termination, its recursive calls shrinking one pair of lists in some
cases and the other pair in the rest, and the repair proves it from
three lemmas on lists, each by structural recursion, since the order
compares the lists alone.
In `Ordinals.Exponentiation.Taboos`, `f'-initial-seg` and
`g-initial-segment` show that two maps between small concrete ordinals
are initial segments, and Agda matches `refl` inside a pair in the case
of a point below the image. The repairs go by cases on the points, with
a lemma that nothing lies below the least element, and identify the
points by `to-×-＝`.

For `source/Groups` the folder holds five repairs. `＝-is-equivariant`
in `Groups.GroupActions` and `φ` in `Groups.Aut` are given by copattern
clauses with different patterns, a mix that the repairs write as one
record value, the first of them with helpers that match `refl` on the
carriers and on the structures. `twist-involute` in
`Groups.ModularGroup.Twist` calls itself at `η se` from the clauses at
`sr∙ se`, `sr²∙ se`, `r∙ se` and `r²∙ se`, which Agda accepts by
size-change termination, and the repair takes the clauses at `inl` into
a helper on `S-edge`, whose call at `se` is structural.
`h-respects-≈[FA]` in `EGroups.Free` matches `refl` inside the pairs
that relate two nonempty words, and the repair splits on the two signs
in a helper on the components. `M-centrality` in `Iterative.Multisets`
recurses through its where-helper `V`, which matches `refl` on `X ＝ Y`,
and the repair passes the recursive call to that helper at `φ x`, with
`X` and `φ` fixed.

For `source/UF` the folder holds six repairs, each of which makes a
match on `refl` in a helper. `to-＝-is-equiv` in the record module
`Has-Id-Sys` of `UF.IdentitySystems` and `to-＝ₛ-is-equiv` in
`UF.SemistrictIdentity` match `refl` in a copattern clause. `𝕋-fiber` in
`UF.Powerset-MultiUniverse` and the where-function `γ` of
`pair-fun-is-surjection` in `UF.PairFun` match `refl` inside pairs in
pattern-matching λs. In the where-function `γ` of
`Kuratowski-finite-subset-if-in-image-of-κ` in `UF.Powerset-Fin`, and in
the step `v` of the characterization of equality of type-valued
preorders in `UF.SIP-Examples`, the match solves an argument by terms
that come after it, and the helper takes these first.

For the directories under `source/InjectiveTypes` it holds two. `v` in the
module `type-valued-preorder` of `MGS.SIP` is the counterpart of the
repair of the same name for `UF.SIP-Examples`. `even-not-odd'` in
`Naturals.Parity` calls itself at `succ n` with its two arguments
exchanged, which Agda accepts by size-change termination, and the repair
writes that call out by Agda's own clauses, after which the recursion is
structural.

For `source/DomainTheory` and `source/Locales` it holds seven.
`ω-chains-increase` in `DomainTheory.Basics.Dcpo` recurses through its
where-function `I`, which matches `refl` on `n ＝ succ m`, and the
repair gives the case analysis to a helper that takes the recursive call
at `m` as an argument, so that the recursion is structural; `I` has a
file of its own, which calls the same helper. `β'-is-surjection` in
`DomainTheory.BasesAndContinuity.CompactBasis` matches `refl` inside a
pair, and the repair takes the pair apart by its projections and passes
the identification to `to-subtype-＝`. `r-cancels-s` in
`Locales.Sublocale.NucleusImage` gives a fixed point where a point of
another Σ-type with the same components is expected, and the repair
writes the pair of its projections. `↓⊑-criterion-converse` in
`DomainTheory.IdealCompletion.Retracts` uses two truncation hypotheses
that Agda leaves implicit, and the repair names them. `‡₂₁` in
`Locales.ScottLocale.ScottLocalesOfScottDomains` matches the membership
of an element in a list of one element in a pattern-matching λ, which
the repair writes as a function defined by clauses. In `‡` of
`Locales.PatchLocale.SmallPatchConstruction`, Agda states a step of a
chain of inequalities at the family `∅ 𝓦`, where the join that it
bounds is over a family built from `∅ 𝓦`, and the repair states the
step at that family. `characterization-of-distributive-lattice-＝` in
`Locales.SIP.DistributiveLatticeSIP` matches against `refl` a path whose
two ends Agda had already identified, which AnTT would accept only with
axiom K, and the repair gives those two helpers as constant functions,
which compute to `refl` at `refl` as the rest of the proof needs.

## The changes to TypeTopology before translating

Agda binds each built-in notion, such as `NATURAL` and `LIST`, once in a
session, and the reflection that `agda2antt` runs inside Agda needs them
bound to Agda's own types. TypeTopology binds them to its own `ℕ`,
`Bool`, `List`, `Maybe` and `ℤ`. So
[`builtins.patch`](translation/builtins.patch) makes those types Agda's,
imported under TypeTopology's names (`Nat` as `ℕ`, `suc` as `succ`,
`nothing` and `just` as `Nothing` and `Just`, `Int` as `ℤ` and `negsuc`
as `negsucc`), and removes the pragmas `NATPLUS` and `NATTIMES`, which
only speed up computation. The types are the same as TypeTopology's up
to the order in which `Bool` lists its constructors, and the patched
MLTT modules check with Agda 2.8.0.
[`SPELLINGS.tsv`](translation/SPELLINGS.tsv) then gives the translated
types TypeTopology's names back.

`SPELLINGS.tsv` also writes the module `Fin.Type` as `Fin.Type'`,
because `Type` is a reserved word of AnTT, and the negation `¬` of
`MGS.MLTT` as the operator `¬◌`. AnTT's built-in module `Prim` declares
negation as that operator, and reads a plain `¬` as a part of it. Both
mean `X → 𝟘`, so the one of `MGS.MLTT` takes the place of `Prim`'s in
the modules that use it.

The codes for ordinals of
`Ordinals.InductiveRecursiveCodesInterpretations` are defined by
induction-recursion, `E` together with `Δ : E → Ordᵀ`. AnTT has indexed
families, and [`ir-codes.patch`](translation/ir-codes.patch) defines the
codes as one, `E' : Ordᵀ → 𝓤₁ ̇`, whose index is the value of `Δ`, with
`E = Σ E'` and `Δ = pr₁`, and pattern synonyms for the old constructors,
so that the rest of the module reads as before. The codes then live in
`𝓤₁` rather than `𝓤₀`, and this needs two more changes: one level in
`⌜Σ⌝-＝`, and `Definition-7-1 : 𝓤₁ ̇` in
`TypeTopology.CompactTotallySeparatedTypesArticle` and in its extended
abstract. The patched modules check with Agda 2.8.0.

`Shulman's-Splitting-Construction` of `UF.Size` is a statement in `𝓤ω`
that itself has the hypothesis `Fun-Ext` in `𝓤ω`. Rendering it by its
instances at fixed levels, as above, would drop that hypothesis and so
change the definition. [`splitting.patch`](translation/splitting.patch)
states it without the hypothesis, and writes `ssc ρ` for `ssc fe ρ`
where `retracts-of-small-types-are-small` uses it. Every theorem that
assumes the construction assumes `Fun-Ext` as well, so each keeps its
strength. The patched modules check with Agda 2.8.0.

## Recursion and induction-recursion

AnTT's kernel knows no recursion other than the eliminators of data
types, and AnTT has indexed inductive families and no
induction-recursion. So the translation tests two things that
TypeTopology relies on Agda for: that its recursions reduce to
eliminators, and that its definition by induction-recursion reduces to
an indexed family.

AnTT admits a recursive call when it passes a proper part of a pattern
of the clause, which is structural recursion. Agda also admits recursion
by size-change termination. Each recursion of this kind in the
translated modules was rewritten as structural recursion by hand, under
[Hand repairs](#hand-repairs) above: `mult-commutativity` in
`Naturals.Multiplication`, `twist-involute` in
`Groups.ModularGroup.Twist`, `backward-is-order-preserving'` in
`Ordinals.Exponentiation.DecreasingListProperties-Concrete` and
`even-not-odd'` in `Naturals.Parity`. The first and the third needed
proofs of their own. The other two follow Agda's clauses, the one
through a helper whose call is structural, the other by writing out its
call at exchanged arguments with Agda's own clauses. Each repair proves
exactly the statement that TypeTopology proves. AnTT's elaborator turns
each structural recursion into eliminators, and its kernel checks the
result. So each recursion of the translated modules has been reduced to
eliminators and checked in that form, one case at a time, rather than by
a general theorem about TypeTopology.

The one definition by induction-recursion in the translated modules is
that of the codes for ordinals in
`Ordinals.InductiveRecursiveCodesInterpretations`, the type `E` together
with `Δ : E → Ordᵀ`. AnTT has indexed families, and with Martin's
agreement [`ir-codes.patch`](translation/ir-codes.patch) defines the
codes as the family `E' : Ordᵀ → 𝓤₁ ̇` indexed by the value of `Δ`, with
`E = Σ E'` and `Δ = pr₁`, as described above. Everything that this
module and the two article modules of `source/TypeTopology` build on the
codes is admitted by AnTT with this definition. Its one cost is a
universe: the codes live in `𝓤₁` rather than `𝓤₀`, since their index
`Ordᵀ` does. So this use of induction-recursion is justified by its
reduction to an indexed family, and the translation shows exactly where
that reduction raises a universe level.

The data type `E` of formulas of `Various.RootsOfBooleanFunctions` is an
inductive type that is nested rather than inductive-recursive: its
constructor `𝕗` takes a vector of formulas, and AnTT asks a constructor
to mention the type being defined directly. It is left out for now, as
said in [Where it stands](#where-it-stands).

The stage now under way, the remaining modules of TypeTopology, brings
three more recursions by size-change termination, each rewritten in the
same way: `ℤeven-or-odd` in `Integers.Parity`, and `Lemma[cons-＝⟦⟧-≤]`
in `C-Spaces.Preliminaries.Sequence` and in
`ContinuityAxiom.Preliminaries`. It also brings two more nested data
types, `Hydra` in `gist.Hydra` and `𝕊` in `Iterative.Multisets-HFLO`.

An admitted declaration has thus been checked by a second proof
assistant, independently of Agda, and each place where its text departs
from Agda's is listed in
[`docs/changes-needed.md`](docs/changes-needed.md).

## Tools

The translator is `agda2antt`, built from AnTT at the version that
[`translator/README.md`](translator/README.md) names with the patch in
[`translator/`](translator/) applied, and the checker is AnTT's `antt`
at that version. Agda is version 2.8.0, the one that AnTT's
documentation names.

Agda 2.9.0 runs the translator as well. It type-checks the modules
translated here together with those of UF in 70 seconds where 2.8.0
takes 157, and in 34 with its option `-j8`. The translation made with it
was compared with this one for all the modules in
[`translation/ROOTS`](translation/ROOTS) but
`TypeTopology.CompactTotallySeparatedTypesArticle`, and has the same
declarations except for 16 coercion instances, such as
`canonical-map-Ordinalᵀ-Ordinal`, which 2.9.0 unfolds where they are
used. The library is made with 2.8.0, which keeps them by name.

To check the library:

    antt check source

and to check it again on x86-64 Linux, where AnTT vouches for its
verdicts, also with AnTT's proved kernel:

    translation/check-linux.sh

## Shortcomings, and what is not done yet

Measured against the three questions of [Martin's post of 22 December
2026](https://mathstodon.xyz/@MartinEscardo/117830408376356757), whether
his recursions reduce to the eliminators of Martin-Löf type theory,
whether his inductive-recursive definitions match the academic
literature, and whether a proof assistant used as a blackboard can be
trusted, the translation leaves the following open.

The eliminators are those of AnTT's type theory, a predicative Cartesian
cubical type theory, rather than of Martin-Löf type theory itself. The
translated text uses no cubical primitive and declares no axiom: it is
written with Π types, records, indexed inductive families and universes
alone, and univalence, function extensionality and propositional
truncations stay hypotheses, as in TypeTopology. AnTT's definitional
equality has rules of its own, however, such as η for records and the
equality of any two elements of a data type with no constructor, and
nothing here checks that no proof relies on them. In the build used,
AnTT's kernel trusts its own derivation of eliminators from a data
type's declaration, as its soundness ledger says (I3).

The reduction to eliminators is shown for the modules translated so far,
one recursion at a time, and the recursions by size-change termination
were rewritten by hand.

AnTT has no induction-recursion, and so the translation says nothing
about how Agda's induction-recursion compares with the academic
literature. It shows only that the one definition by induction-recursion
used here, the codes for ordinals, can be replaced by an indexed family,
at the cost of a universe level, by a change to TypeTopology decided by
Martin. AnTT has no nested data types either, and the nested types of
TypeTopology are left out.

As for trust, the library was checked with `antt check`, which uses
AnTT's main kernel, on macOS. AnTT's documentation vouches for its
verdicts on x86-64 Linux alone, says that on macOS AnTT is untested and
lacks the proved kernel, and calls both of its kernels only days old.
The library has yet to be checked again on Linux, and with the proved
kernel through `antt-core`, whose soundness theorem is not published.
[`translation/check-linux.sh`](translation/check-linux.sh) does both,
and has yet to be run.

The translator is not verified, and can change which statement is
proved. A hand repair is checked to state exactly what the generated
declaration states, but the generated statement's agreement with
TypeTopology's rests on the translator. Statements in `𝓤ω` are rendered
as families of statements at levels, and hypotheses in `𝓤ω` by their
instances, so these differ in form from TypeTopology's, and three
patches change TypeTopology before it is translated. The changes to the
translator, the hand repairs and these documents were written by Claude,
Anthropic's AI model, at Martin's request, with the decisions recorded
in
[`docs/difficulties-and-decisions.md`](docs/difficulties-and-decisions.md).
The pages in [`html/`](html/) link each declaration to its definition in
TypeTopology's pages, for comparison by eye. Where TypeTopology names no
anchor, as for a where-function, the link uses the place of the
definition in TypeTopology's version 949fc5d5, which later versions may
move.

Not done yet:

- the remaining modules of TypeTopology outside `deprecated`, now in
  progress, of which AnTT admits 19,782 of 21,835 declarations so far,
  the monads and the games built on them being most of the rest;
- the modules of `deprecated`, last of all;
- the 71 declarations left out of the directories above, among them the
  formulas `E` of `Various.RootsOfBooleanFunctions`, and the nested
  types `Hydra` and `𝕊` of the remaining modules;
- a check of the whole library on x86-64 Linux and by the proved kernel,
  by [`translation/check-linux.sh`](translation/check-linux.sh) on a Linux
  machine, or by its workflow on GitHub once the repository is public.
