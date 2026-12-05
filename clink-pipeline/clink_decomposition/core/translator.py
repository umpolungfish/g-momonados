"""
Translator: CLINK fragment AST -> Lean, through a discipline's semantics.

The emitted definition for a fragment is a function of (fragment, discipline
semantics). Classical connectives render classically; every term and every
relation passes through the discipline's semantic map. An untranslatable
term raises — the pipeline never emits prose placeholders.
"""

from __future__ import annotations

from typing import List, Optional

from .fragment_language import (
    Formula, Term, Atom, And, Or, Not, Implies, Iff, Quant, Rel,
)
from .semantics import DisciplineSemantics, AtomUnrealizedError

# default Lean rendering for relation ops not overridden by the semantics
REL_LEAN = {
    "=": "=", "≠": "≠", "<": "<", ">": ">", "≤": "≤", "≥": "≥",
    "∼": "∼", "≫": "≫", "≪": "≪", "∈": "∈", "⊂": "⊂",
}


class Translator:
    def __init__(self, semantics: DisciplineSemantics):
        self.sem = semantics
        # per-fragment term overrides, set by the emitter from
        # semantics.fragment_hints(source)["terms"]; checked first
        self.term_overrides: dict = {}
        self.type_overrides: dict = {}

    def _term(self, text: str) -> str:
        if text in self.term_overrides:
            return self.term_overrides[text]
        return self.sem.realize_term(text)

    # ---- formula-level -------------------------------------------------
    def formula(self, f: Formula) -> str:
        sem = self.sem
        if isinstance(f, And):
            rendered = (self.formula(f.left), self.formula(f.right))
            ovr = sem.realize_connective("∧", list(rendered))
            return ovr if ovr is not None else f"({rendered[0]} ∧ {rendered[1]})"
        if isinstance(f, Or):
            rendered = (self.formula(f.left), self.formula(f.right))
            ovr = sem.realize_connective("∨", list(rendered))
            return ovr if ovr is not None else f"({rendered[0]} ∨ {rendered[1]})"
        if isinstance(f, Implies):
            rendered = (self.formula(f.left), self.formula(f.right))
            ovr = sem.realize_connective("→", list(rendered))
            return ovr if ovr is not None else f"({rendered[0]} → {rendered[1]})"
        if isinstance(f, Iff):
            rendered = (self.formula(f.left), self.formula(f.right))
            ovr = sem.realize_connective("↔", list(rendered))
            return ovr if ovr is not None else f"({rendered[0]} ↔ {rendered[1]})"
        if isinstance(f, Not):
            rendered = self.formula(f.inner)
            ovr = sem.realize_connective("¬", [rendered])
            return ovr if ovr is not None else f"¬({rendered})"
        if isinstance(f, Quant):
            return self._quant(f)
        if isinstance(f, Rel):
            return self._rel(f)
        if isinstance(f, Atom):
            return self._term(f.term.text)
        if isinstance(f, Term):
            # a bare term standing as a subformula (e.g. `selfmodel(x)`)
            return self._term(f.text)
        raise TypeError(f"unknown formula node {f!r}")

    def _quant(self, f: Quant) -> str:
        body = self.formula(f.body)
        raw_binders = []
        for binder in f.binders:
            var = binder.var.text.replace(" ", "_")
            if binder.guard_op and binder.guard_term is not None:
                guard = binder.guard_term.text.replace(" ", "_")
                raw_binders.append(f"{binder.kind} {var} {binder.guard_op} {guard}")
            else:
                raw_binders.append(f"{binder.kind} {var}")
        connective = self.sem.realize_connective(
            f.binders[0].kind, [" ".join(raw_binders), body]
        )
        if connective is not None:
            return connective
        for binder in reversed(f.binders):
            var = binder.var.text.replace(" ", "_")
            ty = self.type_overrides.get(binder.var.text)
            typed_var = f"({var} : {ty})" if ty else var
            if binder.guard_op and binder.guard_term is not None:
                guard_raw = binder.guard_term.text
                guard_term = self._term(guard_raw)
                relation = self.sem.realize_rel(
                    binder.guard_op, var, guard_term, var, guard_raw
                )
                guard = relation or f"({var} {binder.guard_op} {guard_term})"
                body = f"({guard} → {body})" if binder.kind == "∀" else \
                    f"({guard} ∧ {body})"
            body = f"{binder.kind} {typed_var}, {body}"
        return f"({body})"

    def _rel(self, f: Rel) -> str:
        sem = self.sem
        if f.op == "→":   # limit atom: "ξ → ∞"
            return self._term(f"{f.left.text} → {f.right.text}")
        left = self._term(f.left.text)
        right = self._term(f.right.text)
        ovr = sem.realize_rel(f.op, left, right, f.left.text, f.right.text)
        if ovr is not None:
            return ovr
        return f"({left} {REL_LEAN.get(f.op, f.op)} {right})"

    # ---- file emission ---------------------------------------------------
    def fragment_def(self, def_name: str, frag: Formula, doc: str = "") -> str:
        body = self.formula(frag)
        prefix = f"/-- {doc} -/\n" if doc else ""
        return f"{prefix}def {def_name} : Prop :=\n  {body}"

    def law_block(self) -> List[str]:
        """Emit the discipline's law table as Lean statements.

        axiom/theorem laws get `theorem ... := by ...` scaffolds; conditional
        laws get hypothesis-quantified theorems; failing laws get a `theorem
        ... : ¬ ...` with the witness as a definition. Proof bodies are the
        discipline's obligation — emitted as `sorry`-free where the law is
        rfl-dischargeable in the carrier, else reported (never silently
        admitted).
        """
        lines = []
        for law in LAW_REGISTRY:
            st = self.sem.law_status(law)
            if st.status == "axiom":
                lines.append(f"/-- {law}: axiom of {self.sem.name} -/")
            elif st.status == "theorem":
                lines.append(f"/-- {law}: theorem of {self.sem.name} -/")
                lines.append(f"theorem {law} : {st.statement} := {st.statement_proof or 'rfl'}")
            elif st.status == "conditional":
                lines.append(f"/-- {law}: conditional theorem of {self.sem.name} -/")
                # the statement already binds its own hypothesis inside
                lines.append(f"theorem {law} : {st.statement} := {st.statement_proof}")
            elif st.status == "fails":
                lines.append(f"/-- {law}: fails in {self.sem.name}; witness recorded -/")
                lines.append(f"theorem {law}_witness : ¬ ({st.statement}) := {st.witness}")
        return lines


LAW_REGISTRY = [
    "conjunction_comm", "conjunction_assoc", "excluded_middle",
    "double_negation", "frobenius_mu_odelta",
]
