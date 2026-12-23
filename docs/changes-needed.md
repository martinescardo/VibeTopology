# Changes needed

Everything that had to be changed, added or left out to translate
[TypeTopology](https://github.com/martinescardo/TypeTopology) into
[AnTT](https://github.com/anthropics/rattle/tree/main/antt), in one
place. The sections say what was changed in TypeTopology itself, in the
names, in the translator and by hand, what is left out, and where each
change is recorded in full. AnTT, its checker and its libraries, is used
as Anthropic provides it.

| kind of change | how many | where |
|---|---|---|
| changes to TypeTopology before translating | 3 patches | [`translation/*.patch`](../translation/) |
| names written otherwise | 9 | [`translation/SPELLINGS.tsv`](../translation/SPELLINGS.tsv) |
| changes to the translator | 86 | [`translator/CHANGES.md`](../translator/CHANGES.md) and the patch beside it |
| hand repairs | 123 files | [`translation/overrides/`](../translation/overrides/) |
| hand repairs retired since | 3 files | [`translation/retired/`](../translation/retired/) |
| declarations left out | 57 | [`residue/`](../residue/) |

## Changes to TypeTopology

They are made to a copy of TypeTopology at version [949fc5d5](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/), and
[`translation/regen.sh`](../translation/regen.sh) applies them. Together
they change 12 modules, and
[`typetopology-changes.diff`](typetopology-changes.diff) gathers them in
one diff.

1. **The built-in types**
   ([`builtins.patch`](../translation/builtins.patch), 8 modules:
   [`MLTT.Bool`](../html/MLTT.Bool.html),
   [`MLTT.List`](../html/MLTT.List.html),
   [`MLTT.Maybe`](../html/MLTT.Maybe.html), `MLTT.Natural-Numbers-Type`,
   [`Naturals.Addition`](../html/Naturals.Addition.html),
   [`Naturals.Multiplication`](../html/Naturals.Multiplication.html),
   `Integers.Type`). `ℕ`, `Bool`, `List`, `Maybe` and `ℤ` are
   [Agda](https://agda.readthedocs.io/)'s own types under TypeTopology's
   names, since Agda binds each built-in notion once and the translator
   needs it bound to Agda's own. The pragmas `NATPLUS` and `NATTIMES`
   are removed. The types agree with TypeTopology's up to the order of
   the constructors of `Bool`. The eighth module,
   [`EffectfulForcing.MFPSAndVariations.LambdaCalculusVersionOfMFPS`](../html/EffectfulForcing.MFPSAndVariations.LambdaCalculusVersionOfMFPS.html),
   imports `List`, `[]` and `_∷_` from `MLTT.Athenian` in place of
   opening the type `List`, since with the built-in lists Agda reads
   its `_∷_` and the constructor `_∷_` of
   [`EffectfulForcing.MFPSAndVariations.Continuity`](../html/EffectfulForcing.MFPSAndVariations.Continuity.html)
   at different fixities and takes `mod (x ∷ s)` as ambiguous.
2. **The inductive-recursive codes of ordinals**
   ([`ir-codes.patch`](../translation/ir-codes.patch), 3 modules:
   [`Ordinals.InductiveRecursiveCodesInterpretations`](../html/Ordinals.InductiveRecursiveCodesInterpretations.html),
   [`TypeTopology.CompactTotallySeparatedTypesArticle`](../html/TypeTopology.CompactTotallySeparatedTypesArticle.html) and its extended
   abstract). The codes `E` with `Δ : E → Ordᵀ` are an indexed family
   `E' : Ordᵀ → 𝓤₁ ̇`, since AnTT has indexed families and TypeTopology
   uses induction-recursion here. The codes move from `𝓤₀` to `𝓤₁`, so
   [`Definition-7-1`](../html/TypeTopology.CompactTotallySeparatedTypesArticle.html#49444) is stated at `𝓤₁`. Decided by Martin.
3. **Shulman's splitting construction**
   ([`splitting.patch`](../translation/splitting.patch), 1 module:
   [`UF.Size`](../html/UF.Size.html)). Decided by Martin on 2026-12-21.
   [`Shulman's-Splitting-Construction`](../html/UF.Size.html#42140) loses its hypothesis `Fun-Ext`,
   and the call `ssc fe ρ` in [`retracts-of-small-types-are-small`](../html/UF.Size.html#79537)
   becomes `ssc ρ`. The definition is a statement in `𝓤ω` with a
   hypothesis in `𝓤ω`, which has no rendering at fixed levels, and every
   theorem that uses it assumes `Fun-Ext`.

## Names

- `ℕ`, `succ`, `Nothing`, `Just`, `ℤ` and `negsucc` are given back to
  Agda's `Nat`, `suc`, `nothing`, `just`, `Int` and `negsuc`.
- A module part `Type`, a reserved word of AnTT, is `Type'`, as in
  [`Fin.Type'`](../html/Fin.Type'.html).
- The negation `¬` of [`MGS.MLTT`](../html/MGS.MLTT.html) is the operator [`¬◌`](../html/MGS.MLTT.html#5102).
- `Id-equiv-Action-Iso_prelim` of [`Groups.GroupActions`](../html/Groups.GroupActions.html) is
  `Id-equiv-Action-Iso-prelim`.

The translator makes further changes by rule, such as `◌` for the places
of an operator where Agda writes `_`.

## Changes to the translator

The translator is Anthropic's `agda2antt`. The patch adds about 15,500
lines to its 38,500, with twelve new passes and three new test
fixtures, and its own 176 tests pass. [`translator/CHANGES.md`](../translator/CHANGES.md) describes
the 86 changes one by one, with the declarations that called for them.

The new passes:

| pass | what it does |
|---|---|
| `omega.rs` | renders hypotheses, types, records and definitions in `𝓤ω`, as `FunExt` and `propositional-truncations-exist`, at the levels at which they are used |
| `inner.rs` | makes records in `𝓤ω` that hold other such records flat, as `Id-Sys`, and makes a record in `𝓤ω` built in place as an argument a definition of its own, as in `NotionsOfDecidability.QuasiDecidable` |
| `levelfun.rs` | copies a declaration over a function on universes for each function it is applied to |
| `nested.rs` | takes apart a constructor's field that is a record over the type being declared |
| `tuple.rs` | writes functions defined by recursion together, where the type of one names another, as one function into a `Σ` type |
| `dots.rs` | moves a dotted argument after the variables it is solved from |
| `generalize.rs` | makes the computed index of an accessibility proof a variable with an equation |
| `implicit.rs` | writes `type-of x` and `codomain f` as the argument they return |
| `undot.rs` | gives variables to dot patterns among a where-function's leading arguments |
| `unfold.rs` | writes a self-call that selects a clause without recursion as that clause's right-hand side |
| `gentel.rs` | makes Agda's records of generalized levels, as in `Locales.Frame`, hidden level arguments |
| `modparams.rs` | writes a module's own parameters, which Agda leaves out of calls inside the module, as the caller's variables of the same names, as `pt` in `Duploids.Duploid` |

The passes and parts that existed and were changed:

- `passed.rs`, the recursion of a function through its where-functions,
  so that AnTT sees a structural call;
- `uncurry.rs`, patterns inside pairs, including pairs under a
  constructor and `refl` inside a pair;
- `copies.rs`, copies made by module applications, with levels compared
  by their normal form;
- `params.rs`, the leading arguments that Agda leaves out of a call of a
  function that it treats like a projection;
- `eta.rs` and `residue.rs`, in small ways;
- `emit/`, the writing of AnTT's text: mutual blocks, record headers and
  values, second names of fields, levels left to inference, imports whose
  names clash, pattern-matching λs, large literals, the order of
  declarations around a hand repair, and modules named with brackets.

The option `--let-antt-judge-matches` was added, and the library is made
with it.

## Hand repairs

A hand repair stands in place of a generated declaration and repeats its
statement exactly, which the translator checks. Each file begins with
the reason for it. The repairs follow Agda's clauses except where the
table says otherwise. [`hand-repairs.md`](hand-repairs.md) describes each
of them, and [`Recursion.md`](../Recursion.md) the recursions among them
together with those that the translator rewrites by itself.

| module | declarations | what AnTT asks for |
|---|---|---|
| `MLTT.List` | `remove-length`, `filter-member→`, `filter-member←`, `filter'-member←` | recursion through a where-helper made structural |
| `MLTT.List-Properties` | `nth-is-surjection` | the same |
| `TypeTopology.SquashedCantor` | `𝔻-sequence-unfolds` | the same |
| `Iterative.Multisets` | `M-centrality` | the same |
| `Naturals.Multiplication` | `mult-commutativity` | structural recursion for size-change termination, by a new proof |
| `Groups.ModularGroup.Twist` | `twist-involute` | structural recursion for size-change termination, with a helper |
| `Ordinals.Exponentiation.DecreasingListProperties-Concrete` | `backward-is-order-preserving'` | structural recursion for size-change termination, by a new proof from three lemmas on lists |
| the same | `forward-is-order-preserving`; `forward-left-on-lists-preserves-decreasing-pr₂` and `forward-right-on-lists-preserves-decreasing-pr₂`, four files each | structural recursion, and `refl` inside pairs replaced by transport |
| `Ordinals.Exponentiation.DecreasingList` | `f`, `gf-is-id`, `f-is-order-preserving`, `is-decreasing-pr₂-swap-tails`, `expᴸ-map-is-order-preserving`, `expᴸ-map-is-partially-surjective`, `expᴸ-tail-is-order-preserving`, `predecessor-of-expᴸ-segment-inclusion-lemma` | `refl` inside pairs replaced by transport |
| `Ordinals.Exponentiation.Taboos` | `f'-initial-seg`, `g-initial-segment` | `refl` inside a pair, by cases on the points |
| `EGroups.Free` | `h-respects-≈[FA]` | `refl` inside a pair of pairs, by a helper |
| `Groups.Aut` | `φ` | copattern clauses with different patterns, as one record value |
| `Groups.GroupActions` | `＝-is-equivariant` | the same, with `refl` matched in helpers |
| `UF.Equiv` | `id-is-vv-equiv` | `refl` in a pattern-matching λ, matched in a helper |
| `UF.PairFun` | `γ` of `pair-fun-is-surjection` | the same |
| `UF.Powerset-MultiUniverse` | `𝕋-fiber` | the same |
| `UF.IdentitySystems` | `to-＝-is-equiv` of `Has-Id-Sys` | `refl` in a copattern clause, matched in a helper |
| `UF.SemistrictIdentity` | `to-＝ₛ-is-equiv` | the same |
| `UF.Powerset-Fin` | `γ` of `Kuratowski-finite-subset-if-in-image-of-κ` | an argument solved by `refl` moved after what solves it |
| `UF.SIP-Examples` | `v` of `type-valued-preorder` | the same |
| `MGS.SIP` | `v` of `type-valued-preorder` | the same |
| `Naturals.Parity` | `even-not-odd'` | structural recursion for size-change termination, with Agda's own clauses written out |
| `DomainTheory.Basics.Dcpo` | `ω-chains-increase` and its where-function `I`, two files | recursion through a where-helper made structural |
| `DomainTheory.BasesAndContinuity.CompactBasis` | `β'-is-surjection` | `refl` inside a pair, by projections and `to-subtype-＝` |
| `Locales.Sublocale.NucleusImage` | `r-cancels-s` | a pair written by the projections of a point of another Σ-type |
| `DomainTheory.IdealCompletion.Retracts` | `↓⊑-criterion-converse` | two truncation hypotheses that Agda leaves implicit, named |
| `Locales.ScottLocale.ScottLocalesOfScottDomains` | `‡₂₁` | a match on membership in a pattern-matching λ, as a function defined by clauses |
| `Locales.PatchLocale.SmallPatchConstruction` | `‡` | a step of a chain of inequalities stated at the family that the join is over |
| `Locales.SIP.DistributiveLatticeSIP` | `characterization-of-distributive-lattice-＝` | a match on `refl` that needs axiom K, as constant functions that compute to `refl` at `refl` |
| `Integers.Parity` | `ℤeven-or-odd` | structural recursion for size-change termination, by two helpers on the natural number |
| `C-Spaces.Preliminaries.Sequence` and `ContinuityAxiom.Preliminaries` | `Lemma[cons-＝⟦⟧-≤]` and its twin | the same, by a helper on the bound |
| `C-Spaces.UniformContinuity` | `Lemma[cons-UC]` | the step of the induction as one function of the hypothesis, with Agda's where-functions written out |
| `InductiveBars.Sequences` and `InductiveBars.Basics` | `extends-prefix-decomposition`, `inductive-bar-section-implies-bars`, `goal₁` | recursion through a where-function made structural |
| `DiscreteGraphicMonoids.ListsWithoutRepetitions` and `…More` | `δ-length`, `δ-deletion-lemma`, `split` | the same |
| `Games.Discussion` and `Games.AllOptimalPlays` | `g-split`, `f'`, `a` | the same, and a pair inside a list inside a pair |
| `Games.ArgMinMax.ArgMinMax-Fin` | `Fin-argmin`, `Fin-argmax`, `Fin-co-wf` | the same, by one helper of the induction hypothesis |
| `Games.AlphaBeta.Examples` | `q` | a table of 36 values as a function of four arguments |
| `Games.AlphaBeta.Maximizer` | `φ*max-is-at-least-β-split` | a split on the list first, and recursion on its tail |
| `Games.TicTacToe0` | `tree`, `outcome`, `quantifiers`, `selections` and three with-functions | with-functions that call the function, as helpers given that call |
| `TWA.BanachFixedPointTheorem` and two modules of `TWA.Thesis` | `γ`, `q`, `head-predicate`, `head-predicate-tych`, `dep-discrete-finite-seq-csearchable'`, `γ` | recursion through a where-function made structural |
| `EffectfulForcing.Internal` | `main-lemma` and `rg` of `External`; `fundamental-lemma`, `encodes→≡`, `claim`, `claim₁` of `AnotherCorrectnessProof`; `Rnorm-lemma`, `church-encode-kleisli-extension`, `rnn'`, `ϕ₁≡ϕ₂` of `Correctness`; `church-encode-≡`, `aux` of `PaperIndex`; `church-encode-respects-≡`, `ϕ₀≡ϕ₀` of `Subst` | a where-function that calls both the function and itself, given the calls of the function as parameters |
| `deprecated.Categories.NaturalTransformation` | `natural-transformation-nat-transf-as-sum-to-sum-is-equiv` | a field of a homotopy left open, which is `refl` |
| `deprecated.EGroups.FreeOnSetoid` | `h-resp-≋` | the sign inside the pair at the head of each word, split by a helper |
| `deprecated.StructureIdentityPrinciple` | `fact` | a pattern-matching λ on two `refl`s, as a helper by clauses |
| `deprecated.alpha-beta` | `wikipedia-q` | a table over the numerals of `Fin`, by nine helpers |
| `Iterative.Multisets-HFLO` | `𝕊` | a nested data type, declared together with its vectors in one mutual block, and `[_]` a function through them |
| `gist.Hydra` | `Hydra` and the thirteen declarations that match on `Node` | a nested data type, declared together with its lists, `Node` a function through them, and the well foundedness proved by recursion through both, on one accessibility proof at a time |
| `Various.RootsOfBooleanFunctions` | `E`, `eval`, `evals`, `𝕔𝕠𝕟𝕤`, `𝕔𝕠𝕟𝕤s`, `𝕞𝕒𝕡`, `𝕞𝕒𝕡s` and the three proofs that match on `𝕗` | a nested data type, declared together with its vectors, `𝕗` a function through them, and each function and proof by recursion through both |

Three more repairs, [`β`](../html/MLTT.List.html#60890) and
[`delete`](../html/MLTT.List.html#22166) of
[`MLTT.List`](../html/MLTT.List.html) and
[`recurs`](../html/Ordinals.Fin.html#4495) of
[`Ordinals.Fin`](../html/Ordinals.Fin.html), were retired once the
translator learned to write those declarations.

## What is left out

Of the 59,270 declarations translated, 57 are left out, which
[`residue/`](../residue/) lists with AnTT's reasons. They fall into five
groups.

- 38 declarations are records stated above every universe, or take
  such a record whole: `𝟙-Σ-structure` of
  [`RelativeMonadOnStructuredTypes.OneSigmaStructure`](../html/RelativeMonadOnStructuredTypes.OneSigmaStructure.html)
  and the four forms of `Relative-Monad` and of
  `affine-gives-ext-const` that take it whole, the forms of `Monad` in
  [`MonadOnTypes.Definition`](../html/MonadOnTypes.Definition.html) with
  those of `Algebra` and of the definitions over a monad that still
  take one whole, two forms of `general-set-quotients-exist` in
  [`Quotient.Type'`](../html/Quotient.Type'.html), and
  `propositional-truncations-exist` of
  [`UF.PropTrunc`](../html/UF.PropTrunc.html) with the six declarations
  of [`OrderedTypes.PredicativeLFP`](../html/OrderedTypes.PredicativeLFP.html)
  whose hypothesis is a function into a record above every universe.
  Their records over levels take their place wherever those are enough.
- 8 declarations of `deprecated.alpha-beta.minimax`, which rest on the
  algebras of a monad stated above every universe, where two selection
  functions call each other in a way that the translator leaves as
  holes, and a level stands where a value is expected.
- The six open questions of
  [`Lifting.AnAlgebraWhichIsNotAlwaysFree-blackboard`](../html/Lifting.AnAlgebraWhichIsNotAlwaysFree-blackboard.html), `Question₀`,
  `Question₀-variation₀`, `Question₀-variation₁`, `Question₁`,
  `of-course` and `positive-answer-to-Question₁`. The first four are
  types in `𝓤ω`, since a free algebra is free for algebras in every
  universe, and the last two use them.
- 3 declarations of [`Various.LawvereFPT`](../html/Various.LawvereFPT.html),
  `global-invariance-under-≃-false` with its where-functions, whose
  hypothesis quantifies over families `(𝓤 : Universe) → 𝓤 ̇ → 𝓤 ⁺ ̇`
  that take a universe as an argument. AnTT has no type for such a
  quantification.
- 2 copies of `Definition-2-4` of
  [`Groups.MoreGroupsArticle`](../html/Groups.MoreGroupsArticle.html)
  at functions on levels with a free part, which the translator makes
  only to complete a family of copies and which no declaration uses.

The nested data types `𝕊`, `Hydra` and `E` are translated by hand
repairs, which [`hand-repairs.md`](hand-repairs.md#nested-data-types)
describes.
