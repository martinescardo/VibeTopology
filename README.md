# VibeTopology

Anthropic takes full responsibility for all mistakes.

This repository, VibeTopology, is an experimental automatic translation
of [TypeTopology](https://github.com/martinescardo/TypeTopology) from
[Agda](https://agda.readthedocs.io/) to
[AnTT](https://github.com/anthropics/rattle/tree/main/antt). The
experiment is completed, and we don't intend to carry out further work
here.

**TypeTopology was created by people, for people.** [Martin
Escardo](https://www.cs.bham.ac.uk/~mhe/) started it around 2010, and
its contributors have written it with him ever since, as a blackboard
for new mathematics and, in its own words, "to explain mathematics to
people, not only to computers".

The definitions, the theorems, the proofs and the ideas behind them are
all theirs. The people who made it are listed in [TypeTopology's
README](https://github.com/martinescardo/TypeTopology/blob/master/README.md#current-typetopology-contributors-in-alphabetical-order-of-first-name)
and in
[`TT-AUTHORS.md`](https://github.com/martinescardo/TypeTopology/blob/master/TT-AUTHORS.md),
and [TypeTopology](https://github.com/martinescardo/TypeTopology) itself
is the place to read, learn from and cite this mathematics.

VibeTopology is a mechanical translation of their work into the proof
assistant [AnTT](https://github.com/anthropics/rattle/tree/main/antt),
made at Martin's request by [Claude](https://www.anthropic.com/claude),
[Anthropic](https://www.anthropic.com)'s AI model, with the
translator [`agda2antt`](translator/), and checked by AnTT. It restates
TypeTopology so that a second checker can read it, and every page of it
leads back to the original. [`Recursion.md`](Recursion.md) tells how
each of TypeTopology's recursions was reduced to the eliminators that
AnTT checks.

## An experiment, completed

VibeTopology is an experiment. It asks whether an AI model, prompted by
a mathematician, can carry a large library of mathematics from one proof
assistant to another, with every declaration checked again at the other
end.

The experiment is completed. Between 19 and 23 December 2026, every
module that TypeTopology's
[`index.lagda`](https://github.com/martinescardo/TypeTopology/blob/949fc5d5/source/index.lagda)
gathers was translated. The translation has 59,270 declarations, more
than TypeTopology itself, since it adds copies of declarations at
levels, parts of records, where-functions as declarations of their own
and the helpers of hand repairs. AnTT admits 59,213 of them. The other
57 are left out: 47 need features that AnTT lacks, above all records
above every universe, 8 in `minimax` need such a feature and a mutual
recursion that the translator leaves as holes, and 2 are copies that the
translator gets wrong and that nothing uses. The library stays as the
experiment left it, a translation of TypeTopology at version
[949fc5d5](https://github.com/martinescardo/TypeTopology/tree/949fc5d5),
and [`translation/regen.sh`](translation/regen.sh) makes it again for
anyone who wishes to repeat the experiment on a later version. GitHub
keeps the repository archived, as a read-only record of the experiment.

## Who wrote this

The creator of this repository didn't create any section themselves.
Everything was prompted. With a **lot** of prompts.
[`Human-declaration.md`](Human-declaration.md) says so formally, and
[`Prompts.md`](Prompts.md) reconstructs the prompts themselves. A few
sentences, such as the first ones of this README, are Martin's own
words, taken from his prompts.

## In a hurry?

- **What it is.** An experiment, now completed: TypeTopology translated
  from Agda into AnTT by a machine, and checked again by AnTT,
  declaration by declaration.
- **How much.** Every module of TypeTopology's safe part. The
  translation has 59,270 declarations, of which AnTT admits 59,213, and
  [What is in it](#what-is-in-it) has the table and the reasons for the
  57 left out.
- **Where to look.** [`html/index.html`](html/index.html), with every
  name linked to its definition here and to its original in
  TypeTopology's pages.
- **What it tells us.** Every recursion in it reduces to the eliminators
  of AnTT's data types, and the one inductive-recursive definition to an
  indexed family, one universe up. [What the translation tells
  us](#what-the-translation-tells-us) has the short answers, and
  [`Recursion.md`](Recursion.md) the whole story.
- **Spotted a difference?** Beside the differences made by design, which
  [`docs/changes-needed.md`](docs/changes-needed.md) lists, a statement
  here that differs from TypeTopology's is a fault of the translation,
  and TypeTopology's statement is the one to trust. Questions about the
  mathematics itself belong to
  [TypeTopology](https://github.com/martinescardo/TypeTopology).

## Contents

- [A short tour](#a-short-tour)
- [What is in it](#what-is-in-it)
- [How it was made](#how-it-was-made)
- [Where the translation needed a
  hand](#where-the-translation-needed-a-hand)
- [What the translation tells us](#what-the-translation-tells-us)
- [Checking it yourself](#checking-it-yourself)
- [What the experiment leaves open](#what-the-experiment-leaves-open)
- [A map of the repository](#a-map-of-the-repository)

## A short tour

The friendliest way in is the html. After cloning the repository, open
[`html/index.html`](html/index.html) in a browser and pick a module, say
[`MLTT.Id`](html/MLTT.Id.html).

The pages look like TypeTopology's own, with its stylesheet, and show the
code the way TypeTopology writes it: universes as `(X : 𝓤)`, operators in
infix form, pairs as `(a , b)`, and implicit arguments out of sight.
Every name is a link to its definition, so you can wander as far as
curiosity takes you.

Two kinds of links lead home:

- **The button in the corner** of each page opens the TypeTopology module
  that the page translates.
- **The name of each declaration**, where it is defined, opens its
  definition in [TypeTopology's own
  pages](https://www.cs.bham.ac.uk/~mhe/TypeTopology/).

So any line of the translation can be set beside the line of Agda it came
from.

The AnTT text itself is in [`source/`](source/), one file per module,
with TypeTopology's module names. [`MLTT.Id`](html/MLTT.Id.html) is
[`source/MLTT/Id.antt`](source/MLTT/Id.antt), and another AnTT file uses
it as `from VibeTopology.MLTT.Id use ap`.

## What is in it

The library holds 59,213 declarations, all admitted by AnTT, in 1,835
modules. They translate every module of TypeTopology that
[`index.lagda`](https://github.com/martinescardo/TypeTopology/blob/949fc5d5/source/index.lagda)
gathers, the MLTT modules and the
[`deprecated`](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/deprecated)
ones included: 59,270 declarations, of which 57 are left out. These are
declarations of the translation, which outnumber TypeTopology's: a
declaration over levels may become several copies, a record above every
universe several records, a where-function a declaration of its own, and
the hand repairs add helpers.

<details>
<summary>The library by directory of TypeTopology</summary>

A record module, or a module applied with parameters, inside a
TypeTopology module is an AnTT module of its own, so the modules here
outnumber TypeTopology's. [`residue/SUMMARY.md`](residue/SUMMARY.md)
gives the same counts module by module.

| directory | modules | declarations | admitted |
|---|---:|---:|---:|
| [`Agda`](source/Agda/) | 5 | 5 | 5 |
| [`AlgebraicStructuresForcingSethood`](source/AlgebraicStructuresForcingSethood/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/AlgebraicStructuresForcingSethood)) | 17 | 276 | 276 |
| [`Apartness`](source/Apartness/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Apartness)) | 7 | 216 | 216 |
| [`BinarySystems`](source/BinarySystems/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/BinarySystems)) | 3 | 388 | 388 |
| [`C-Spaces`](source/C-Spaces/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/C-Spaces)) | 37 | 1,295 | 1,295 |
| [`CantorSchroederBernstein`](source/CantorSchroederBernstein/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/CantorSchroederBernstein)) | 7 | 346 | 346 |
| [`Cardinals`](source/Cardinals/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Cardinals)) | 3 | 40 | 40 |
| [`Categories`](source/Categories/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Categories)) | 30 | 360 | 360 |
| [`CoNaturals`](source/CoNaturals/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/CoNaturals)) | 7 | 405 | 405 |
| [`ContinuityAxiom`](source/ContinuityAxiom/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/ContinuityAxiom)) | 5 | 214 | 214 |
| [`Coslice`](source/Coslice/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Coslice)) | 2 | 31 | 31 |
| [`CrossedModules`](source/CrossedModules/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/CrossedModules)) | 2 | 21 | 21 |
| [`DedekindReals`](source/DedekindReals/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/DedekindReals)) | 6 | 572 | 572 |
| [`deprecated`](source/deprecated/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/deprecated)) | 55 | 686 | 676 |
| [`DiscreteGraphicMonoids`](source/DiscreteGraphicMonoids/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/DiscreteGraphicMonoids)) | 9 | 227 | 227 |
| [`DomainTheory`](source/DomainTheory/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/DomainTheory)) | 120 | 4,991 | 4,991 |
| [`Dominance`](source/Dominance/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Dominance)) | 4 | 84 | 84 |
| [`Duploids`](source/Duploids/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Duploids)) | 38 | 403 | 403 |
| [`Dyadics`](source/Dyadics/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Dyadics)) | 5 | 334 | 334 |
| [`DyadicsInductive`](source/DyadicsInductive/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/DyadicsInductive)) | 3 | 57 | 57 |
| [`EffectfulForcing`](source/EffectfulForcing/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/EffectfulForcing)) | 27 | 1,077 | 1,077 |
| [`EGroups`](source/EGroups/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/EGroups)) | 12 | 298 | 298 |
| [`Factorial`](source/Factorial/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Factorial)) | 5 | 171 | 171 |
| [`Field`](source/Field/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Field)) | 2 | 28 | 28 |
| [`Fin`](source/Fin/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Fin)) | 19 | 502 | 502 |
| [`Games`](source/Games/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Games)) | 44 | 1,992 | 1,992 |
| [`gist`](source/gist/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/gist)) | 27 | 795 | 795 |
| [`Groups`](source/Groups/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Groups)) | 36 | 1,961 | 1,959 |
| [`Higgs`](source/Higgs/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Higgs)) | 7 | 223 | 223 |
| [`InductiveBars`](source/InductiveBars/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/InductiveBars)) | 9 | 230 | 230 |
| [`InfinitePigeon`](source/InfinitePigeon/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/InfinitePigeon)) | 14 | 156 | 156 |
| [`InjectiveTypes`](source/InjectiveTypes/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/InjectiveTypes)) | 36 | 1,917 | 1,917 |
| [`Integers`](source/Integers/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Integers)) | 10 | 728 | 728 |
| [`Iterative`](source/Iterative/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Iterative)) | 10 | 649 | 649 |
| [`Lifting`](source/Lifting/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Lifting)) | 30 | 786 | 780 |
| [`Locales`](source/Locales/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Locales)) | 221 | 6,697 | 6,697 |
| [`MetricSpaces`](source/MetricSpaces/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/MetricSpaces)) | 4 | 339 | 339 |
| [`MGS`](source/MGS/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/MGS)) | 66 | 2,246 | 2,246 |
| [`MLTT`](source/MLTT/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/MLTT)) | 32 | 516 | 516 |
| [`Modal`](source/Modal/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Modal)) | 5 | 107 | 107 |
| [`MonadOnTypes`](source/MonadOnTypes/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/MonadOnTypes)) | 20 | 879 | 861 |
| [`Naturals`](source/Naturals/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Naturals)) | 17 | 760 | 760 |
| [`Notation`](source/Notation/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Notation)) | 6 | 105 | 105 |
| [`NotionsOfDecidability`](source/NotionsOfDecidability/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/NotionsOfDecidability)) | 12 | 793 | 793 |
| [`OrderedTypes`](source/OrderedTypes/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/OrderedTypes)) | 50 | 1,186 | 1,180 |
| [`Ordinals`](source/Ordinals/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Ordinals)) | 146 | 6,251 | 6,251 |
| [`PathSequences`](source/PathSequences/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/PathSequences)) | 8 | 121 | 121 |
| [`PCF`](source/PCF/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/PCF)) | 15 | 443 | 443 |
| [`Quotient`](source/Quotient/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Quotient)) | 13 | 540 | 538 |
| [`Rationals`](source/Rationals/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Rationals)) | 13 | 1,277 | 1,277 |
| [`ReflexiveGraphs`](source/ReflexiveGraphs/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/ReflexiveGraphs)) | 11 | 287 | 287 |
| [`Relations`](source/Relations/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Relations)) | 3 | 68 | 68 |
| [`RelativeMonadOnStructuredTypes`](source/RelativeMonadOnStructuredTypes/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/RelativeMonadOnStructuredTypes)) | 11 | 340 | 331 |
| [`Slice`](source/Slice/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Slice)) | 6 | 122 | 122 |
| [`SyntheticHomotopyTheory`](source/SyntheticHomotopyTheory/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/SyntheticHomotopyTheory)) | 9 | 386 | 386 |
| [`Taboos`](source/Taboos/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Taboos)) | 13 | 492 | 492 |
| [`TWA`](source/TWA/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/TWA)) | 50 | 1,885 | 1,885 |
| [`TypeTopology`](source/TypeTopology/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/TypeTopology)) | 76 | 4,384 | 4,384 |
| [`UF`](source/UF/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/UF)) | 161 | 5,011 | 5,010 |
| [`Various`](source/Various/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/Various)) | 30 | 1,384 | 1,381 |
| [`W`](source/W/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/W)) | 5 | 156 | 156 |
| [`WildCategories`](source/WildCategories/) ([TypeTopology](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/WildCategories)) | 6 | 31 | 31 |
| all | 1,662 | 59,270 | 59,213 |

