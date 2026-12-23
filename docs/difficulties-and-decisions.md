# Difficulties and decisions

How long the translation of [TypeTopology](https://github.com/martinescardo/TypeTopology) into [AnTT](https://github.com/anthropics/rattle/tree/main/antt) took, the main
difficulties met, and the decisions taken along the way, with who took
each. Martin Escardo directed the work and [Claude](https://www.anthropic.com/claude) carried it out. The
full account is [`how-it-was-done.md`](how-it-was-done.md).

## How long it took

[`source/TypeTopology`](../source/TypeTopology/), with everything it uses, was translated in one
continuous session of Claude Code: 35½ hours from Martin's first
question, on 19 December at 10:21 GMT, to the last declaration, on 20
December at 21:53. Of these, 8 hours were a pause overnight, which
leaves about 27½ hours of work, including Martin's pauses during the day
and the runs of [Agda](https://agda.readthedocs.io/) and of the full tests. The MLTT modules took the
first 9 hours. The estimate given at the start foresaw a few months.

[`source/Ordinals`](../source/Ordinals/) took about 7 hours of work
more, over the evening of 20 December and the morning of 21 December,
and its installation two hours, most of them Agda's type checking of
TypeTopology. [`source/Groups`](../source/Groups/) took about 3 hours
more, [`source/Factorial`](../source/Factorial/) and
[`source/Fin`](../source/Fin/) half an hour, and their installation a
little under 2 hours. [`source/Various`](../source/Various/) took a
little over 2 hours, its installation included,
[`source/UF`](../source/UF/) a little over 1½ hours, likewise, and
[`source/InjectiveTypes`](../source/InjectiveTypes/) with the ten
directories that it rests on about 2 hours.
[`source/DomainTheory`](../source/DomainTheory/) and
[`source/Locales`](../source/Locales/) took about 3 hours, 2¼ on the
evening of 21 December and ¾ on the morning of 22 December, and their
regeneration 1½ hours more. The rest of TypeTopology took about 6 hours
of work on 22 December, [`deprecated`](../html/deprecated.html) about an hour, and the whole
library, made again from scratch, two hours more, and one more for the
last change. So the whole of TypeTopology's safe part was translated in
three and a half days from the first question.

## Difficulties

1. **Universes.** AnTT's levels are prenex, so it has nothing like
   Agda's `𝓤ω`, where TypeTopology's hypotheses live: `FunExt`,
   `propositional-truncations-exist`, the quotients. In all of
   TypeTopology, 56% of the definitions take such a hypothesis, directly
   or through an enclosing module.
2. **Structural recursion.** AnTT checks each recursive call against the
   patterns of its own clause. Agda also accepts recursion through
   where-helpers, at rebuilt arguments and by size-change. Most of the
   translator work, and all the hand repairs but one, come from this.
3. **Matching inside pairs.** AnTT's record patterns bind variables
   only, while TypeTopology matches freely inside pairs, including on
   `refl` under constructors.
4. **Induction-recursion.** AnTT does not have it. The codes for ordinals
   in [`Ordinals.InductiveRecursiveCodesInterpretations`](../html/Ordinals.InductiveRecursiveCodesInterpretations.html) are defined by
   it.
5. **Built-in types.** Agda binds each built-in notion once, and both
   the translator's reflection and TypeTopology want to bind `ℕ`, `Bool`,
   `List`, `Maybe` and `ℤ`.
6. **Silent failures.** An import clash kept 154 of the 258 modules of
   the closure of UF from being checked at all, which showed up only as
   modules missing from the counts.
7. **Fixed tests.** AnTT's own test fixtures may not change, so several
   translator changes had to be narrowed until their expected outputs
   stayed the same.
8. **Hand repairs tied to generated text.** A repair must repeat the
   generated statement exactly and replaces a whole emitted block, which
   made some repairs harder to install than to write.
9. **The proved kernel.** AnTT's second kernel, whose soundness is
   proved in Lean, rechecks through AnTT's cache, which does not work on
   macOS. The library has so far been checked by the main kernel only.
10. **Generalized levels.** [`Locales.Frame`](../html/Locales.Frame.html) declares its levels as
    variables that Agda generalizes, and Agda elaborates them into
    records of levels, which AnTT does not have. The modules of
    [`source/Locales`](../source/Locales/) that use frames all rest on this.

## Decisions taken by Martin

1. **What to translate, and in what order:** the safe part of
   TypeTopology, starting with MLTT, then
   [`source/TypeTopology`](../source/TypeTopology/), then
   [`source/Ordinals`](../source/Ordinals/) and
   [`source/Groups`](../source/Groups/), with [`source/TypeTopology`](../source/TypeTopology/) to
   be completed before Ordinals, then
   [`source/Factorial`](../source/Factorial/),
   [`source/Fin`](../source/Fin/),
   [`source/Various`](../source/Various/), [`source/UF`](../source/UF/),
   [`source/InjectiveTypes`](../source/InjectiveTypes/), and
   [`source/DomainTheory`](../source/DomainTheory/) with
   [`source/Locales`](../source/Locales/).
2. **The universe `𝓤ω`.** Of the three options Claude put forward, a
   hypothesis becomes one argument for each level instance at which a
   definition uses it. This keeps TypeTopology's discipline that every
   assumption is visible in the type of the theorem that uses it.
3. **Induction-recursion.** To change TypeTopology, in the translated
   copy only: the codes become an indexed family, moving them from `𝓤₀`
   to `𝓤₁`, so that `Definition-7-1` is stated at `𝓤₁`.
4. **Installing before completion.** To install [`source/TypeTopology`](../source/TypeTopology/)
   at 11,380 of 11,388 declarations, and then to complete it.
5. **Names:** the library is VibeTopology, and its source folder is
   [`source`](../source/), as in TypeTopology.
6. **Recovery.** To restore the translator's source, which Claude had
   deleted, from the Time Machine snapshot, as Claude recommended.
7. **The record of the work:** to keep a record of Claude's mistakes, to
   publish everything in a private repository with an account of the
   work, and to render the library in html, with the universes shown
   without dots.
8. **A vibe coded project.** To leave the choices of method to Claude,
   while keeping a say.
9. **The nested data type of formulas.** To leave out, for now, the type
   `E` of [`Various.RootsOfBooleanFunctions`](../html/Various.RootsOfBooleanFunctions.html) and the 60 declarations that
   depend on it, and to install the rest of [`source/Various`](../source/Various/).
10. **Shulman's splitting construction.** To restate the definition
    [`Shulman's-Splitting-Construction`](../html/UF.Size.html#42140) of [`UF.Size`](../html/UF.Size.html), a statement in
    `𝓤ω`, without its hypothesis `Fun-Ext`, which every theorem that
    uses it assumes, as Claude recommended.
11. **[`deprecated`](../html/deprecated.html) last.** To translate the rest of TypeTopology first
    and leave its `deprecated` modules to the very end.
12. **A public repository.** To make VibeTopology public on 22 December,
    with a list of what is not done yet, and with this repository's
    contributions limited to the translation itself, as
    [`CONTRIBUTING.md`](../CONTRIBUTING.md) and
    [`Human-declaration.md`](../Human-declaration.md) say.

## Decisions taken by Claude

1. **AnTT stays as Anthropic ships it.** Only the translator changes, so
   that every verdict is AnTT's own, and every change to the translator
   leaves its 176 tests passing.
2. **The translator first.** A declaration is fixed in the translator
   where that is reasonable, so that every declaration of the same shape
   benefits, and by a hand repair otherwise. TypeTopology itself is
   changed only with Martin's decision, with one exception: the patch
   for the built-in types, without which the translator does not run.
3. **Hand repairs state what TypeTopology states.** Each repeats the
   generated statement exactly, and the translator checks that it does.
   All follow Agda's clauses except `mult-commutativity`, which needed a
   new proof by structural recursion.
4. **Records in `𝓤ω`.** Such a record becomes records over levels, one
   for each number of levels its fields take, and the declarations in
   `𝓤ω` are left out once their families stand for them.
5. **Induction-recursion in the translator.** Mutually defined
   functions whose types name each other become one function into a Σ
   type, so that the equations of the original clauses still hold by
   computation.
6. **Regression after every change.** Every change is followed by full
   runs over the test closures, compared declaration by declaration with
   the previous runs, so that a gain elsewhere never hides a loss.
7. **The repository.** VibeTopology itself is the repository; AnTT is
   not included, and the translator changes are given as a patch.
8. **The html rendering.** It follows TypeTopology's own pages and shows
   the code as TypeTopology writes it, by hiding and showing rather than
   rewriting, so that each page still holds the text that AnTT checked.
9. **Definitions in `𝓤ω` stand for their parts.** A definition whose
   value is a record in `𝓤ω` is replaced by its parts in every call and
   projection, so that the hypotheses of everything that calls it are
   rendered by their instances, and its own value, which AnTT has no
   type for, is left out.
10. **All of [`source/Ordinals`](../source/Ordinals/) as roots.** The 76 modules of
    [`source/Ordinals`](../source/Ordinals/) are listed one by one, as those of
    [`source/TypeTopology`](../source/TypeTopology/) are, since a module contributes its own
    declarations and what they use.
11. **`Definition-7-2` by the translator.** A hand repair repeats the
    generated statement, and the generated statement of `Definition-7-2`
    names the record of good free groups in `𝓤ω` as a whole. So the
    translator makes it two names over levels, as it does for a name of
    a record without parameters, rather than a repair stating something
    else.
12. **Regeneration in parallel.** Agda type-checks TypeTopology once,
    and several copies of the result are translated at the same time,
    the modules with the most imports first.
13. **A repair that keeps to the setting without K.** In
    [`Locales.SIP.DistributiveLatticeSIP`](../html/Locales.SIP.DistributiveLatticeSIP.html) Agda matches against `refl` a
    path whose two ends it had already identified, which AnTT would
    accept only with axiom K. The repair gives the two helpers that do
    this as constant functions, which compute to `refl` at `refl` as the
    rest of the proof needs, and the statement stays the same.
14. **A bound on unfolding.** The translator reads the type of a
    function by unfolding definitions, and after one change to this
    made a test run loop, each reading of a type unfolds at most 200
    times.
15. **The functions on vectors through the copy.** In the repair of
    `E`, `evals`, `𝕔𝕠𝕟𝕤s` and `𝕞𝕒𝕡s` are defined through the mutual
    copy too, rather than kept as Agda has them, so that each of Agda's
    clauses holds by computation and the later proofs need no repair.
