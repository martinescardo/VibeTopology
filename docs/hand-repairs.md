# Hand repairs

The files in [`translation/overrides`](../translation/overrides/) are
declarations written by hand, one folder per module, each file beginning
with a comment that says why it is there. The translator puts each one
where it would have written its own declaration, after checking that it
repeats the generated statement exactly. So every repair proves the
statement that [TypeTopology](https://github.com/martinescardo/TypeTopology) proves, and only the proof is written
differently, except for the three nested data types, which are declared
together with a copy of their list or vector type, as the last section
describes. The repairs follow [Agda](https://agda.readthedocs.io/)'s own clauses, except those of
`mult-commutativity` and of `backward-is-order-preserving'`, which give
proofs of their own. Most of them concern recursion, which
[`Recursion.md`](../Recursion.md) discusses as a whole.

We describe the repairs in the order in which the parts of TypeTopology
were translated: first the MLTT modules and
[`source/TypeTopology`](../source/TypeTopology/), then
[`source/Ordinals`](../source/Ordinals/),
[`source/Groups`](../source/Groups/), [`source/UF`](../source/UF/) and
the directories under
[`source/InjectiveTypes`](../source/InjectiveTypes/), then
[`source/DomainTheory`](../source/DomainTheory/) and
[`source/Locales`](../source/Locales/), then the remaining modules of
TypeTopology, those of [`source/deprecated`](../source/deprecated/),
and last the repairs of the nested data types. Most of them are of a few
kinds, which
[the README](../README.md#where-the-translation-needed-a-hand) gives
with an example each.

## The MLTT modules and source/TypeTopology

- `remove-length` in [`MLTT.List`](../html/MLTT.List.html) recurses through its where-helper `h`,
  at the tail of its list. The translator passes that call to `h` as an
  argument abstracted over the list, which hides the structural
  recursion from [AnTT](https://github.com/anthropics/rattle/tree/main/antt), and the repair passes it fixed at the tail.
- [`filter-member→`](../html/MLTT.List.html#38878), [`filter-member←`](../html/MLTT.List.html#36589) and [`filter'-member←`](../html/MLTT.List.html#27006) in
  [`MLTT.List`](../html/MLTT.List.html) recurse through a where-helper that also calls itself. In
  the repairs the helper calls only itself, taking at the tail of the
  list the step that the function's own clauses take there. The results
  agree by computation at every list built from [`[]`](../html/MLTT.List.html#3732) and `_∷_`, and at
  a list variable the helper waits for the list, where Agda's reduces
  to a call of the function.
- `nth-is-surjection` in the module `list-indexing` of
  [`MLTT.List-Properties`](../html/MLTT.List-Properties.html) recurses through its where-helper `†`, which
  matches on a membership proof and makes the recursive call through a
  where-helper `IH`. In the case `in-tail p` Agda binds the tail of the
  list afresh, so the translator cannot see that the call is made at
  the tail. In the repair the helper `nth-is-surjection-†` matches with
  the tail of its own arguments and takes the recursive call as an
  argument, which `nth-is-surjection` supplies at the tail. It replaces
  `†` and `IH`.
- [`mult-commutativity`](../html/Naturals.Multiplication.html#3453) in
  [`Naturals.Multiplication`](../html/Naturals.Multiplication.html)
  calls itself in the case `(succ x , succ y)` at `(succ x , y)`, at `(y
  , x)` and at `(succ y , x)`. Agda accepts this by size-change
  termination, and AnTT accepts structural recursion, at which no single
  argument decreases here. The repair recurses on `y` alone, since `x *
  succ y` is `x + x * y` by definition, with a lemma `x + y * x ＝ succ y
  * x` proved by recursion on `x` from the laws of addition that Agda's
  where-helpers use. It replaces `γ`, `γ₁` and the steps `i` to `viii`.
  Everything that depends on multiplication being commutative, which
  includes the rationals, rests on this repair.
- [`𝔻-sequence-unfolds`](../html/TypeTopology.SquashedCantor.html#148767) in [`TypeTopology.SquashedCantor`](../html/TypeTopology.SquashedCantor.html) recurses
  through its where-helper [`II`](../html/TypeTopology.SquashedCantor.html#29302), which binds the number afresh and makes
  the recursive call at its predecessor. The translator passes that
  call to `II` abstracted over the number, which hides the structural
  recursion from AnTT. In the repair `𝔻-sequence-unfolds` matches on
  the number, as `II` does, and uses the two clauses of `II` as two
  helpers, the second taking the recursive call as an argument.
- [`id-is-vv-equiv`](../html/UF.Equiv.html#125384) in
  [`UF.Equiv`](../html/UF.Equiv.html) gives the second component of its
  pair as a pattern-matching λ that matches `refl` inside a pair, `λ (.y
  , refl) → refl`. In the repair the match is made by a helper
  `id-is-vv-equiv-γ` defined by clauses, which takes the two components
  of the pair as arguments.

## source/Ordinals

The repairs for [`source/Ordinals`](../source/Ordinals/) are in
[`Ordinals.Exponentiation.DecreasingList`](../html/Ordinals.Exponentiation.DecreasingList.html),
[`Ordinals.Exponentiation.DecreasingListProperties-Concrete`](../html/Ordinals.Exponentiation.DecreasingListProperties-Concrete.html)
and
[`Ordinals.Exponentiation.Taboos`](../html/Ordinals.Exponentiation.Taboos.html).
Most of them concern clauses that match `refl` inside a pair under the
constructors of the lexicographic order on lists, which the repairs
replace by transport along each identification.

- `forward-left-on-lists-preserves-decreasing-pr₂` and
  `forward-right-on-lists-preserves-decreasing-pr₂` take four files each,
  one for each of the functions into which the translator splits the
  lemma. The first defines the lemma by recursion on the list as a
  helper, and each of the four calls it with its exact generated
  statement.
- `forward-is-order-preserving` recurses on the lexicographic order in a
  helper on the lists, and helpers without recursion split the cases of
  the heads, the one for a shared head taking the recursive result as an
  argument.
- `backward-is-order-preserving'` is accepted by Agda by size-change
  termination, its recursive calls shrinking one pair of lists in some
  cases and the other pair in the rest. The repair proves it from three
  lemmas on lists, each by structural recursion, since the order compares
  the lists alone.
- [`f'-initial-seg`](../html/Ordinals.Exponentiation.Taboos.html#208465) and [`g-initial-segment`](../html/Ordinals.Exponentiation.Taboos.html#124549) of
  [`Ordinals.Exponentiation.Taboos`](../html/Ordinals.Exponentiation.Taboos.html) show that two maps between small
  concrete ordinals are initial segments, and Agda matches `refl` inside
  a pair in the case of a point below the image. The repairs go by cases
  on the points, with a lemma that nothing lies below the least element,
  and identify the points by `to-×-＝`.

## source/Groups

- [`＝-is-equivariant`](../html/Groups.GroupActions.html#25002) in
  [`Groups.GroupActions`](../html/Groups.GroupActions.html) and [`φ`](../html/Groups.Aut.html#3801) in
  [`Groups.Aut`](../html/Groups.Aut.html) are given by copattern clauses
  with different patterns, a mix that the repairs write as one record
  value, the first of them with helpers that match `refl` on the
  carriers and on the structures.
- [`twist-involute`](../html/Groups.ModularGroup.Twist.html#15576) in
  [`Groups.ModularGroup.Twist`](../html/Groups.ModularGroup.Twist.html)
  calls itself at `η se` from the clauses at `sr∙ se`, `sr²∙ se`, `r∙
  se` and `r²∙ se`, which Agda accepts by size-change termination. The
  repair takes the clauses at `inl` into a helper on `S-edge`, whose
  call at `se` is structural.
- `h-respects-≈[FA]` in [`EGroups.Free`](../html/EGroups.Free.html) matches `refl` inside the pairs
  that relate two nonempty words, and the repair splits on the two signs
  in a helper on the components.
- [`M-centrality`](../html/Iterative.Multisets.html#21036) in [`Iterative.Multisets`](../html/Iterative.Multisets.html) recurses through its
  where-helper `V`, which matches `refl` on `X ＝ Y`, and the repair
  passes the recursive call to that helper at `φ x`, with `X` and `φ`
  fixed.

## source/UF and the directories under source/InjectiveTypes

Each of the six repairs for [`source/UF`](../source/UF/) makes a match on `refl` in a
helper.

- `to-＝-is-equiv` in the record module `Has-Id-Sys` of
  [`UF.IdentitySystems`](../html/UF.IdentitySystems.html) and
  [`to-＝ₛ-is-equiv`](../html/UF.SemistrictIdentity.html#3846) in
  [`UF.SemistrictIdentity`](../html/UF.SemistrictIdentity.html) match
  `refl` in a copattern clause.
- [`𝕋-fiber`](../html/UF.Powerset-MultiUniverse.html#23507) in
  [`UF.Powerset-MultiUniverse`](../html/UF.Powerset-MultiUniverse.html)
  and the where-function [`γ`](../html/UF.PairFun.html#4606) of
  `pair-fun-is-surjection` in [`UF.PairFun`](../html/UF.PairFun.html)
  match `refl` inside pairs in pattern-matching λs.
- In the where-function [`γ`](../html/UF.Powerset-Fin.html#7284) of
  `Kuratowski-finite-subset-if-in-image-of-κ` in
  [`UF.Powerset-Fin`](../html/UF.Powerset-Fin.html), and in the step
  [`v`](../html/UF.Powerset-Fin.html#32887) of the characterization of
  equality of type-valued preorders in
  [`UF.SIP-Examples`](../html/UF.SIP-Examples.html), the match solves an
  argument by terms that come after it, and the helper takes these
  first.

For the directories under [`source/InjectiveTypes`](../source/InjectiveTypes/) there are two.

- `v` in the module `type-valued-preorder` of [`MGS.SIP`](../html/MGS.SIP.html) is the
  counterpart of the repair of the same name for [`UF.SIP-Examples`](../html/UF.SIP-Examples.html).
- [`even-not-odd'`](../html/Naturals.Parity.html#6729) in
  [`Naturals.Parity`](../html/Naturals.Parity.html) calls itself at
  `succ n` with its two arguments exchanged, which Agda accepts by
  size-change termination, and the repair writes that call out by Agda's
  own clauses, after which the recursion is structural.

## source/DomainTheory and source/Locales

- [`ω-chains-increase`](../html/DomainTheory.Basics.Dcpo.html#37655) in
  [`DomainTheory.Basics.Dcpo`](../html/DomainTheory.Basics.Dcpo.html)
  recurses through its where-function
  [`I`](../html/DomainTheory.Basics.Dcpo.html#42713), which matches
  `refl` on `n ＝ succ m`. The repair gives the case analysis to a helper
  that takes the recursive call at `m` as an argument, so that the
  recursion is structural; `I` has a file of its own, which calls the
  same helper.
- [`β'-is-surjection`](../html/DomainTheory.BasesAndContinuity.CompactBasis.html#19198) in [`DomainTheory.BasesAndContinuity.CompactBasis`](../html/DomainTheory.BasesAndContinuity.CompactBasis.html)
  matches `refl` inside a pair, and the repair takes the pair apart by its
  projections and passes the identification to `to-subtype-＝`.
- [`r-cancels-s`](../html/Locales.Sublocale.NucleusImage.html#20417) in
  [`Locales.Sublocale.NucleusImage`](../html/Locales.Sublocale.NucleusImage.html)
  gives a fixed point where a point of another Σ-type with the same
  components is expected, and the repair writes the pair of its
  projections.
- `↓⊑-criterion-converse` in
  [`DomainTheory.IdealCompletion.Retracts`](../html/DomainTheory.IdealCompletion.Retracts.html)
  uses two truncation hypotheses that Agda leaves implicit, and the
  repair names them.
- `‡₂₁` in [`Locales.ScottLocale.ScottLocalesOfScottDomains`](../html/Locales.ScottLocale.ScottLocalesOfScottDomains.html) matches the
  membership of an element in a list of one element in a
  pattern-matching λ, which the repair writes as a function defined by
  clauses.
- [`‡`](../html/Locales.PatchLocale.SmallPatchConstruction.html#187456)
  of
  [`Locales.PatchLocale.SmallPatchConstruction`](../html/Locales.PatchLocale.SmallPatchConstruction.html)
  states a step of a chain of inequalities at the family `∅ 𝓦`, where
  the join that it bounds is over a family built from `∅ 𝓦`, and the
  repair states the step at that family.
- [`characterization-of-distributive-lattice-＝`](../html/Locales.SIP.DistributiveLatticeSIP.html#24802) in
  [`Locales.SIP.DistributiveLatticeSIP`](../html/Locales.SIP.DistributiveLatticeSIP.html) matches against `refl` a path
  whose two ends Agda had already identified, which AnTT would accept
  only with axiom K. The repair gives those two helpers as constant
  functions, which compute to `refl` at `refl` as the rest of the proof
  needs.

## The remaining modules of TypeTopology

Most repairs here are of one kind. A where-function calls both the
function that it belongs to and itself, and the translator, which can
make a structural recursion out of one of these but not out of both,
leaves the group as it is. The repair gives the where-function the calls
of the function that it needs as parameters, so that it recurses on its
own, and the function passes them.

- Size-change termination, as above: [`ℤeven-or-odd`](../html/Integers.Parity.html#6563) in
  [`Integers.Parity`](../html/Integers.Parity.html), by two helpers that recurse on the natural number,
  and `Lemma[cons-＝⟦⟧-≤]` in [`C-Spaces.Preliminaries.Sequence`](../html/C-Spaces.Preliminaries.Sequence.html) with its
  twin `Lemma[cons-＝⟦]-≤]` in [`ContinuityAxiom.Preliminaries`](../html/ContinuityAxiom.Preliminaries.html), by a
  helper on the bound.
- `Lemma[cons-UC]` in [`C-Spaces.UniformContinuity`](../html/C-Spaces.UniformContinuity.html): the step from the
  induction hypothesis is one function `cons-UC-step` of it, with Agda's
  where-functions written out. All of [`C-Spaces`](../html/C-Spaces.html) that rests on the
  coverage axiom rests on this repair.
- [`extends-prefix-decomposition`](../html/InductiveBars.Sequences.html#7103) in [`InductiveBars.Sequences`](../html/InductiveBars.Sequences.html), and in
  [`InductiveBars.Basics`](../html/InductiveBars.Basics.html) [`inductive-bar-section-implies-bars`](../html/InductiveBars.Basics.html#6841), whose
  case `[]` is a recursion on the bar alone, and [`goal₁`](../html/InductiveBars.Basics.html#25160), which uses one
  induction hypothesis where the translation had passed two copies of
  it.
- [`δ-length`](../html/DiscreteGraphicMonoids.ListsWithoutRepetitions.html#52003) and [`δ-deletion-lemma`](../html/DiscreteGraphicMonoids.ListsWithoutRepetitions.html#54769) in
  [`DiscreteGraphicMonoids.ListsWithoutRepetitions`](../html/DiscreteGraphicMonoids.ListsWithoutRepetitions.html), and [`split`](../html/DiscreteGraphicMonoids.ListsWithoutRepetitionsMore.html#11228) in
  [`DiscreteGraphicMonoids.ListsWithoutRepetitionsMore`](../html/DiscreteGraphicMonoids.ListsWithoutRepetitionsMore.html).
- In [`Games.Discussion`](../html/Games.Discussion.html), `g-split`, and
  `f'`, by recursion at `Xf x` with a step function of the hypotheses.
  In [`Games.AllOptimalPlays`](../html/Games.AllOptimalPlays.html),
  [`a`](../html/Games.AllOptimalPlays.html#6204), which matches a pair
  inside a list inside a pair.
- [`Fin-argmin`](../html/Games.ArgMinMax.ArgMinMax-Fin.html#15521), [`Fin-argmax`](../html/Games.ArgMinMax.ArgMinMax-Fin.html#9714) and [`Fin-co-wf`](../html/Games.ArgMinMax.ArgMinMax-Fin.html#4283) in
  [`Games.ArgMinMax.ArgMinMax-Fin`](../html/Games.ArgMinMax.ArgMinMax-Fin.html), each one helper of the induction
  hypothesis, so that the where-functions see that they speak of the
  same value.
- [`q`](../html/Games.AlphaBeta.Examples.html#4600) in
  [`Games.AlphaBeta.Examples`](../html/Games.AlphaBeta.Examples.html), a
  table of 36 values over `Fin 3 × Fin 2 × Fin 2 × Fin 3`, as a function
  of four arguments with Agda's first-match order kept.
- `φ*max-is-at-least-β-split` in
  [`Games.AlphaBeta.Maximizer`](../html/Games.AlphaBeta.Maximizer.html),
  which splits on the list first and recurses on its tail.
- [`tree`](../html/Games.TicTacToe0.html#10992), [`outcome`](../html/Games.TicTacToe0.html#13454), [`quantifiers`](../html/Games.TicTacToe0.html#19200) and [`selections`](../html/Games.TicTacToe0.html#22161) of
  [`Games.TicTacToe0`](../html/Games.TicTacToe0.html), with their with-functions. Each with-function is a
  helper that takes the function at `k`, and the function calls it at
  `succ k` with the value of [`wins`](../html/Games.TicTacToe0.html#143067) written out.
- [`γ`](../html/TWA.BanachFixedPointTheorem.html#5585) and
  [`q`](../html/TWA.BanachFixedPointTheorem.html#11408) of
  [`TWA.BanachFixedPointTheorem`](../html/TWA.BanachFixedPointTheorem.html),
  the two mutual groups of
  [`TWA.Thesis.Chapter3.SearchableTypes-Examples`](../html/TWA.Thesis.Chapter3.SearchableTypes-Examples.html),
  and `γ` of
  [`TWA.Thesis.Chapter4.ApproxOrder-Examples`](../html/TWA.Thesis.Chapter4.ApproxOrder-Examples.html),
  whose where-function calls `γ` at the predecessor and becomes a helper
  given that call.
- In [`EffectfulForcing.Internal`](../html/EffectfulForcing.Internal.html): `main-lemma` of `External`,
  `fundamental-lemma` and `encodes→≡` of `AnotherCorrectnessProof`,
  `Rnorm-lemma` and `church-encode-kleisli-extension` of `Correctness`,
  `church-encode-≡` of `PaperIndex` and `church-encode-respects-≡` of
  `Subst`. Each has a where-function that calls the function as well as
  itself, at the arguments of the logical relation or of the term.

## source/deprecated

- `natural-transformation-nat-transf-as-sum-to-sum-is-equiv` in
  [`deprecated.Categories.NaturalTransformation`](../html/deprecated.Categories.NaturalTransformation.html):
  the homotopy whose field the translator left open is `refl`.
- `h-resp-≋` in [`deprecated.EGroups.FreeOnSetoid`](../html/deprecated.EGroups.FreeOnSetoid.html), which matches the
  sign inside the pair at the head of each word. The repair splits the
  two words, and a helper `h-resp-≋-cons` splits the two signs, given the
  components of the pairs and the call at the tails.
- `fact` in [`deprecated.StructureIdentityPrinciple`](../html/deprecated.StructureIdentityPrinciple.html), for monoids: the
  parameter `λ {A' m (refl , refl) → refl}` of `gsip-with-axioms` is a
  helper `fact-S-transport`, which takes the structure and the equations
  by their components and matches the two equations.
- `wikipedia-q` in [`deprecated.alpha-beta`](../html/deprecated.alpha-beta.html), the outcomes of the example
  tree of the Wikipedia page on alpha-beta pruning, by nine helpers that
  each split one numeral of [`Fin`](../html/Fin.html). With it AnTT
  computes the minimax value 6 of that tree, and checks
  `wikipedia-optimal-outcome＝` by `refl`.

## Nested data types

AnTT has no form for a type that occurs inside another type former, as
in a constructor that takes a list or a vector of the type itself, and
its documentation advises declaring the collection beside the type, in
one mutual block. Three types of TypeTopology are of that kind. Each
repair declares the type with a copy of its collection and makes the
original constructor a function that converts the collection, so that
every statement of the module stays the one that TypeTopology states.

- `𝕊` in [`Iterative.Multisets-HFLO`](../html/Iterative.Multisets-HFLO.html), the type of the pictures of the
  hereditarily finitely linearly ordered iterative multisets, whose
  constructor `[_] : 𝕊 ^ n → 𝕊` takes a vector of `𝕊` itself. The
  repair declares `𝕊` and its vectors `𝕊-vector` together, with the
  constructor `𝕊-node`, and makes `[_]` a function that turns a vector
  of `_^_` into one of `𝕊-vector` by `𝕊-vector-of`. Nothing in the
  module matches on `[_]`, and `examplesˢ` still holds by `refl`, since
  both sides of each equation compute to `𝕊-node` applied to the same
  vector.
- `Hydra` in [`gist.Hydra`](../html/gist.Hydra.html), whose constructor `Node` takes a list of
  hydras. The repair declares `Hydra` with `Hydras`, its own lists,
  converts by `Hydras-to-list` and `Hydras-of-list`, and proves the two
  conversions inverse. Thirteen declarations match on `Node`, and their
  clauses match on `Hydra-node` instead. The location of a head in
  `Node hs` lies in the list of heads of the copy, which is `hs` only up
  to the proof that the conversions are inverse, so
  `Hydra-⊲-heads`, `Hydra-below₀` and `Hydra-below₁` move steps of `_⊲_`
  along that proof. The well foundedness of `_⊲_` and of `_⊲'_` is proved
  by `Hydra-wf` and `Hydra-wfs`, which recurse through `Hydra` and
  `Hydras`. In Agda, the where-function of `⊲'-is-well-founded` recurses
  on two accessibility proofs in lexicographic order, and AnTT recurses
  on one argument, so `Hydra-S` recurses on the second and takes the
  hypothesis on the first as an argument, which `recurs₁` passes on as
  it recurses on the first. `f-Hydra 3 ＝ 37` still holds by `refl`, so
  AnTT computes the battle through the copy.
- `E` in
  [`Various.RootsOfBooleanFunctions`](../html/Various.RootsOfBooleanFunctions.html),
  the formulas whose constructor `𝕗 : E n ^ n → E n` takes a vector of
  formulas. The repair declares `E` with `Es`, its own vectors, and `𝕗`
  converts a vector of `_^_` by `Es-of`. Agda defines `eval`, `𝕔𝕠𝕟𝕤` and
  `𝕞𝕒𝕡` each together with its form on vectors. The repair defines them
  through `E` and `Es`, and each form on vectors as the form on `Es`
  after `Es-of`. Then every one of Agda's clauses, at `𝕗 es` and at a
  vector `e , es`, holds by computation, and so do the steps by `refl`
  of the proofs that use them. Only the three proofs that match on `𝕗`,
  `𝕔𝕠𝕟𝕤-behaviour`, `𝕞𝕒𝕡-cons-𝕔𝕠𝕟𝕤` and `𝕞𝕒𝕡-𝕞𝕒𝕡`, are written again, by
  recursion through `E` and `Es`, and their forms on vectors keep Agda's
  clauses. `formulas-agreement₄` and the two examples of formulas still
  hold by `refl`.

## Repairs retired

Three repairs, [`β`](../html/MLTT.List.html#60890) and [`delete`](../html/MLTT.List.html#22166) of [`MLTT.List`](../html/MLTT.List.html) and [`recurs`](../html/Ordinals.Fin.html#4495) of
[`Ordinals.Fin`](../html/Ordinals.Fin.html), are kept in [`translation/retired`](../translation/retired/),
since the translator has since learned to write those declarations
itself.
