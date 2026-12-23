# Highlights

The important steps of the translation of
[TypeTopology](https://github.com/martinescardo/TypeTopology) into
[AnTT](https://github.com/anthropics/rattle/tree/main/antt), 19 to 21
December 2026. The full account is
[`how-it-was-done.md`](how-it-was-done.md).

1. **Built-in types.** TypeTopology binds [Agda](https://agda.readthedocs.io/)'s built-in notions to its
   own `ℕ`, `Bool`, `List`, `Maybe` and `ℤ`, and the translator's
   reflection needs Agda's own.
   [`builtins.patch`](../translation/builtins.patch) makes them Agda's,
   under TypeTopology's names.
2. **MLTT first.** Three small translator changes took the MLTT
   modules from 281 admitted declarations to 615, and hand repairs of
   recursion through where-helpers completed them: 660 of 660.
3. **The universe `𝓤ω`.** AnTT has prenex levels only. By Martin's
   choice, each hypothesis in `𝓤ω`, such as `fe : FunExt`, becomes one
   argument for each level instance used, and a record such as
   `propositional-truncations-exist` becomes records over levels
   (`omega.rs`). Every assumption stays visible in the type of the
   theorem that uses it.
4. **Functions on universes.** A declaration over `ℓ : Universe →
   Universe` is copied for each function TypeTopology applies it to
   (`levelfun.rs`).
5. **Two single fixes with large effects.** An import clash had kept
   154 of the 258 modules of the closure of UF from being checked, and
   writing a record value made of the projections of one term as that
   term admitted 300 declarations of MGS.
6. **Recursion as AnTT wants it.** Functions that call each other
   become one mutual block, and a where-helper's call of the function
   it belongs to is made in the function's own clause and passed in,
   where AnTT sees that it is structural.
7. **Pairs.** AnTT's record patterns bind variables only, so a function
   that matches inside a pair, even under a constructor, is split into
   functions that take the components.
8. **`mult-commutativity`.** Agda accepts it by size-change
   termination. The hand repair is a new proof by structural recursion,
   on which everything using commutativity of multiplication rests.
9. **Induction-recursion.** By Martin's decision the codes of
   [`Ordinals.InductiveRecursiveCodesInterpretations`](../html/Ordinals.InductiveRecursiveCodesInterpretations.html) became an indexed
   family ([`ir-codes.patch`](../translation/ir-codes.patch), moving
   them to `𝓤₁`), and mutually defined functions became one function
   into a Σ type (`nested.rs`, `tuple.rs`).
10. **First installation.** The closure of [`source/TypeTopology`](../source/TypeTopology/) at
    11,380 of 11,388 admitted, with 10,025 declarations installed in
    VibeTopology.
11. **Ordinals and Groups begun.** Recursion on accessibility proofs
    with computed indices (`generalize.rs`), eight hand repairs for the
    decreasing lists of the exponentiation of ordinals, and the free
    groups of [`Groups.Free`](../html/Groups.Free.html) (`implicit.rs`, `undot.rs`, `unfold.rs`).
12. **A deletion, and its recovery.** [Claude](https://www.anthropic.com/claude) deleted the translator's
    source through a symbolic link. It was restored from a Time Machine
    snapshot, and the rebuilt translator was identical byte for byte to
    the one before.
13. **[`source/TypeTopology`](../source/TypeTopology/) complete.** Names of records in `𝓤ω` and
    definitions that leave out their last argument were given families
    over levels too: 11,389 of 11,389 admitted, and the library of
    10,034 declarations in 336 modules installed, all admitted, on 8
    hand repairs.
14. **The time taken.** [`source/TypeTopology`](../source/TypeTopology/) with everything it uses
    was translated in about 27½ hours of work, over 35½ hours from the
    first question on 19 December at 10:21 to the last declaration on
    20 December at 21:53.
15. **The repository.** VibeTopology was put in a private GitHub
    repository, with the translator changes and this documentation.
16. **Definitions in `𝓤ω` stand for their parts.** A definition whose
    value is a record in `𝓤ω` is rendered by its parts, one for each
    record over levels, and these now take its place in every call and
    projection. This brought in the free groups, the quotients and
    [`Ordinals.BuraliForti`](../html/Ordinals.BuraliForti.html).
17. **[`source/Ordinals`](../source/Ordinals/) complete.** With families over functions on
    universes completed, four more hand repairs in the exponentiation of
    ordinals and two more splits of pairs, the 76 modules of
    [`source/Ordinals`](../source/Ordinals/) joined the library on 21 December: 15,569
    declarations in 474 modules, all admitted, with 28 files of hand
    repairs.
18. **[`source/Groups`](../source/Groups/),
    [`source/Factorial`](../source/Factorial/) and
    [`source/Fin`](../source/Fin/) complete.** Five more hand repairs,
    sibling where-functions written as mutual blocks, and
    `Definition-7-2` made two names over levels completed
    [`source/Groups`](../source/Groups/);
    [`source/Factorial`](../source/Factorial/) and
    [`source/Fin`](../source/Fin/) needed nothing new. The library holds
    18,212 declarations in 557 modules, all admitted, with 33 files of
    hand repairs.
19. **[`source/Various`](../source/Various/).** Two more changes to the translator brought in
    all of its 15 modules but 64 declarations: the formulas of
    [`Various.RootsOfBooleanFunctions`](../html/Various.RootsOfBooleanFunctions.html), whose data type is nested, and a
    statement that takes a function of universes as an argument. The
    library holds 19,515 declarations in 587 modules, and is regenerated
    in half an hour, with Agda working on several modules at once.
20. **[`source/UF`](../source/UF/).** Records in `𝓤ω` that hold other such records, as
    the identity systems do, are made flat before they are divided over
    levels, and six more hand repairs match `refl` in helpers. This
    brought in all of the 80 modules of [`source/UF`](../source/UF/) but 15 declarations,
    those that rest on Shulman's splitting construction taken as a
    hypothesis. The library holds 22,363 declarations in 680
    modules, with 39 files of hand repairs.
21. **[`source/InjectiveTypes`](../source/InjectiveTypes/).** With Shulman's splitting construction
    restated without its hypothesis `Fun-Ext`, which completed
    [`source/UF`](../source/UF/) too, all 19 modules were admitted after two changes to
    the translator. The ten directories they rest on, among them [`MGS`](../html/MGS.html),
    came with them, whole but for six declarations about open questions
    stated in `𝓤ω`. The library holds 30,320 declarations in 867
    modules, with 41 files of hand repairs.
22. **[`source/DomainTheory`](../source/DomainTheory/) and [`source/Locales`](../source/Locales/).** Their 138 modules
    were admitted whole after a new pass of the translator,
    `gentel.rs`, which makes the levels that [`Locales.Frame`](../html/Locales.Frame.html) generalizes
    hidden level arguments, six more changes to the translator, and
    seven hand repairs. The translation has 4,991 declarations of
    [`source/DomainTheory`](../source/DomainTheory/) and 6,697 of [`source/Locales`](../source/Locales/). The library
    holds 42,138 declarations in 1,259 modules, with 49 files of hand
    repairs.
23. **The rest of TypeTopology.** Its 418 modules in 41 directories went
    from 18,981 of 21,793 declarations admitted at the first run to
    22,640 of 22,908, after eighteen versions of the translator, among
    them a new pass, `modparams.rs`, which gives back the module
    parameters that Agda leaves out of calls inside a module, and 45
    hand repairs.
24. **[`deprecated`](https://github.com/martinescardo/TypeTopology/tree/949fc5d5/source/deprecated).**
    Its sixteen modules came last, with four hand repairs, and one more
    change to the translator for definitions by copatterns whose fields
    mention each other. The whole library, made again from scratch,
    holds 58,783 declarations in 1,836 modules, every module that
    `index.lagda` gathers, with 98 files of hand repairs. 442
    declarations wait for features of AnTT, records whose fields live at
    several levels above all, and nested data types.
25. **Two functions on levels at once.** A change to the translator that
    copies a declaration over several functions on levels at any mix of
    them admitted 274 more declarations, most of them in
    `Games.FiniteHistoryDependentRelativeMonadic` and `Groups.Free`, and
    a hand repair declared the nested type `𝕊` together with its vectors.
26. **The nested types by hand.** `Hydra` and the formulas `E`, whose
    constructors take a list and a vector of the type itself, were
    declared each with a copy of its collection, as AnTT advises, and
    their functions and proofs written over the copy. The battle with
    the hydra still computes `f-Hydra 3 ＝ 37` by `refl`. The library
    holds 59,213 declarations in 1,835 modules, with 123 files of hand
    repairs, and 57 declarations are left out.
27. **The experiment completed.** With the nested types translated,
    every module that `index.lagda` gathers is in the library: 59,213
    declarations admitted by AnTT. Of the 57 left out, 47 need features
    that AnTT lacks, 8 also need a mutual recursion that the translator
    leaves as holes, and 2 are copies that the translator gets wrong and
    that nothing uses.
    The library stays at TypeTopology's version 949fc5d5.
