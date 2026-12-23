# Changes to the translator

Every change made to the translator `agda2antt` for this translation, in
the order in which the changes were made, from [TypeTopology](https://github.com/martinescardo/TypeTopology)'s MLTT
modules on 2026-12-19 to the last declarations of [`source/TypeTopology`](../source/TypeTopology/)
on 2026-12-20, and on to the rest of TypeTopology, [`source/deprecated`](../source/deprecated/)
last, on 2026-12-22.
[`agda2antt-changes.patch`](agda2antt-changes.patch) holds them as a
patch, and the translator's own tests, 176 of them, pass with them.

- A hypothesis in Setω, such as `fe : FunExt`, is replaced by one
  argument for each level instance at which the definition uses it,
  computed over the whole call graph by a new pass, `omega.rs`. So `fe :
  FunExt` becomes `fe₀ : FunExt {𝓤, 𝓥}`, `fe₁ : FunExt {𝓤 + 1, 0}` and
  so on. A type former in Setω such as `FunExt` takes the levels it is a
  family over as level parameters, and so does a definition whose
  conclusion is such a type, such as `Univalence-gives-FunExt`. A record
  in Setω, such as `propositional-truncations-exist`, becomes one record
  over levels for each number of levels its fields take:
  `propositional-truncations-exist₁ {𝓤}` holds `∥_∥`, [`∥∥-is-prop`](../html/UF.PropTrunc-Variation.html#479) and
  `∣_∣`, and `propositional-truncations-exist₂ {𝓤 𝓥}` holds [`∥∥-rec`](../html/UF.PropTrunc-Variation.html#1751),
  with the instance of the first record that the type of `∥∥-rec` uses
  as its parameter. Each of these records keeps the parameters of the
  record it comes from, as in `pushout-exists₀ {𝓤 𝓥 𝓦} f g`, and a
  parameter in Setω, such as the `fe` of `general-truncations-exist fe`,
  stands as the instances of it that the record's fields use. A record
  in Setω whose fields take no levels of their own, such as
  `JoinSemiLattice 𝓥 𝓣`, becomes a record in a universe, `Type _`. A
  definition whose value is a record in Setω, such as
  `resizing-truncation fe R`, becomes one definition for each record
  over levels, `resizing-truncation₁` and `resizing-truncation₂`, each
  building that record's fields, and so does an alias of it such as `pt
  = general-truncations-give-propositional-truncations te`. A data type
  declared in a module with hypotheses in Setω, such as [`simple-type`](../html/TypeTopology.SimpleTypes.html#1204) in
  [`TypeTopology.SimpleTypes`](../html/TypeTopology.SimpleTypes.html), whose module takes `fe : FunExt` and `pt :
  propositional-truncations-exist`, has those hypotheses as parameters
  in [Agda](https://agda.readthedocs.io/). Where nothing in the data type uses them, they are taken out
  of it. A hypothesis that the pass cannot place in this way, such as
  the propositional truncation of [`UF.PropTrunc-Variation`](../html/UF.PropTrunc-Variation.html), which is
  used at levels given by a function on universes, keeps the form Agda
  gives it, and its declaration keeps its hole.
- A declaration that takes a function on universes, as
  `general-set-quotients-exist (ℓ : Universe → Universe)` in
  `Quotient.Type` does, has no [AnTT](https://github.com/anthropics/rattle/tree/main/antt) type, since AnTT has no functions on
  levels. TypeTopology applies such a declaration to a few closed
  functions, here `λ 𝓤 → 𝓤` in `set-quotients-exist` and `_⁺` in
  `large-set-quotients-exist`. A new pass, `levelfun.rs`, which runs
  before `omega.rs`, makes a copy of the declaration for each of them,
  `general-set-quotients-exist⁼` and `general-set-quotients-exist⁺`,
  with the function put in, and each call at that function calls the
  copy. The copies' own calls are at closed functions in turn, so the
  general theory over `ℓ`, such as `/-induction`, is copied as far as it
  is used. The dump leaves the record's parameter out of every
  projection, and the pass reads it from the type of the record
  argument. A name for a copy such as `set-quotients-exist` is unfolded
  where it is used, so that a hypothesis `sq : set-quotients-exist` is
  of the copy, and a declaration whose copies stand for it, and that
  nothing else uses, is taken out. The field `/-universality` takes the
  level `𝓦` after the equivalence relation; it takes its levels at the
  front instead, which is where `omega.rs` reads them and where AnTT
  has them, and its calls and record values take their arguments in the
  new order. A record value written with the record's parameters
  before its fields, as the dump writes `large-set-quotients`, loses the
  argument for `ℓ` when it becomes a value of a copy, and a field value
  given as a partial application, as `/ₛ-universality R` in
  [`Quotient.FromSetReplacement`](../html/Quotient.FromSetReplacement.html) is, becomes a λ over all the arguments
  of the field. The same pass copies `global-≃-ap'` of
  [`UF.UniverseEmbedding`](../html/UF.UniverseEmbedding.html) and [`MGS.Universe-Lifting`](../html/MGS.Universe-Lifting.html), which takes a
  function on universes `F`.
- Functions that call each other, each matching an argument on a
  constructor, are written as one `abbrev mutual` block, which AnTT
  checks as one structural recursion. A function of such a cycle with
  one clause that matches no argument on a constructor, as `A n p = p (ε
  n p)` in `TypeTopology.CantorSearch`, has nothing to recurse on, and
  AnTT asks for its body in place of its calls: it is unfolded into the
  other functions of the cycle and declared after them, which here
  leaves [`ε`](../html/TypeTopology.CantorSearch.html#1277) recursive on its own. Two changes in `passed.rs` reach
  [`ℕ-to-ℕ∞-lemma`](../html/TypeTopology.GenericConvergentSequence.html#33882) in [`TypeTopology.GenericConvergentSequence`](../html/TypeTopology.GenericConvergentSequence.html). A
  where-helper that some other module mentions, because Agda's reduction
  left it in a term there, still counts as private to its clause when
  its parent calls it with all of the clause's variables first. And where
  a helper takes the second component of a parent's call whose result is
  a dependent Σ, the whole call is passed, for every helper of the
  parent, since a second component passed by itself would have a type
  that names the parent. The fixture `fixtures/mutual` holds both kinds
  of cycle.
- Agda lets the clauses of a function bind different numbers of
  arguments where the result type is a function type in some cases
  only, as in [`truncated-types-closed-under-Σ`](../html/UF.TruncatedTypes.html#13497) in [`UF.TruncatedTypes`](../html/UF.TruncatedTypes.html),
  whose clause for `succ n` binds two pairs `(x , y)` more than its
  clause for `−2`. AnTT wants every clause to take the same arguments,
  and the record patterns of the longer clause are now bound by a λ on
  the right, as its trailing variables already were. A where-helper's
  call of its parent may pass arguments that only a field of a
  definition by copatterns shows, as `lower-bound-lemma u r n` does in
  [`TypeTopology.ConvergentSequenceHasInf`](../html/TypeTopology.ConvergentSequenceHasInf.html), whose type ends in the
  instance field `a ≼ u`. `passed.rs` reads the type of such a call
  through the field's clause. The fixture `fixtures/uneven` holds both
  shapes.
- A clause that matches a constructor inside a pair is moved to a helper
  that takes the two components, and where the pair comes after the
  arguments that the type names, the helper's type unfolds the
  definitions in the result type. That unfolding now reduces a field of
  a record value, as the order of [`Ωₒ`](../html/Ordinals.OrdinalOfTruthValues.html#6440) in
  [`Ordinals.OrdinalOfTruthValues`](../html/Ordinals.OrdinalOfTruthValues.html)
  is the second component of the pair that defines `Ωₒ`, and a field of
  an instance defined by copatterns, as `underlying-order` of
  `underlying-type-of-ordinal` is, also where that instance's clause
  binds arguments after the field. So `⊥-is-least : is-least Ωₒ ⊥` keeps
  its statement, and its helper `⊥-is-least-split` takes the pair `(refl
  , q)` apart. This settles fifteen declarations of
  [`source/TypeTopology/`](../source/TypeTopology/) and its closure,
  most of them on ordinals, and about 360 that depended on them.
- A universe whose level is left for AnTT to infer is written
  `Type _`, which AnTT accepts in records and `abbrev` definitions.
- A data type imported only because one of its constructors is used is
  left out of a module's imports where another module brings in a name
  spelled the same, as in
  [`MGS.Univalence`](../html/MGS.Univalence.html), which uses the [`𝟙`](../html/MGS.MLTT.html#5814) of
  [`MGS.MLTT`](../html/MGS.MLTT.html) beside the [`⋆`](../html/MLTT.Unit-Type.html#212) of
  [`MLTT.Unit-Type`](../html/MLTT.Unit-Type.html). AnTT accepts one
  import for each name, and this clash alone had stopped 154 of the 258
  modules that UF depends on.
- A clause that matches inside a pair of TypeTopology's own Σ, such as
  `to-×-＝ (refl x , refl y) = refl (x , y)`, moves to a helper that
  takes the two components as separate arguments, as the translator
  already did for Agda's builtin Σ. The translator now recognizes any
  record of two fields shaped like Σ. It also splits a pair that comes
  after the arguments the type names, where the type is a definition
  that unfolds to a Π, as in `pair₀-is-decidable (₀ , x) = …` at
  `each-fiber-of pair₀ is-decidable`: the helper's type unfolds the
  definition, and the function takes the remaining arguments by λ.
- A function that calls itself through its `where` definitions, where
  the type of one of them mentions the function through another, as in
  `subtraction-ℕ₋₂`, whose `p : (m + 1) + k ＝ n + 1` has
  `k = pr₁ IH` and `IH = subtraction-ℕ₋₂ m n o`, gets those definitions
  written out where they are used. The recursive calls then stand in
  the function's own clauses, where AnTT sees that they are
  structural. This settles eight such functions, among them the
  constructions of [`Fin.ArithmeticViaEquivalence`](../html/Fin.ArithmeticViaEquivalence.html).
- A record value whose fields are the projections of one term, such as
  `record { pr₁ = (r).pr₁ ; pr₂ = (r).pr₂ }`, is written as that term,
  `r`, which AnTT's η for records makes the same. Agda writes such
  values for a record pattern and in the solutions it finds for
  arguments of a record type, as in `(p holds , pr₂ p)` for `p : Ω 𝓤`.
  Written as `p`, an equation `p ＝ q` gives AnTT variables to solve.
  This made the helper of [`to-Σ-＝`](../html/MGS.Basic-UF.html#3350) in [`MGS.Basic-UF`](../html/MGS.Basic-UF.html) admitted, and
  with it the three hundred declarations of MGS that depended on it, so
  that every module of MGS in the closure of UF is now admitted whole.
- A pattern-matching λ that matches `refl`, as in `λ {refl → id , id}`,
  becomes a definition by clauses of its own, which takes the endpoints
  of the path as arguments. AnTT solves the endpoints in a clause, and
  solves nothing bound outside an `elim` expression.

- A record whose universe is written through a definition, as
  TypeTopology's `𝓤 ̇` is, gets that definition unfolded in its header,
  because AnTT wants a record's type to be `Type ℓ` as written. Agda
  stores a data type's universe already reduced, so data types needed
  nothing.
- A field opened as `open R {{...}} public` goes by a second name that
  a copattern such as `_<_ {{Strict-Order-ℕ-ℕ}} = _<ℕ_` uses. The
  translator recognized such second names only when Agda had also
  copied a record type, so instances defined this way were left as
  holes.
- A function that matches `refl` inside a pair, as `to-Σ-＝` does with
  `(refl , refl)`, is taken apart into its components when the
  identity type's indices are one variable of `refl` and all but one of
  the indices are variables of the clause that the remaining index does
  not mention. The pair whose components Agda records as determined by
  that match is taken apart first, and a projection of a pair just
  built is reduced, so that the indices come out as variables.
- A where-helper that some call gives too few arguments to reach its
  pair, as when it is handed over as a function value, keeps its
  argument list, and a copy of it is taken apart, as the translator
  already did for functions that other modules may call. This covers
  [`β`](../html/MLTT.List.html#60890) in [`MLTT.List`](../html/MLTT.List.html) as far as the pair goes.
- A call that a where-helper passes back to the function it belongs to
  stays fixed at an argument that the function's result type mentions,
  when the call supplies more arguments than the function's type shows
  as binders, as with TypeTopology's `f ∼ g`. Made general there, the
  passed call applied a function of the abstracted argument to
  arguments typed at the original one ([`h₁`](../html/MLTT.SpartanList.html#9065) in [`MLTT.SpartanList`](../html/MLTT.SpartanList.html)).
- A data type's parameters keep off the names of its constructors'
  hidden arguments. Those names are labels, and a parameter that the
  translator names itself, such as the unnamed instance argument of
  `_is-in_` in [`MLTT.Vector`](../html/MLTT.Vector.html), would otherwise capture a constructor's
  `{x : X}`.

- A function that matches a pair under a constructor, as in `inr (r ,
  l)`, keeps its argument list and gets one clause for each constructor
  of that argument's data type, each calling a new function that takes
  the constructor's arguments, the pair among them as its components.
  A new function of the same shape is split in its turn. Where-helpers
  are split the same way, and so is a pair left under a constructor
  once the pairs at a function's own arguments are taken apart, as in
  [`γ₆`](../html/Ordinals.Closure.html#189121) of [`Ordinals.Closure`](../html/Ordinals.Closure.html). Where a function has both kinds of pair,
  it is split at the constructor first. The types of the new functions
  are read through projections of record values and through fields of
  instances defined by copatterns, and a record value matched against
  a variable is matched by η.
- A function whose clauses differ at a pair's argument in a way that an
  earlier argument's constructors sort out, as `ℓ Z ⋆ = ₀` and `ℓ (S b)
  (inl ⋆ , x) = ℓ b x` in
  [`Ordinals.BrouwerCodesDiscreteAndCompactInterpretations`](../html/Ordinals.BrouwerCodesDiscreteAndCompactInterpretations.html), where only
  the case `S b` makes the argument a pair, is split at that earlier
  argument first. Where the function calls itself, the new functions are
  registered as its helpers, and `passed.rs`, run again after the record
  arguments are taken apart, passes those calls in from the function's
  own clauses, where AnTT sees that they are structural. Clauses that
  bind different numbers of arguments are first brought to the same
  number, the shorter ones taking the extra arguments when the type has
  binders for them. A pair whose type is a record only once an earlier
  argument is matched, as the pair `(refl , u)` of type `w ＝ʷ t` in
  [`W-centrality`](../html/W.Properties.html#37743), which is a Σ once `w` and `t` are `ssup`s, is reached
  by splitting at that argument first. This settles the Brouwer codes
  and [`W.Properties`](../html/W.Properties.html).
- A function that calls itself directly can now have its clauses moved
  to a copy, which then calls the function back. The function's one
  clause is written out in the copy, so that the copy calls itself.
- The option `--let-antt-judge-matches` keeps a split where the
  translator cannot predict whether AnTT accepts the matches that
  remain, and leaves the verdict to AnTT. VibeTopology is translated
  with it. With it the hand override for
  [`β`](../html/MLTT.List.html#60890) in
  [`MLTT.List`](../html/MLTT.List.html) is no longer needed.
- A new pass, `dots.rs`, moves a dotted argument of a record type that
  Agda solved from variables bound at later arguments after those
  variables, since AnTT solves a dotted variable only from variables
  bound before it. The function keeps its signature and calls a copy
  with the arguments in the new order, for functions of one clause and
  of several alike.
- A call that gives the first levels of a definition only, as Agda's
  module applications often do, gets `_` for the others, `{𝓥, _, _}`,
  since AnTT takes the levels of a call all together.
- A module copy applied short of a level that no universe among its
  binders determines is written out, so that AnTT has that level, as
  for the copies of `ainjective-type`.
- The pattern `⋆` of TypeTopology's unit type, a record with no
  fields, is written `_`.
- An inline pattern-matching λ that splits its first argument and binds
  variables after it is written `λ x̄. elim [ c ↦ λ ȳ. e ]`, so that each
  case has its own goal. One that matches `refl`, given unapplied as a
  constructor's argument whose type is known, as in `inl (λ {refl → a
  refl})`, becomes a definition by clauses, as such a λ already did
  elsewhere.
- Agda writes the clause of a module copy with its levels only, `copy
  fe 𝓤 = original 𝓤`, and leaves the other arguments out. Where a
  hypothesis in Setω among those arguments goes because the original
  uses it at no level, `omega.rs` now binds it in the copy's clause
  first. This settles `ainjectivity-of-Lifting` in
  [`InjectiveTypes.Blackboard`](../html/InjectiveTypes.Blackboard.html).
- A name for a projection applied to a pair, with arguments that Agda
  left unknown, as `⟨ x , s ⟩` with `⟨_⟩ = pr₁` in the type of `γ` in
  [`UF.SigmaIdentity`](../html/UF.SigmaIdentity.html), is written as the component, Agda's normal form,
  since AnTT cannot solve those arguments from the pair.
- A natural number literal above 64 is written as AnTT's numeral, which
  AnTT reads at the type expected as that many successors of zero. The
  examples of [`TypeTopology.CantorSearch`](../html/TypeTopology.CantorSearch.html), such as `κ₁-example 100000 ＝
  ₁` proved by `refl`, are admitted.
- The fixture `fixtures/pairs` holds pairs under constructors and a
  dotted argument of a record type that moves after the variables of
  its value.
- A constructor field whose type is a record over the data type being
  declared, as `ν : Σ E'` in the indexed family that encodes
  TypeTopology's inductive-recursive codes, becomes one field for each
  field of the record, `ν-pr₁ : Ordᵀ` and `ν-pr₂ : E' ν-pr₁`, since AnTT
  has the data type only at the end of a field. Every application and
  every pattern of the constructor takes the components. This is a new
  pass, `nested.rs`.
- A data type whose hypotheses in Setω are all parameters, as `fe :
  FunExt` of `E'`, has them replaced by their instances at the levels
  used, together with its constructors, as `omega.rs` already did for
  functions.
- Functions defined by recursion together, where the type of one names
  another, as `ι : (ν : E) → ⟨ Δ ν ⟩ → ⟨ Κ ν ⟩` names `Κ` and the clause
  of `Κ` for `⌜Σ⌝` uses `ι`, become one function into a Σ type whose
  clauses give their values together, and each of them becomes a
  projection of it. The equations of their clauses still hold by
  computation. This is the usual way of writing a small
  induction-recursion in type theory, and a new pass, `tuple.rs`. For
  it, the record arguments of the functions of a mutual block that
  match alike are taken apart together.
- A function that matches a constructor of an indexed family whose
  indices are variables bound at earlier arguments, and then a pair, as
  `ℓ` does, gets one new function for each constructor, which leaves
  the index out and reads it as the constructor's value for it.
- A function of one clause that matches nothing is written out in a
  cycle with a copy also where it is applied to fewer arguments than its
  clause binds, as a λ of the rest. Clauses that bind different numbers
  of arguments are evened out before a copy is made, and a private
  helper with a dot pattern inside its pair gets a copy. Two calls of a
  function passed in to its where-helpers are one argument when they are
  the same call, whatever spelling of its type each place gives, and a
  call that is an earlier one at other values, as `Κ-agreement (b (pr₁
  w))` is `λ n → Κ-agreement (b n)` at `pr₁ w`, is the earlier argument
  applied to those values.
- Where a function by clauses is computed to read a type, as for the
  argument of a local function whose type is a pair only once `Κ` has
  been computed, an argument that a constructor's pattern meets is
  computed first, and a dot pattern matches whatever stands there.
- A parameter in `𝓤ω` that a data type never uses, such as the module
  parameters `ua` and `pt` of [`is-decreasing`](../html/Ordinals.Exponentiation.DecreasingList.html#7393) in
  [`Ordinals.Exponentiation.DecreasingList`](../html/Ordinals.Exponentiation.DecreasingList.html), is taken out of the
  constructor terms as well as out of the data type, its constructors'
  types and its mentions, since the dump writes a constructor term with
  the parameters first.
- Data types whose constructors name each other, as `S-edge` and
  `R-edge` of `Groups.ModularGroup.Type`, are written as one `mutual`
  block.
- A pair made of the variables of a pair pattern that stands under a
  data constructor's pattern, as `(a' , b')` in a clause that matches
  `(a , b) ∷ (a' , b') ∷ l`, is written as the pattern's variable, so
  that AnTT sees that a recursive call on `(a' , b') ∷ l` is on part of
  the pattern. A pair pattern that is a whole argument keeps the pair
  written out, as the fixture `agda2antt-slips` of AnTT records.
- A new pass, `generalize.rs`: a function that recurses on its last
  argument, an accessibility proof whose index is computed from earlier
  arguments, as `is-accessible _<_ (f x)`, becomes one clause that calls
  a new function, which takes the index as a variable `v` and the
  equation `v ＝ f x` matched with `refl`, as AnTT's own message advises.
- A function that calls itself and matches a pair pattern under a
  constructor, as `normalize-list ((inl ⋆ , b) ∷ l) = normalize-list l`
  in [`Ordinals.Exponentiation.RelatingConstructions`](../html/Ordinals.Exponentiation.RelatingConstructions.html), is now split at
  that constructor too, and its calls in the new functions are passed
  in from its own clauses. In each new function the constructor's
  arguments that every clause binds by a variable, as `l` here, come
  first, and so does their place in each clause's telescope, so the
  call passed in is the structural call `normalize-list xs`.
- A new pass, `implicit.rs`: an application of a function whose value
  is a type and whose one clause returns a hidden argument, as
  `type-of IH` and `codomain f`, is written as that argument. A
  where-function whose type is `type-of IH` then no longer looks as if
  it called the function it belongs to, which IH calls.
- A new pass, `undot.rs`, which `passed.rs` calls for a group it would
  otherwise leave as holes: a where-function's clause with dot patterns
  among its leading arguments, as `γ (inl refl)` of [`Church-Rosser⋆`](../html/Relations.ChurchRosser.html#6279) in
  [`Relations.ChurchRosser`](../html/Relations.ChurchRosser.html), gets variables there, the binding of the
  dotted variable inside `refl` becomes the dot, and the group is tried
  again. This admits the 74 declarations of [`Groups.Free`](../html/Groups.Free.html) that rest on
  [`from-∿`](../html/Relations.ChurchRosser.html#11723).
- A new pass, `unfold.rs`: a call of a function by itself at
  constructors that select, with certainty, a clause without recursion
  is written as that clause's right-hand side, as `w ₀` in the clause
  for `w ₁` in [`Ordinals.IdentifyingEquivalentOrdinals`](../html/Ordinals.IdentifyingEquivalentOrdinals.html), which AnTT
  would read as a call that is not structural.
- In `omega.rs`, a name for a record in `𝓤ω`, as `set-quotients-exist`
  and `Definition-2-16` of
  [`TypeTopology.CompactTotallySeparatedTypesArticle`](../html/TypeTopology.CompactTotallySeparatedTypesArticle.html),
  is made one name for each record over levels that renders the record,
  and a definition whose value is such a record and whose clause leaves
  out its last arguments, as `Prose-set-replacement-and-quotients`,
  binds them and gets its parts like the other definitions of this kind.
  Nothing then uses the declarations in `𝓤ω`, which are taken out, each
  being rendered by its family over levels. With this, every declaration
  of [`source/TypeTopology`](../source/TypeTopology/) and of everything
  it uses is admitted.

The copy for a where-helper handed over as a function value also
applies to `handed` in the translator's fixture `uncurry-left-alone`,
whose test expected a hole there, and the copy for a function that calls
itself applies to `both-ways` there. The test and the fixture's
description now expect the copies, which AnTT admits. In the same
fixture, `cyc` calls itself through a where-helper of one clause, which
is now written out in the cycle, so what keeps `cyc` as Agda has it in
the test is its match on `refl`; with `--let-antt-judge-matches` it gets
a copy, which AnTT admits.

The changes made since, for [`source/Ordinals`](../source/Ordinals/):

- The families over functions on universes are completed
  (2026-12-21). Once the calls ask for no more copies, every declaration
  over a function on universes is copied at each closed function that
  the library applies such declarations to, so that the free groups of
  [`Groups.Free`](../html/Groups.Free.html), which take `ℓ` as a module parameter, are present at
  `λ 𝓤 → 𝓤` and at `_⁺` as a whole. An original is taken out unless a
  declaration that stays mentions it, so that originals that mention
  only each other go together. And Agda writes the copies of a module
  applied to only some of its parameters with fewer patterns than
  their types have binders, the rest being taken by the function that
  the body returns; where the function on universes lies past the
  patterns, the body now takes the arguments up to it and applies the
  old body to them and to the function. With these, the closure of
  Ordinals and Groups went from 11,696 to 11,872 admitted declarations,
  that of UF from 7,560 to 7,744, and that of [`source/TypeTopology`](../source/TypeTopology/)
  gained 43 copies, all admitted.
- The pass that moves a dotted argument of a record type after the
  variables of its value reads the argument's type through fields of
  record values too, so that an argument of type `⟨ ℕ∞ₒ ⟩`, which is
  `ℕ∞`, moves as one of type `ℕ∞` does (2026-12-21). This completes
  [`Ordinals.Limit`](../html/Ordinals.Limit.html).
- A clause with a plain variable at a record argument that the other
  clauses match inside, as `f₀ [] p = []` beside `f₀ (a , b ∷ l) (δ , (p
  ∷ ps)) = …` in
  [`Ordinals.Exponentiation.Grayson`](../html/Ordinals.Exponentiation.Grayson.html),
  now has the variable read as the record's pattern of variables, one
  for each field, and its uses as the constructor applied to them, so
  that the record is taken apart as in the other clauses (2026-12-21).
- A record value whose fields are the variables of a record pattern
  that stands under a constructor's pattern is printed as that
  pattern's variable, as before, now also where the record pattern is
  nested, as `((a' , p') , b')` in [`Ordinals.Exponentiation.Grayson`](../html/Ordinals.Exponentiation.Grayson.html).
  A recursive call at `((a' , p') , b') ∷ l` is then a call at `r' ∷ l`,
  which AnTT reads as a part of the clause's pattern (2026-12-21).
- A private helper whose record pattern cannot be taken apart in place,
  because the record's type computes only once an earlier argument is
  matched, is split at that argument first, as a function that other
  files may call already was (2026-12-21). This gives [`σ`](../html/Ordinals.BrouwerCodesVariationInterpretations.html#34289) in
  [`Ordinals.BrouwerCodesVariationInterpretations`](../html/Ordinals.BrouwerCodesVariationInterpretations.html), whose pair has type
  `⟨ Κ ν ⟩`, a `Σ` only for `ν = Add ν μ`, `Mul ν μ` and `L ν`.
- A definition whose value is a record in `𝓤ω`, which `omega.rs`
  replaces by parts, one for each record over levels, now stands for
  its parts throughout (2026-12-21): a part calls the corresponding
  part of the definition it delegates to by name, the analysis reads
  the definition through its parts' needs, a field projected from its
  value goes to the part by name, also at no levels, and the
  definition's own value, which AnTT has no type for, stays as it was
  without leaving its hypotheses whole in every caller. This completes
  the free-group corollaries and theorems in [`Groups.Free`](../html/Groups.Free.html), the
  modules `Quotient.*`, [`Groups.Large`](../html/Groups.Large.html) and [`Ordinals.BuraliForti`](../html/Ordinals.BuraliForti.html).
- A function beside the definition that calls it, in the same anonymous
  module and not named under it, now counts as its sibling when
  something else calls it too (2026-12-21). The where-functions
  `lemma-η` and [`lemma-θ`](../html/Groups.ModularGroup.Twist.html#17529) of [`Groups.ModularGroup.Twist`](../html/Groups.ModularGroup.Twist.html), and `hmap-η`
  and [`hmap-θ`](../html/Groups.ModularGroup.UniversalProperty.html#3472) of [`Groups.ModularGroup.UniversalProperty`](../html/Groups.ModularGroup.UniversalProperty.html), each call
  the other over `S-edge` and `R-edge`, and are now a mutual block, as
  `twist-η` and [`twist-θ`](../html/Groups.ModularGroup.Twist.html#1056) already were.
- A helper's own variable at an argument where the definition it calls
  matches now goes to AnTT whenever the call passes something other than
  the helper's own variables at another such argument, where the
  recursion may go down (2026-12-21). In [`chain-lemma←`](../html/EGroups.Reduction.html#136838) of
  [`EGroups.Reduction`](../html/EGroups.Reduction.html), the where-function [`γ`](../html/EGroups.Reduction.html#64378) rebinds `c` by matching
  `refl` and calls `chain-lemma← (reduct s r) t n c` from the clause at
  `succ n`, which goes down on `n`. This completes [`EGroups.Reduction`](../html/EGroups.Reduction.html).
- A hand repair's edges in the order of declarations follow its text
  where they close a cycle (2026-12-21): an edge of Agda's to a function
  that the repair does not cite is dropped when that function depends
  on the repaired one. The repair of `M-centrality-split` in
  [`Iterative.Multisets`](../html/Iterative.Multisets.html) calls itself and no longer [`M-centrality`](../html/Iterative.Multisets.html#21036) as
  Agda's clauses do, so `M-centrality-split` comes first and
  `M-centrality`, which calls it, after it.
- A name for a record in `𝓤ω` that takes the record's parameters, as
  `Definition-7-2 = good-freely-generated-group-exists` in
  [`Groups.MoreGroupsArticle`](../html/Groups.MoreGroupsArticle.html), is now made one name for each record over
  levels, as a name for a record without parameters already was
  (2026-12-21): `Definition-7-2₀ {𝓤 𝓥 𝓦} A` is
  `good-freely-generated-group-exists₀ {𝓤, 𝓥, 𝓦} A`, and
  `Definition-7-2₁` takes the further level `𝓥'` of the field
  `universality` and a value of the first.
- A where-function that mentions the definition it belongs to at the
  variables it shares with that definition's clause, through a field
  that the definition gives by a copattern clause without mentioning
  itself, now has the field read off, as that is no call (2026-12-21).
  The type of [`lem·0`](../html/Various.CantorTheoremForEmbeddings.html#3863) in [`Various.CantorTheoremForEmbeddings`](../html/Various.CantorTheoremForEmbeddings.html) mentions
  `pr₁ retr-has-section U`, which is `ϕ U` by the clause
  `pr₁ retr-has-section U = ϕ U`. This completes
  [`Various.CantorTheoremForEmbeddings`](../html/Various.CantorTheoremForEmbeddings.html).
- Dot patterns among a where-function's leading arguments that name
  variables bound inside a matched constructor, where they stand among
  the variables of the clause it belongs to, are now written as those
  variables before the recursive calls are passed in, as they already
  were as a last resort (2026-12-21). In
  [`γ`](../html/Various.RootsOfBooleanFunctions.html#2938) of
  [`ε-is-roots-lower-bound`](../html/Various.RootsOfBooleanFunctions.html#21381)
  in
  [`Various.RootsOfBooleanFunctions`](../html/Various.RootsOfBooleanFunctions.html),
  Agda binds `n` inside the pattern `_,_ {n} ₀ xs`, and the call passed
  in now keeps `n` fixed and goes down on it. This gives
  `ε-is-roots-lower-bound`,
  [`ε-is-upper-bound-of-roots-lower-bounds`](../html/Various.RootsOfBooleanFunctions.html#18090),
  [`ε-is-roots-infimum`](../html/Various.RootsOfBooleanFunctions.html#21877)
  and
  [`𝟚^n-has-inf`](../html/Various.RootsOfBooleanFunctions.html#23344).
- A new pass, `inner.rs`, makes the records in `𝓤ω` that hold other
  records in `𝓤ω` flat, before `omega.rs` divides them over levels
  (2026-12-21). The field `sys : Has-Id-Sys A a fam` of `Id-Sys` in
  [`UF.IdentitySystems`](../html/UF.IdentitySystems.html) becomes the fields `sys-ctr`, `sys-ind` and
  `sys-ind-β`, with their levels first, and `push-ex` of
  `pushouts-exist` in [`UF.Pushouts`](../html/UF.Pushouts.html), which gives a record for each span,
  becomes five fields in the same way. The old field stays as the
  definition that builds the inner record from the new fields. A name
  for a function type into such a record, `Unbiased-Id-Sys`, is written
  out where it is used, and a definition given by copattern clauses
  whose value is such a record, as `id-sys`, `pair-id-sys` and
  `＝-id-sys`, becomes one definition for each field together with the
  record value that they make.
- In `omega.rs`, a definition whose value is a record in `𝓤ω`, passed
  as an argument at no levels, is now passed as its part over no levels,
  where the call named the whole definition (2026-12-21). And records in
  `𝓤ω` with no use left are taken out repeatedly, since one of them may
  be the only use of another, as `pushouts-exist` was of
  `pushout-exists`.
- A module whose name AnTT reads as one word with its brackets, as `[a]`
  in [`UF.IdentitySystems`](../html/UF.IdentitySystems.html), now has its `use` line where its names are
  written `[a].fam` (2026-12-21).
- An argument that `refl` solves by variables bound after it is now
  moved after them also where Agda writes the solved argument as a
  record of dots, and where its type is a function type into a record,
  as `𝓟 X = X → Ω` (2026-12-21).
  [`f`](../html/Lifting.UnivalentWildCategory.html#27357) in
  [`Lifting.UnivalentWildCategory`](../html/Lifting.UnivalentWildCategory.html)
  matches `(x , refl)`, which solves `l : 𝓛 X`, written by Agda as `(.𝟙
  , .(λ _ → x) , .𝟙-is-prop)`. This gives `f` and the 12 declarations
  that rest on it, eight of them in
  [`InjectiveTypes.CharacterizationViaLifting`](../html/InjectiveTypes.CharacterizationViaLifting.html).
- A function passed short of its hidden arguments is given the λs over
  them also where the type of the function that receives it is a name
  for a function type, as `implicit-DN-funext 𝓤 𝓥` is for the type of
  `implicit-dfunext fe` (2026-12-21). This gives [`∣-round-trip`](../html/InjectiveTypes.Algebra.html#88374) in
  [`InjectiveTypes.Algebra`](../html/InjectiveTypes.Algebra.html) and with it
  [`Theorem-ainjective-structure-≃-aflabby-structure-for-sets-`](../html/InjectiveTypes.Algebra.html#97300).
- A record in `𝓤ω` built in place as an argument now becomes a
  definition of its own over the variables in scope, which `omega.rs`
  then divides over levels (2026-12-21, in `inner.rs`). Agda leaves out
  a constructor's parameters, so they are read off the type of the
  function that receives the record.
  [`NotionsOfDecidability.QuasiDecidable`](../html/NotionsOfDecidability.QuasiDecidable.html)
  passes the record `quasidecidable-propositions is-quasidecidable …` in
  this way to its module `hypothetical-quasidecidability`. This gives
  `quasidecidable-closed-under-Σ`, the binary meets that rest on it and
  `free-σ-suplat-on-one-generator-exists`.
- A record in a universe whose parameters include hypotheses in `𝓤ω`,
  as `is-small-basis` in [`DomainTheory`](../html/DomainTheory.html), which takes `pt`, is now
  treated as `omega.rs` treats a data type, with its constructor and its
  fields (2026-12-21). Before, the pass overflowed its stack on these
  modules; now it takes 19 seconds.
- A copy of a function with a hypothesis in `𝓤ω` that leaves out its
  last arguments now binds them, as `open Joins (…)` in [`Locales.Frame`](../html/Locales.Frame.html)
  makes for its operations (2026-12-21, in `omega.rs`).
- Agda's records of generalized levels, `GeneralizeTel`, become hidden
  level arguments named after their fields, in binders, projections,
  calls and clause patterns (2026-12-21, new pass `gentel.rs`).
  [`Locales.Frame`](../html/Locales.Frame.html) generalizes its levels, so this gives about 2,100
  declarations of [`Locales`](../html/Locales.html).
- A record pattern at the top of a clause is written as its variable
  where a later argument has a type that depends on another later
  argument, or the result type does (2026-12-21, in `emit/decl.rs`).
  This is what AnTT's recursion check needs in `lemma` of
  [`Locales.PatchLocale`](../html/Locales.PatchLocale.html), whose argument `is` ranges over the indices of
  `𝒦`.
- `passed.rs` reads the type of a function through one more kind of
  unfolding: a function of one clause whose patterns are variables and
  constructors, at arguments that unfold to those constructors, or, for
  a record's constructor, at any argument, through its projections
  (2026-12-22). A projection is left as it is at a value that is no
  constructor, and one reading of a type unfolds at most 200 times. This
  gives the types of `𝜸₀-is-upwards-closed`, `𝜸-below-𝜸₁` and
  `𝔡𝔦𝔯-prenuclei` in [`Locales`](../html/Locales.html), whose where-functions are passed more
  arguments than their types showed before.
- `copies.rs` compares levels by their normal form, each variable with
  its largest successor and a constant absorbed by a larger one
  (2026-12-21). This resolves the copies `𝒪ₛᴿ` and
  `is-small-compact-basis` in [`DomainTheory.Bilimits.Dinfinity`](../html/DomainTheory.Bilimits.Dinfinity.html).
- The leading arguments that Agda leaves out of a call of a function it
  treats like a projection are now given back in two more cases
  (2026-12-22, in `params.rs`): where the type of the principal argument
  shows only some of them, by their positions there, as for
  `SmallPatchConstruction.ℬ` called from [`Locales.PatchProperties`](../html/Locales.PatchProperties.html); and
  where the principal argument is a record constructor whose parameters
  the types of its field values show, as `funᵈ _ _ _ _ (record { h = … ;
  h-is-homomorphism = ϑ })` in `Locales.DistributiveLattice.Homomorphism`,
  where Agda split a variable into a record pattern.
- A record in Setω whose groups of fields by number of levels would use
  each other is split in the order of its fields instead (2026-12-22, in
  `omega.rs`). A field that uses a field of a group of as many levels or
  more goes into a group of more levels than any it uses. So `Monad⁼` of
  [`MonadOnTypes.Definition`](../html/MonadOnTypes.Definition.html), where `ext-η` uses `ext` at `(𝓤, 𝓤)` and
  `ext` uses `functor` at `𝓤` and `𝓥`, becomes three records over
  levels, and so do `Monad⁺` and the relative monads.
- A definition of one clause whose value is a universe, such as
  `type-of`, is written out as the argument it returns, as a universe
  itself already was (2026-12-22, in `implicit.rs`). This removes
  apparent cycles between where-functions whose types say `type-of γ`,
  as in `Fin-argmin` of [`Games.ArgMinMax`](../html/Games.ArgMinMax.html).
- A function that Agda treats like a projection binds its leading λs
  over levels on the left (2026-12-22, in `eta.rs`), as `functor-map =
  gen-functor-map` of `Categories.Notation.Functor`.
- A definition of a level is applied to the arguments past its patterns
  when a level is evaluated (2026-12-22, in `omega.rs`), so that `ℓᵀ 𝕋
  𝓤` with `ℓᵀ = ℓ` reads as a level.
- A function on universes that is closed except for some levels, such
  as `λ 𝓤 → 𝓦₀ ⁺ ⊔ 𝓤 ⁺ ⊔ 𝓤`, at which `𝕁-transf⁺` of [`MonadOnTypes`](../html/MonadOnTypes.html)
  builds its monad, gets copies of its own (2026-12-22, in
  `levelfun.rs`). The function is split into the part free of its
  argument and the rest; the copies, named with the suffix `ᵖ`, as
  `Monadᵖ⁼`, take that part as a level, and a call passes it.
- A field of a record value in Setω that is a function with hypotheses
  in Setω applied to too few arguments, as `functor = JT fe 𝕋 R`, binds
  the rest (2026-12-22, in `omega.rs`).
- A record value written with the record's parameter takes the copy that
  the parameter names, as a call does, and where a type names several
  copies of one record, the record values of the body take the copy of
  the result type (2026-12-22, in `levelfun.rs`). With this `𝕁-transf⁼`
  builds a `Monadᵖ⁼`.
- The module of a file is learned first from the names in it whose
  spelling shows it (2026-12-22, in `names.rs`). Agda spells the fields
  that `open 𝟙-Σ-structure ρ` brings into
  [`Games.FiniteHistoryDependentRelativeMonadic`](../html/Games.FiniteHistoryDependentRelativeMonadic.html) as `_.𝕊` and `_.⟨_⟩`,
  and the first of them met had sent the whole file to a module named
  `Unknown`. A record value may also carry fewer parameters than its
  record has (in `omega.rs`), as the copy `freeᵖ⁼` does.
- A hypothesis over levels may have its levels after other binders
  (2026-12-22, in `omega.rs`), as `ext-const 𝕋`, which is `{𝓤} {X : 𝓤
  ̇} → ext-const' 𝕋 X` with `ext-const'` quantifying over `𝓥`. It is a
  family over `𝓤` and `𝓥`, and a use `ϕ {𝓤} {X} {𝓥} {Y} u t` is its
  instance at `(𝓤, 𝓥)` applied to `X`, `Y`, `u` and `t`. Passed on
  whole, such a hypothesis is its instance at the levels that the callee
  asks for.
- A hand repair may drop a generated declaration whose name another hand
  repair of the same module declares anew (2026-12-22, in
  `emit/modules.rs`), as for a member of a recursive group that the
  repair of another member defines afresh.
- A new pass, `modparams.rs` (2026-12-22): Agda leaves a module's own
  parameters out of the calls inside the module, as unknown visible
  arguments, which the translation wrote `_`. Where the callee's binder
  is visible and named, and the caller has a variable of that name whose
  type has the same head, never a universe or a level, the argument is
  that variable. This gives `pt` to
  `duploid-structure.A-has-shifts₁ _ (𝓓).pr₁ (𝓓).pr₂ A` in
  [`Duploids.Duploid`](../html/Duploids.Duploid.html), and, read in the types of declarations too, `O` to
  `q' _ Xt nt q` in [`Games.AlphaBeta.Article`](../html/Games.AlphaBeta.Article.html). A hypothesis in Setω,
  such as `pt` or `fe`, is left unknown in this first reading, since
  omega.rs puts the right instance in place of an unknown argument and
  cannot place a variable. The pass reads the library a second time
  after omega.rs, when such a hypothesis has become its instances, and
  then writes an instance where it is the caller's only instance of that
  record, which makes it the one the call needs. This is what gives
  `pt` to `Duploids.Duploid`, as `propositional-truncations-exist₁ {𝓤 ⊔
  𝓥}`.
- A definition by cases is unfolded where its arguments settle the
  clause (2026-12-22, in `emit/mod.rs`), an argument at a constructor
  pattern being unfolded first. The hidden binders of a lemma given
  short of them, where `_≡_ {σ ⇒ τ}` of
  [`EffectfulForcing.Internal.ExtensionalEquality`](../html/EffectfulForcing.Internal.ExtensionalEquality.html) expects them, are
  found in this way and bound by λs, as in `(λ x₁ x₂. e7 A σ {Γ = Γ} a b
  n s {i = x₁} {j = x₂})`, for `e2`, `compute-Rec-Succ2` and
  [`⟦⌜Rec⌝⟧-aux`](../html/EffectfulForcing.Internal.Correctness.html#49969) of [`EffectfulForcing.Internal.Correctness`](../html/EffectfulForcing.Internal.Correctness.html).
- With the environment variable `AGDA2ANTT_CYCLIC_BODIES` set, the
  members of a recursive group that AnTT would not accept are printed
  with their clauses as Agda has them, rather than as holes (2026-12-22,
  in `emit/decl.rs`). AnTT refuses them, and the text is the starting
  point of a hand repair.
- `passed.rs` reads a field off in the clauses of a definition by
  copatterns itself, as it already did in its where-functions
  (2026-12-22). In
  [`left-unitor-inverse`](../html/deprecated.Categories.NaturalTransformation.html#26204)
  of
  [`deprecated.Categories.NaturalTransformation`](../html/deprecated.Categories.NaturalTransformation.html),
  the clause for the field `ax` states its equation with `nat-transf.str
  (left-unitor-inverse …) A`, the field that the clause for `str` gives
  as `𝓓.idn (F.ob A)`. This is no recursion, but AnTT would read the
  call as one. Where the clause that gives the field mentions neither
  the definition nor anything of its own, the field is now read off from
  it. The record argument of the projection is found by its value, since
  a parameter of the record taken out of its calls, as omega.rs takes
  out a hypothesis in Setω, moves it. This admits the six natural
  transformations
  [`left-unitor`](../html/deprecated.Categories.NaturalTransformation.html#2278),
  [`right-unitor`](../html/deprecated.Categories.NaturalTransformation.html#61640),
  [`associator`](../html/deprecated.Categories.NaturalTransformation.html#9956)
  and their inverses, and what rests on them.
- `levelfun.rs` copies a declaration that takes several functions on
  levels at any mix of closed and open ones (2026-12-23). Before, a
  call at a function with a free part, such as λ 𝓤 → 𝓤 ⁺ ⊔ 𝓦₀, got
  its copy only when the declaration took a single function on levels.
  `path-sequenceₛ` of `Games.FiniteHistoryDependentRelativeMonadic`
  takes two, the function of the monad of its module and that of its
  own monad, and `sequenceᴶᵀ` calls it with the first at `_⁺` and the
  second at the function of the J-transformer of that monad, an open
  one. The copies of module applications in `Groups.Free` take two in
  the same way. A closed function is now put in and taken out of the
  calls, as before, and an open one keeps its binder, now of its part,
  a level. A copy at different functions takes the suffixes of all of
  them, as `path-sequenceₛ⁼ᵖ⁼`. This admits 274 declarations: 180 of
  the Games module, 84 of `Groups.Free` and 10 of
  `Groups.MoreGroupsArticle`.
- `levelfun.rs` puts the free part of an open function in inside a
  universe too, and binds it by a pattern in a definition whose clause
  has none (2026-12-23). The level of a universe is not reached by the
  pass that rewrites terms, so in the copies of `q` of
  `UF.UniverseEmbedding` and `MGS.Universe-Lifting` at open functions
  the function stayed applied inside `𝓤 ⊔ ℓ 𝓥 ̇`. And
  `Definition-2-4 = general-set-quotients-exist` of
  `Groups.MoreGroupsArticle` has a clause without patterns, so its open
  copy bound the part by a λ, which was left checked against a universe
  once the level went to the front of the signature.
