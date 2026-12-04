# HW13 — Understanding a Lean Proof with Minilib

**Student** — 林小蓮 (Juliana Lidya)  
**Student ID** — 111210552  
**Class** — 資工四

## What Lean proves

The theorem `Minilib.and_comm` says that for any two propositions `p` and `q`, “`p` and `q`” holds if and only if “`q` and `p`” holds. This is the commutativity of conjunction. The symbol `∧` means “and,” and `↔` means “if and only if,” so the proof must show the implication in both directions.

## The Minilib proof

This is the theorem from [Minilib/Logic.lean](https://github.com/ccc-lean/lean-minilib/blob/main/Minilib/Logic.lean).

```lean
theorem and_comm {p q : Prop} : p ∧ q ↔ q ∧ p :=
  ⟨fun h => ⟨h.right, h.left⟩, fun h => ⟨h.right, h.left⟩⟩
```

The outer pair supplies the two implications. Each inner pair builds a proof of a conjunction. For a proof `h` of a conjunction, `h.left` gives the proof of its first proposition and `h.right` gives the proof of its second proposition.

| Direction | Given | Goal | Proof supplied |
| --- | --- | --- | --- |
| Forward | `h : p ∧ q` | `q ∧ p` | `⟨h.right, h.left⟩` puts the proof of `q` first and the proof of `p` second. |
| Backward | `h : q ∧ p` | `p ∧ q` | `⟨h.right, h.left⟩` puts the proof of `p` first and the proof of `q` second. |

Both functions look the same because each swaps the two parts of its own input. The type of `h` changes between the two directions.

## The same proof with tactics

```lean
import Minilib.Logic

example (p q : Prop) : p ∧ q ↔ q ∧ p := by
  constructor
  · intro h
    exact And.intro h.right h.left
  · intro h
    exact And.intro h.right h.left
```

1. `constructor` applies `Iff.intro` and creates two goals, `p ∧ q → q ∧ p` and `q ∧ p → p ∧ q`.
2. In each goal, `intro h` brings the premise of the implication into the local context as a hypothesis. The goal then becomes the conclusion of that implication.
3. `And.intro h.right h.left` builds the required conjunction in the correct order. Each `exact` closes its goal because Lean checks that this expression has the required type.

## Why the proof is complete

A proof of `p ∧ q ↔ q ∧ p` needs a way to turn a proof of `p ∧ q` into a proof of `q ∧ p`, and a way to turn it back. Each branch constructs the required result using the two parts of its hypothesis. After both branches close, no goals remain. Lean's kernel checks that the resulting proof term has the type of the original statement.

For example, stopping after the first `exact` would leave the backward implication unfinished. Writing `And.intro h.left h.right` in the first branch would build `p ∧ q` again, while that branch requires `q ∧ p`.

## AI assistance and references

ChatGPT helped unpack the nested angle brackets and express the same reasoning as separate tactic steps. The original theorem comes from Minilib.

- [Minilib logic module](https://github.com/ccc-lean/lean-minilib/blob/main/Minilib/Logic.lean)
- [Theorem Proving in Lean 4 — Propositions and Proofs](https://lean-lang.org/theorem_proving_in_lean4/Propositions-and-Proofs/)
- [Theorem Proving in Lean 4 — Tactics](https://lean-lang.org/theorem_proving_in_lean4/Tactics/)