</details>

The 57 declarations left out are these, each group with its reason:

- **38 declarations** that are records stated above every universe,
  or that still take such a record whole: `𝟙-Σ-structure` of
  [`RelativeMonadOnStructuredTypes.OneSigmaStructure`](html/RelativeMonadOnStructuredTypes.OneSigmaStructure.html),
  the forms of `Monad` in
  [`MonadOnTypes.Definition`](html/MonadOnTypes.Definition.html), two
  forms of `general-set-quotients-exist` in
  [`Quotient.Type'`](html/Quotient.Type'.html), and
  `propositional-truncations-exist` of
  [`UF.PropTrunc`](html/UF.PropTrunc.html) itself. Their records over
  levels take their place wherever those are enough, which is almost
  everywhere.
- **8 declarations** of `deprecated.alpha-beta.minimax`, which rest on
  the algebras of a monad stated above every universe, where two
  selection functions call each other in a way that the translator
  leaves as holes, and a level stands where a value is expected.
- **6 open questions** of
  [`Lifting.AnAlgebraWhichIsNotAlwaysFree-blackboard`](html/Lifting.AnAlgebraWhichIsNotAlwaysFree-blackboard.html),
  stated above every universe.
- **3 declarations** of
  [`Various.LawvereFPT`](html/Various.LawvereFPT.html), whose
  hypothesis quantifies over families that take a universe as an
  argument, which AnTT has no type for.
- **2 copies** of `Definition-2-4` of
  [`Groups.MoreGroupsArticle`](html/Groups.MoreGroupsArticle.html) at
  functions on levels with a free part, which the translator makes only
  to complete a family and which no declaration uses.

The three nested data types, `𝕊` of
[`Iterative.Multisets-HFLO`](html/Iterative.Multisets-HFLO.html),
`Hydra` of [`gist.Hydra`](html/gist.Hydra.html) and the formulas `E`
of
[`Various.RootsOfBooleanFunctions`](html/Various.RootsOfBooleanFunctions.html),
are translated by hand repairs that declare each type together with a
copy of its collection, as AnTT's documentation advises.

## How it was made

Agda type-checks TypeTopology, at version
[949fc5d5](https://github.com/martinescardo/TypeTopology/tree/949fc5d5).
Then `agda2antt`, running inside Agda, reads the elaborated form of each
module, the one in which every implicit argument and every level has been
worked out, and writes it out as AnTT. AnTT checks every declaration.
What it admits goes into [`source/`](source/), and what it refuses is
listed, with AnTT's reason, in [`residue/`](residue/).

`agda2antt` came with AnTT knowing a good deal of Agda, and learned a
good deal more of TypeTopology along the way. Here is its most
interesting lesson. TypeTopology has hypotheses that live above every
universe, such as function extensionality `FunExt` and the existence of
propositional truncations `propositional-truncations-exist`, and AnTT
keeps all its types inside universes. So the translator renders each of
them by its instances at the levels where it is used:

- `fe : FunExt` becomes one argument for each pair of levels at which a
  definition uses it;
- the record `propositional-truncations-exist` becomes two records over
  levels, `propositional-truncations-exist₁ {𝓤}`, holding `∥_∥`,
  `∥∥-is-prop` and `∣_∣`, and `propositional-truncations-exist₂ {𝓤 𝓥}`,
  holding `∥∥-rec`.

This and the other changes to the translator, twelve new passes among
them, are described one by one in
[`translator/CHANGES.md`](translator/CHANGES.md), and
[`translator/`](translator/) has them as a patch against the version of
AnTT used.

For the story behind it all:

- [`docs/how-it-was-done.md`](docs/how-it-was-done.md), the story of the
  work, with its ups and downs;
- [`docs/highlights.md`](docs/highlights.md), the milestones;
- [`docs/difficulties-and-decisions.md`](docs/difficulties-and-decisions.md),
  the main difficulties and who decided what;
- [`docs/log.md`](docs/log.md), the day-by-day record, ending with the
  mistakes made;
- [`docs/martin-on-corporate-ai.md`](docs/martin-on-corporate-ai.md),
  Martin's own view of corporate AI, in his words.

## Where the translation needed a hand

Most of TypeTopology went through the translator untouched. We first
recall the three changes made to TypeTopology before translating, then
the names that the translation spells differently, and we close with the
hand repairs. All of them are gathered in one place in
[`docs/changes-needed.md`](docs/changes-needed.md).

### Changes to TypeTopology before translating

The three patches below change 12 modules of TypeTopology, and
[`docs/typetopology-changes.diff`](docs/typetopology-changes.diff)
gathers them in one diff against version
[949fc5d5](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/).

- **The built-in types**, [`builtins.patch`](translation/builtins.patch).
  Agda binds each built-in notion, such as natural numbers and lists,
  once in a session, and the translator needs them bound to Agda's own
  types. So TypeTopology's `ℕ`, `Bool`, `List`, `Maybe` and `ℤ` become
  Agda's own, imported under TypeTopology's names. They agree with
  TypeTopology's up to the order of the constructors of `Bool`.
- **The codes for ordinals**,
  [`ir-codes.patch`](translation/ir-codes.patch). The codes of
  [`Ordinals.InductiveRecursiveCodesInterpretations`](html/Ordinals.InductiveRecursiveCodesInterpretations.html)
  are defined by induction-recursion, and the patch defines them as an
  indexed family instead, as the [section on
  induction-recursion](#induction-recursion) explains. Decided by
  Martin.
- **Shulman's splitting construction**,
  [`splitting.patch`](translation/splitting.patch).
  [`Shulman's-Splitting-Construction`](html/UF.Size.html#42140) of [`UF.Size`](html/UF.Size.html)
  is a statement above every universe with a hypothesis above every
  universe, `Fun-Ext`. The patch states it without that hypothesis, which
  every theorem that uses the construction assumes anyway. Decided by
  Martin.

### Names

[`SPELLINGS.tsv`](translation/SPELLINGS.tsv) gives the built-in types
TypeTopology's names back. It also spells the module `Fin.Type` as
[`Fin.Type'`](html/Fin.Type'.html), since `Type` is a reserved word of
AnTT, and writes the negation `¬` of [`MGS.MLTT`](html/MGS.MLTT.html) as
the operator [`¬◌`](html/MGS.MLTT.html#5102) that AnTT's own library declares. Beyond that, the
translator writes `◌` for the places of an operator where Agda writes
`_`, so `_∘_` is [`◌∘◌`](html/MGS.MLTT.html#2875).

### Hand repairs

AnTT is a careful reader. It accepts a recursive call only when it can
see the argument getting smaller, while Agda is also happy to see a
whole set of calls shrink together. And AnTT likes its pattern matching
out in the open, in clauses, rather than tucked inside a pair or a λ.

So some declarations were written by hand, in the 123 files of
[`translation/overrides`](translation/overrides/), each with a comment
saying why. The translator checks that each repeats the statement that
it generates, so each repair proves what TypeTopology proves. The three
nested data types are the exception: they are declared differently, as
the last kind below says, and the statements about them are about these
new declarations. The repairs come in a few kinds:

- **Recursion through a where-function, made structural.**
  `remove-length` of [`MLTT.List`](html/MLTT.List.html) recurses through
  its helper `h`, and the repair passes `h` the recursive call at the
  tail of the list, where AnTT can see it. Most repairs in the remaining
  modules, such as those of
  [`EffectfulForcing.Internal.Correctness`](html/EffectfulForcing.Internal.Correctness.html),
  are of this kind.
- **Recursion by size-change termination, made structural.**
  [`mult-commutativity`](html/Naturals.Multiplication.html#3453) of
  [`Naturals.Multiplication`](html/Naturals.Multiplication.html) calls
  itself at three smaller pairs, none of whose components shrinks on its
  own, and the repair recurses on one argument with the help of a small
  lemma.
- **`refl` inside a pair, moved into a helper.** A match on `refl` inside
  a pair, or in a pattern-matching λ, goes to a helper defined by
  clauses, as for [`id-is-vv-equiv`](html/UF.Equiv.html#125384) of [`UF.Equiv`](html/UF.Equiv.html).
- **Copatterns, as one record value.** Copattern clauses with different
  patterns become one record value, as for [`φ`](html/Groups.Aut.html#3801) of
  [`Groups.Aut`](html/Groups.Aut.html).
- **Nested data types, declared with a copy of their collection.** `𝕊`
  of [`Iterative.Multisets-HFLO`](html/Iterative.Multisets-HFLO.html),
  `Hydra` of [`gist.Hydra`](html/gist.Hydra.html) and `E` of
  [`Various.RootsOfBooleanFunctions`](html/Various.RootsOfBooleanFunctions.html)
  each take a list or a vector of themselves, which AnTT refuses. Each
  is declared in one mutual block with a copy of its list or vector
  type, and its original constructor, `[_]`, `Node` or `𝕗`, becomes a
  function that converts the list or vector into the copy. The functions
  and proofs that match on these constructors are written again over the
  copy.

Each repair is described in
[`docs/hand-repairs.md`](docs/hand-repairs.md).

## What the translation tells us

Martin's [post of 22 December
2026](https://mathstodon.xyz/@MartinEscardo/117830408376356757) asked
three questions of a translation like this one: whether TypeTopology's
recursions reduce to the eliminators of [Martin-Löf type
theory](https://en.wikipedia.org/wiki/Intuitionistic_type_theory),
whether its
[inductive-recursive](https://en.wikipedia.org/wiki/Induction-recursion)
definitions match the academic literature, and whether a proof assistant
used as a blackboard can be trusted. We take recursion first, then
induction-recursion, and close with trust.

### Recursion

**Short answer:** every recursion in the library reduces to the
eliminators of AnTT's data types, and AnTT has checked each one in that
form. [`Recursion.md`](Recursion.md) tells the whole story, kind of
recursion by kind of recursion.

AnTT's kernel knows no recursion other than the eliminators of data
types. Its elaborator turns each structural recursion into eliminators,
and its kernel checks the result, one recursion at a time.

The recursions that Agda accepts by size-change termination were first
rewritten by hand as structural ones, each proving the statement that
TypeTopology proves: `mult-commutativity`, `twist-involute`,
`backward-is-order-preserving'`, `even-not-odd'`, `ℤeven-or-odd`,
`Lemma[cons-＝⟦⟧-≤]` with its twin, and `recurs₁` of
[`gist.Hydra`](html/gist.Hydra.html), which recurses on two
accessibility proofs in lexicographic order, all described in
[`docs/hand-repairs.md`](docs/hand-repairs.md).

These are the eliminators of AnTT's type theory, a [predicative
Cartesian cubical type
theory](https://github.com/anthropics/rattle/blob/main/antt/docs/kernel/theory.md),
rather than of Martin-Löf type theory itself. The library uses no
cubical primitive and declares no axiom: it is written with Π types,
records, indexed inductive families and universes. Univalence, function
extensionality and propositional truncations stay hypotheses, as in
TypeTopology. AnTT's definitional equality has rules beyond those of
Martin-Löf type theory, such as η for records, and whether any proof
relies on them is left open.

### Induction-recursion

**Short answer:** the one inductive-recursive definition in the library
becomes an indexed family, one universe up, and everything built on it
goes through.

That definition is the codes for ordinals, the type `E` together with
`Δ : E → Ordᵀ`. With Martin's agreement,
[`ir-codes.patch`](translation/ir-codes.patch) defines the codes as the
family `E' : Ordᵀ → 𝓤₁ ̇` indexed by the value of `Δ`, with `E = Σ E'`
and `Δ = pr₁`, and pattern synonyms for the old constructors, so that
the rest of the module reads as before.

Its one cost is a universe: the codes live in `𝓤₁` rather than `𝓤₀`,
since their index `Ordᵀ` does. How Agda's induction-recursion in general
compares with the literature is a question that the translation leaves to
the experts.

### Trust

**Short answer:** a second, independent checker has read every
declaration in the library, and every statement can be compared with its
original at a click.

Every declaration in [`source/`](source/) has been checked by AnTT,
independently of Agda. The checks so far ran on macOS with AnTT's main
kernel. [AnTT's
documentation](https://github.com/anthropics/rattle/blob/main/antt/docs/overview.md)
vouches for its verdicts on x86-64 Linux, where it also has a [proved
kernel](https://github.com/anthropics/rattle/blob/main/antt/docs/core-checker.md),
and [`translation/check-linux.sh`](translation/check-linux.sh) is written
to check the library there with both. It has not been run.

The translator itself is unverified, so the agreement of each generated
statement with TypeTopology's rests on it. That is what the
links back to TypeTopology's pages are for: any statement can be set
beside its original and compared by eye. Several things differ by
design: statements above every universe are rendered as families of
statements at levels, a declaration over a function on universes
becomes a copy for each function it is applied to, the three nested
data types are declared with a copy of their collection, a few names are
spelled differently, and three patches change TypeTopology before it is
translated, one of them reordering the constructors of `Bool`.
[`docs/changes-needed.md`](docs/changes-needed.md) lists them all.

The links lead to TypeTopology's pages as they are now, which follow its
latest version, while the translation is of version 949fc5d5. Where
TypeTopology has changed since, a link may lead to a later form of a
definition, or to a page that no longer has it.

The changes to the translator, the hand repairs and these documents were
written by Claude, at Martin's request, and the decisions are recorded
in
[`docs/difficulties-and-decisions.md`](docs/difficulties-and-decisions.md).

## Checking it yourself

To check the library, with AnTT built from the version that
[`translator/README.md`](translator/README.md) names:

    antt check source

To check it again on x86-64 Linux, where AnTT vouches for its verdicts,
also with AnTT's [proved
kernel](https://github.com/anthropics/rattle/blob/main/antt/docs/core-checker.md):

    translation/check-linux.sh

The script runs on any x86-64 Linux machine. The workflow
[`check-linux.yml`](.github/workflows/check-linux.yml) runs it on
GitHub's machines, when started by hand in a fork of this repository.

To make the whole translation again from TypeTopology, run
[`translation/regen.sh`](translation/regen.sh). It applies the three
patches, runs [Agda](https://agda.readthedocs.io/) 2.8.0 and the
translator on the modules listed in
[`translation/ROOTS`](translation/ROOTS), and keeps what AnTT admits.
[`translator/README.md`](translator/README.md) says how to build the
translator.

Agda 2.9.0 runs the translator as well, about twice as fast. It makes the
same library except for 16 coercion instances, such as
`canonical-map-Ordinalᵀ-Ordinal`, which it unfolds where they are used.
The library is made with 2.8.0, which keeps them by name.

## What the experiment leaves open

The experiment ends with these things open:

- The 57 declarations left out, which [What is in it](#what-is-in-it)
  lists with their reasons. 47 need features that AnTT lacks: records
  above every universe, such as `𝟙-Σ-structure` of
  [`RelativeMonadOnStructuredTypes.OneSigmaStructure`](html/RelativeMonadOnStructuredTypes.OneSigmaStructure.html),
  whose records over levels stand for them elsewhere, and quantification
  over levels or over families of universes inside a type. The 8 of
  `minimax` also need a mutual recursion that the translator leaves as
  holes, and 2 are copies that the translator gets wrong and that
  nothing uses.
- Whether any proof relies on the rules of AnTT's definitional equality
  beyond those of Martin-Löf type theory, such as η for records.
- A check of the whole library on x86-64 Linux and by AnTT's proved
  kernel, by [`translation/check-linux.sh`](translation/check-linux.sh)
  on a Linux machine, or by its workflow in a fork of this repository
  on GitHub.

## A map of the repository

- [`source/`](source/) is the AnTT library `VibeTopology`, which
  [`antt-project.json`](antt-project.json) names. The translation of a
  module includes everything that it uses, and the module
  [`Agda.Builtin`](source/Agda/) holds the types that TypeTopology binds
  to Agda's built-in notions.
- [`html/`](html/) renders the library for reading, one page per module,
  with an index in [`html/index.html`](html/index.html) and the
  stylesheet [`html/Agda.css`](html/Agda.css).
- [`residue/`](residue/) lists, module by module, each declaration that
  was generated and left out because AnTT does not admit it, with the
  reason, and [`residue/SUMMARY.md`](residue/SUMMARY.md) has the totals.
- [`translation/`](translation/) has what the translation is made from:
  - [`ROOTS`](translation/ROOTS), the TypeTopology modules translated,
    and [`TYPETOPOLOGY-VERSION`](translation/TYPETOPOLOGY-VERSION), the
    version of TypeTopology used;
  - [`builtins.patch`](translation/builtins.patch),
    [`ir-codes.patch`](translation/ir-codes.patch) and
    [`splitting.patch`](translation/splitting.patch), the changes made to
    TypeTopology before translating, together in
    [`docs/typetopology-changes.diff`](docs/typetopology-changes.diff);
  - [`SPELLINGS.tsv`](translation/SPELLINGS.tsv), the names spelled
    differently;
  - [`overrides/`](translation/overrides/), the hand repairs, and
    [`retired/`](translation/retired/), the repairs that the translator
    has since learned to do without;
  - [`regen.sh`](translation/regen.sh), which makes [`source/`](source/) and
    [`residue/`](residue/) from scratch;
  - [`check-linux.sh`](translation/check-linux.sh), written to check the
    library on Linux with both of AnTT's kernels, and not yet run;
  - [`render-html.py`](translation/render-html.py), which writes [`html/`](html/)
    from [`source/`](source/) with AnTT's `antt tokens`. It reads
    [`FIXITIES.tsv`](translation/FIXITIES.tsv), the fixities of
    TypeTopology's operators, [`Agda.css`](translation/Agda.css), the
    stylesheet, and [`ORIGINS.tsv`](translation/ORIGINS.tsv), the place
    of each definition in TypeTopology's pages, which
    [`origins.py`](translation/origins.py) finds.
- [`translator/`](translator/) has the changes to `agda2antt`:
  [`README.md`](translator/README.md) names the version of AnTT used and
  says how to apply them,
  [`agda2antt-changes.patch`](translator/agda2antt-changes.patch) is the
  patch, and [`CHANGES.md`](translator/CHANGES.md) describes each change.
- [`Recursion.md`](Recursion.md) tells how each recursion of
  TypeTopology was reduced to the eliminators that AnTT checks, and how
  its one inductive-recursive definition became an indexed family.
- [`CONTRIBUTING.md`](CONTRIBUTING.md) says where contributions go: to
  TypeTopology, since this repository is a mirror translation of it.
- [`Human-declaration.md`](Human-declaration.md) declares that the only
  human contribution here is Martin's prompts, which got the translation
  done and discussed it, and a few sentences of which appear here word
  for word.
- [`Prompts.md`](Prompts.md) reconstructs those prompts, day by day, and
  says what such a reconstruction can and cannot show.
- [`docs/`](docs/) tells how the translation was done:
  - [`changes-needed.md`](docs/changes-needed.md), every change needed,
    in one place;
  - [`typetopology-changes.diff`](docs/typetopology-changes.diff), the
    changes made to TypeTopology before translating, as one diff of its
    12 modules;
  - [`hand-repairs.md`](docs/hand-repairs.md), each hand repair;
  - [`highlights.md`](docs/highlights.md), the milestones;
  - [`difficulties-and-decisions.md`](docs/difficulties-and-decisions.md),
    the main difficulties and who decided what;
  - [`how-it-was-done.md`](docs/how-it-was-done.md), the story of the
    work;
  - [`log.md`](docs/log.md), the dated log, ending with the mistakes
    made;
  - [`martin-on-corporate-ai.md`](docs/martin-on-corporate-ai.md),
    Martin on corporate AI, in his own words.
