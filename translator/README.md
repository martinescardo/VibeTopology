# The translator

The translation was made with `agda2antt`, the translator from [Agda](https://agda.readthedocs.io/) to
[AnTT](https://github.com/anthropics/rattle/tree/main/antt) that comes with AnTT, in the version of AnTT of Anthropic's
[Rattle](https://github.com/anthropics/rattle) repository at commit 3237c1496 (17 December 2026). AnTT's
checker and its libraries were used as they come, and the translator was
extended for [TypeTopology](https://github.com/martinescardo/TypeTopology).

- [`agda2antt-changes.patch`](agda2antt-changes.patch) holds those
  extensions, as differences from the translator of that version: about
  15,500 lines added to its 38,500, among them twelve new passes
  (`omega.rs`, `inner.rs`, `levelfun.rs`, `nested.rs`, `tuple.rs`,
  `dots.rs`, `generalize.rs`, `implicit.rs`, `undot.rs`, `unfold.rs`,
  `gentel.rs` and `modparams.rs`), and three new test fixtures. The
  translator is Anthropic's code, under the Apache License 2.0, and the
  changes were written by [Claude](https://www.anthropic.com/claude) in
  the course of this translation.
- [`CHANGES.md`](CHANGES.md) describes each change, with the TypeTopology
  declarations that called for it.

To apply the patch to that version of AnTT and build the translator:

    cd antt
    patch -p1 < agda2antt-changes.patch
    cargo build --release -p agda2antt

AnTT asks for the nightly Rust compiler that its `rust-toolchain.toml`
names. The translator's Agda half runs inside Agda 2.8.0. It also runs
inside Agda 2.9.0, as the [README of
VibeTopology](../README.md#checking-it-yourself) describes under
Checking it yourself.
