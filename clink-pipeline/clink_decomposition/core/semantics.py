"""
Discipline semantics — the translation interface.

Each discipline declares its language as a concrete carrier in Lean plus a
semantic map from the CLINK fragment language's operators/atoms into that
carrier. The translator walks an entry's fragment AST and emits the
discipline's rendering through this interface, so the output Lean file is a
function of (entry fragment, discipline semantics) — never a shared template.

The design follows the addition exemplar: the same connective rendered in
operator theory, lattice theory, and geometric topology is a different
object in each, and the algebraic LAWS hold differently per language
(axiom / conditional theorem / fails). Law status is therefore a measured
per-discipline structural fact, not decoration.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, List, Optional

from ..core.fragment_language import (
    Formula, Term, Atom, And, Or, Not, Implies, Iff, Quant, Rel,
)


@dataclass(frozen=True)
class LawStatus:
    """Status of a CLINK law in this discipline's language.

    axiom     — holds by signature (e.g. commutativity of join)
    theorem   — provable, unconditionally (statement translated too)
    conditional — provable under stated hypothesis (statement + hypothesis)
    fails     — refutable; the witness formula is the evidence
    """
    status: str                       # "axiom" | "theorem" | "conditional" | "fails"
    statement: str = ""               # Lean statement text for theorem/conditional
    statement_proof: str = ""         # Lean proof term (required for theorem)
    hypothesis: str = ""              # Lean hypothesis for conditional
    witness: str = ""                 # Lean witness/counterexample for fails


class DisciplineSemantics(ABC):
    """The per-discipline language declaration.

    Subclasses provide:
      - the carrier: Lean declarations making the domain of discourse real
      - connective realizations: how ∧ ∨ ¬ → ↔ and quantifiers act here
      - atom realizations: how each CLINK fragment atom is expressed
      - the law table: per-law status in this language
    """

    name: str = "unset"

    # --- carrier -----------------------------------------------------
    @abstractmethod
    def carrier_preamble(self) -> str:
        """Lean declarations introducing this discipline's objects.

        Must be self-contained (no Mathlib). Variables, structures, and
        notation the atom realizations use.
        """

    # --- connectives ---------------------------------------------------
    def realize_connective(self, op: str, rendered_args: List[str]) -> Optional[str]:
        """Render a logical connective over already-rendered subformulae.

        Return None to fall through to the classical rendering. Quantifier
        ops: "∃", "∀" with rendered_args = [binder, body].
        """
        return None

    @abstractmethod
    def realize_term(self, term: str) -> str:
        """Render one opaque CLINK term in this discipline's language.

        Terms include predicate applications ("cross(x, y)"), operator
        words ("φ fixed by μ∘δ", "x ↑ y"), arguments, and numeric atoms.
        Untranslatable terms raise AtomUnrealizedError — the translator
        refuses to emit prose placeholders.
        """

    def realize_rel(self, op: str, left: str, right: str,
                    left_raw: str = "", right_raw: str = "") -> Optional[str]:
        """Render a relation between already-realized terms.
        The _raw arguments carry the original term texts. None falls through
        to `left op right` (op mapped through REL_LEAN)."""
        return None

    # --- per-fragment hints ----------------------------------------------
    def fragment_hints(self, source: str) -> dict:
        """Optional per-fragment overrides: {"var_types": {...},
        "renames": {...}} merged over the class defaults for this one
        fragment. Used when a variable's type is formula-dependent (e.g. g
        ranges over operators in one formula, over propositions in another)."""
        return {}

    # --- laws ------------------------------------------------------------
    @abstractmethod
    def law_status(self, law: str) -> LawStatus:
        """Status of a named CLINK law in this language.

        Names: "conjunction_comm", "conjunction_assoc", "disj_comm",
        "disj_assoc", "distrib_and_over_or", "not_not_intro",
        "implies_reflexive", "double_negation", "excluded_middle",
        "frobenius_mu_odelta", ... (registry of names maintained by translator).
        """

    # --- convenience ----------------------------------------------------
    def unknown_atom(self, atom: Term) -> str:
        raise AtomUnrealizedError(f"{self.name}: no realization for {atom.text!r}")


class AtomUnrealizedError(Exception):
    """The discipline's language has no realization for this CLINK atom.

    The translator surfaces this to the operator: atoms are extended by
    declaring semantics, never by emitting prose placeholders.
    """
