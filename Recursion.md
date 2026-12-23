# Recursion

Every recursion of TypeTopology that VibeTopology translates has been
reduced to the eliminators of AnTT's data types, and AnTT's kernel has
checked it in that form. This file says how. It answers the first of the
three questions of
[Martin's post of 22 December 2026](https://mathstodon.xyz/@MartinEscardo/117830408376356757),
whether TypeTopology's recursions reduce to the eliminators of
[Martin-Löf type theory](https://en.wikipedia.org/wiki/Intuitionistic_type_theory),
and it touches the second, on
[induction-recursion](https://en.wikipedia.org/wiki/Induction-recursion).

We first recall how AnTT checks a recursion. We then describe the
recursions that the translator rewrites by itself, and those that needed
a hand. We close with induction-recursion, with the nested data types,
and with what all this shows.

## How AnTT checks a recursion

[AnTT](https://github.com/anthropics/rattle/tree/main/antt) admits a
function defined by clauses when each recursive call passes a proper
part of a pattern of its clause, which is structural recursion. Its
elaborator then turns the clauses into the eliminators of the data types
matched on, and its kernel, which knows no recursion other than
eliminators, checks the result.

[Agda](https://agda.readthedocs.io/) accepts more: recursion through
where-functions, functions that call each other, and recursion by
size-change termination, where a set of calls shrinks together while no
single argument does. So the question for each recursion of
[TypeTopology](https://github.com/martinescardo/TypeTopology) is how to
write it so that the decreasing argument is in plain sight.

## What the translator does by itself

Most recursions need nothing at all: Agda's clauses are structural, and
the translator writes them as they are. For the others, the translator
[`agda2antt`](translator/) has learned several rewritings, each
described in [`translator/CHANGES.md`](translator/CHANGES.md):

- **Recursion through where-functions.** A where-function that calls the
  function it belongs to receives that call as an argument, made at the
  value where the clause recurses, so that the recursive call stands in
  the function's own clause. Where the type of a where-function mentions
  the function through another one, as in `subtraction-ℕ₋₂`, those
  definitions are written out where they are used.
- **Functions that call each other.** They become one `mutual` block,
  which AnTT checks as one structural recursion. A function in the cycle
  that matches on nothing, as `A n p = p (ε n p)` of
  [`TypeTopology.CantorSearch`](html/TypeTopology.CantorSearch.html), is
  unfolded into the others. Data types whose constructors name each
  other, as `S-edge` and `R-edge` of
  `Groups.ModularGroup.Type`, are
  a mutual block too.
- **Functions defined together whose types name each other.** As
  `ι : (ν : E) → ⟨ Δ ν ⟩ → ⟨ Κ ν ⟩` names `Κ`, while the clause of `Κ`
  for `⌜Σ⌝` uses `ι`. They become one function into a Σ type, whose
  clauses give their values together, and each of them is a projection
  of it. The equations of their clauses still hold by computation.
- **Recursion on an accessibility proof** whose index is computed, as
  `is-accessible _<_ (f x)`. The index becomes a variable together with
  an equation matched with `refl`, as AnTT's own message advises.
- **A call that selects a clause without recursion**, as `w ₀` inside the
  clause for `w ₁` in
  [`Ordinals.IdentifyingEquivalentOrdinals`](html/Ordinals.IdentifyingEquivalentOrdinals.html),
  is written as that clause's right-hand side.
- **Patterns under constructors.** A pair pattern under a constructor,
  as in `(a , b) ∷ (a' , b') ∷ l`, is read as a part of the pattern, so
  that a call on `(a' , b') ∷ l` is seen to be structural.

## What needed a hand

The rest were written by hand, each proving the statement that
TypeTopology proves, since the translator checks that a hand repair
repeats the generated statement. All of them are described in
[`docs/hand-repairs.md`](docs/hand-repairs.md).

- **Size-change termination.** Eight recursions that Agda accepts by
  size-change termination were rewritten as structural ones:
  [`mult-commutativity`](html/Naturals.Multiplication.html#3453) of
  [`Naturals.Multiplication`](html/Naturals.Multiplication.html),
  [`twist-involute`](html/Groups.ModularGroup.Twist.html#15576) of
  [`Groups.ModularGroup.Twist`](html/Groups.ModularGroup.Twist.html),
  [`backward-is-order-preserving'`](html/Ordinals.Exponentiation.DecreasingListProperties-Concrete.html#61840) of
  [`Ordinals.Exponentiation.DecreasingListProperties-Concrete`](html/Ordinals.Exponentiation.DecreasingListProperties-Concrete.html),
  [`even-not-odd'`](html/Naturals.Parity.html#6729) of [`Naturals.Parity`](html/Naturals.Parity.html),
  [`ℤeven-or-odd`](html/Integers.Parity.html#6563) of [`Integers.Parity`](html/Integers.Parity.html), and `Lemma[cons-＝⟦⟧-≤]` of
  [`C-Spaces.Preliminaries.Sequence`](html/C-Spaces.Preliminaries.Sequence.html) with its twin in
  [`ContinuityAxiom.Preliminaries`](html/ContinuityAxiom.Preliminaries.html), and `recurs₁` of
  [`gist.Hydra`](html/gist.Hydra.html), which recurses on two
  accessibility proofs in lexicographic order. Three of them needed
  proofs of their own: `mult-commutativity` recurses on one argument with
  the help of a small lemma, `backward-is-order-preserving'` rests on
  three lemmas on lists, each by structural recursion, and `recurs₁`
  recurses on the second accessibility proof, with the hypothesis on the
  first passed as an argument.
  The others follow Agda's clauses, through helpers whose calls are
  structural, or by writing a call out with Agda's own clauses.
- **A where-function that calls both the function and itself.** The
  translator makes a structural recursion out of one of these calls, but
  not out of both, and leaves such a group as it is. In the repair the
  where-function takes the calls of the function that it needs as
  parameters, so that it recurses on its own, and the function passes
  them. This is the most frequent repair in the later parts of
  TypeTopology, as in
  [`main-lemma`](html/EffectfulForcing.Internal.External.html#9175) of
  [`EffectfulForcing.Internal.External`](html/EffectfulForcing.Internal.External.html)
  and in [`Fin-argmin`](html/Games.ArgMinMax.ArgMinMax-Fin.html#15521)
  of
  [`Games.ArgMinMax.ArgMinMax-Fin`](html/Games.ArgMinMax.ArgMinMax-Fin.html).
- **A where-function given the recursive call abstracted.** In
  `remove-length` of [`MLTT.List`](html/MLTT.List.html) and
  [`𝔻-sequence-unfolds`](html/TypeTopology.SquashedCantor.html#148767) of
  [`TypeTopology.SquashedCantor`](html/TypeTopology.SquashedCantor.html),
  the repair passes the call fixed at the tail of the list, or at the
  predecessor, where AnTT can see it.

## Induction-recursion

The one definition by induction-recursion that the library translates is
that of the codes for ordinals in
[`Ordinals.InductiveRecursiveCodesInterpretations`](html/Ordinals.InductiveRecursiveCodesInterpretations.html),
the type `E` together with `Δ : E → Ordᵀ`. AnTT has indexed inductive
families and no induction-recursion, and with Martin's agreement
[`ir-codes.patch`](translation/ir-codes.patch) defines the codes as the
family `E' : Ordᵀ → 𝓤₁ ̇` indexed by the value of `Δ`, with `E = Σ E'`
and `Δ = pr₁`, and pattern synonyms for the old constructors, so that
the rest of the module reads as before.

Everything that TypeTopology builds on the codes is admitted with this
definition. Its one cost is a universe: the codes live in `𝓤₁` rather
than `𝓤₀`, since their index `Ordᵀ` does. So this use of
induction-recursion reduces to an indexed family, and the translation
shows exactly where that raises a universe level. How Agda's
induction-recursion in general compares with the literature is a
question that the translation leaves to the experts.

## Nested data types

Three data types of TypeTopology are nested: a constructor takes the
type being defined inside another type, as a vector or a list of it.
They are the formulas `E` of
[`Various.RootsOfBooleanFunctions`](html/Various.RootsOfBooleanFunctions.html),
whose constructor `𝕗` takes a vector of formulas, `Hydra` of
[`gist.Hydra`](html/gist.Hydra.html), whose heads are a list of hydras,
and `𝕊` of
[`Iterative.Multisets-HFLO`](html/Iterative.Multisets-HFLO.html). AnTT
asks a constructor to mention the type directly, and its documentation
advises declaring a copy of the collection with the type, in one mutual
block. The hand repairs do this, and make each original constructor a
function that converts the collection into the copy.

A function that Agda defines together with its form on lists or
vectors, as `eval` with `evals`, then recurses through the two types of
the block, `E` and its vectors `Es`, which AnTT checks as one structural
recursion. The well foundedness of the battle relation of `Hydra` is
proved in the same way, by `Hydra-wf` and `Hydra-wfs`. Its
where-function, which Agda accepts by a recursion on two accessibility
proofs in lexicographic order, became a function that recurses on the
second and takes the hypothesis on the first as an argument, given by a
function that recurses on the first.
[`docs/hand-repairs.md`](docs/hand-repairs.md#nested-data-types)
describes the three repairs.

## What this shows

Each recursion of the translated modules has been reduced to eliminators
and checked in that form, one case at a time, rather than by a general
theorem about TypeTopology.

These are the eliminators of AnTT's type theory, a
[predicative Cartesian cubical type theory](https://github.com/anthropics/rattle/blob/main/antt/docs/kernel/theory.md),
rather than of Martin-Löf type theory itself. The library uses no cubical
primitive and declares no axiom: it is written with Π types, records,
indexed inductive families and universes, and univalence, function
extensionality and propositional truncations stay hypotheses, as in
TypeTopology. AnTT's definitional equality has some rules of its own,
such as η for records, and whether any proof relies on them is still to
be checked.
