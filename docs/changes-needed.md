# Changes needed

Everything that had to be changed, added or left out to translate
TypeTopology into AnTT, in one place. The sections say what was changed
in TypeTopology itself, in the names, in the translator and by hand,
what is left out, and where each change is recorded in full. AnTT, its
checker and its libraries, is used as Anthropic provides it.

| kind of change | how many | where |
|---|---|---|
| changes to TypeTopology before translating | 3 patches | [`translation/*.patch`](../translation/) |
| names written otherwise | 9 | [`translation/SPELLINGS.tsv`](../translation/SPELLINGS.tsv) |
| changes to the translator | 70 | [`translator/CHANGES.md`](../translator/CHANGES.md) and the patch beside it |
| hand repairs | 49 files | [`translation/overrides/`](../translation/overrides/) |
| hand repairs retired since | 3 files | [`translation/retired/`](../translation/retired/) |
| declarations left out | 71 | [`residue/`](../residue/) |

## Changes to TypeTopology

They are made to a copy of TypeTopology at version 949fc5d5, and
[`translation/regen.sh`](../translation/regen.sh) applies them.

1. **The built-in types**
   ([`builtins.patch`](../translation/builtins.patch), 7 modules:
   `MLTT.Bool`, `MLTT.List`, `MLTT.Maybe`, `MLTT.Natural-Numbers-Type`,
   `Naturals.Addition`, `Naturals.Multiplication`, `Integers.Type`).
   `ℕ`, `Bool`, `List`, `Maybe` and `ℤ` are Agda's own types under
   TypeTopology's names, since Agda binds each built-in notion once and
   the translator needs it bound to Agda's own. The pragmas `NATPLUS`
   and `NATTIMES` are removed. The types agree with TypeTopology's up to
   the order of the constructors of `Bool`.
2. **The inductive-recursive codes of ordinals**
   ([`ir-codes.patch`](../translation/ir-codes.patch), 3 modules:
   `Ordinals.InductiveRecursiveCodesInterpretations`,
   `TypeTopology.CompactTotallySeparatedTypesArticle` and its extended
   abstract). The codes `E` with `Δ : E → Ordᵀ` are an indexed family
   `E' : Ordᵀ → 𝓤₁ ̇`, since AnTT has indexed families and TypeTopology
   uses induction-recursion here. The codes move from `𝓤₀` to `𝓤₁`, so
   `Definition-7-1` is stated at `𝓤₁`. Decided by Martin.
3. **Shulman's splitting construction**
   ([`splitting.patch`](../translation/splitting.patch), 1 module:
   `UF.Size`). Decided by Martin on 2026-12-21.
   `Shulman's-Splitting-Construction` loses its hypothesis `Fun-Ext`,
   and the call `ssc fe ρ` in `retracts-of-small-types-are-small`
   becomes `ssc ρ`. The definition is a statement in `𝓤ω` with a
   hypothesis in `𝓤ω`, which has no rendering at fixed levels, and every
   theorem that uses it assumes `Fun-Ext`.

## Names

- `ℕ`, `succ`, `Nothing`, `Just`, `ℤ` and `negsucc` are given back to
  Agda's `Nat`, `suc`, `nothing`, `just`, `Int` and `negsuc`.
- A module part `Type`, a reserved word of AnTT, is `Type'`, as in
  `Fin.Type'`.
- The negation `¬` of `MGS.MLTT` is the operator `¬◌`.
- `Id-equiv-Action-Iso_prelim` of `Groups.GroupActions` is
  `Id-equiv-Action-Iso-prelim`.

The translator makes further changes by rule, such as `◌` for the places
of an operator where Agda writes `_`.

## Changes to the translator

The translator is Anthropic's `agda2antt`. The patch adds about 14,100
lines to its 38,500, with eleven new passes and three new test
fixtures, and its own 176 tests pass. `translator/CHANGES.md` describes
the 70 changes one by one, with the declarations that called for them.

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
table says otherwise.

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

Three more repairs, `β` and `delete` of `MLTT.List` and `recurs` of
`Ordinals.Fin`, were retired once the translator learned to write those
declarations.

## What is left out

- The formulas of `Various.RootsOfBooleanFunctions`, 61 declarations.
  Their data type `E` is nested, which AnTT does not have. Decided by
  Martin, for now.
- `global-invariance-under-≃-false` of `Various.LawvereFPT` with its two
  where-functions. Its hypothesis takes a function of universes as its
  argument.
- `Question₀`, `Question₀-variation₀`, `Question₀-variation₁`,
  `Question₁`, `of-course` and `positive-answer-to-Question₁` of
  `Lifting.AnAlgebraWhichIsNotAlwaysFree-blackboard`. The first four are
  types with a type in `𝓤ω` as conclusion or as hypothesis, and the last
  two use them.
- The record `propositional-truncations-exist` of `UF.PropTrunc` itself,
  which lives in `𝓤ω`. Its two records over levels,
  `propositional-truncations-exist₁` and `propositional-truncations-exist₂`,
  take its place everywhere and are translated.
