"""
CLINK fragment language — the source language of the translator.

The navigator (cl8nk/cl9nk) measures each catalog entry into a 12-glyph
tuple, and each glyph carries a logical formula fragment. The complete
fragment language is finite: 12 primitives, each with 3-5 glyph values,
49 distinct formulas in total.

Grammar:
  formula  ::= iff
  iff      ::= impl ( "↔" impl )*
  impl     ::= or_  ( "→" or_ )*          # "t1 → ∞" is a limit atom, not this
  or_      ::= and_ ( "∨" and_ )*
  and_     ::= unary ( "∧" unary )*
  unary    ::= "¬" unary | quant | rel
  quant    ::= binder ( binder )* "(" formula ")"     # body always parenthesized
  binder   ::= ("∃"|"∀") term ( "∈" term_guard | "⊂" term_guard )?
  rel      ::= termlist ( relop termlist )?           # relop: = ≠ < > ≤ ≥ ∼ ≫ ≪ ∈ ⊂ →∞

Terms are opaque: a maximal run of non-delimiter characters, with an
immediately-following balanced "(...)" argument group glued to the term
(argument groups never contain formula connectives in this language —
they hold comma-separated lexical arguments).

Round-tripping every formula through parse → render must reproduce the
source exactly. That is the spec test.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional, Tuple

# ----------------------------------------------------------------------------
# AST
# ----------------------------------------------------------------------------

@dataclass(frozen=True)
class Term:
    text: str                    # exact source text of the term


@dataclass(frozen=True)
class Atom:
    term: Term


@dataclass(frozen=True)
class And:
    left: "Formula"
    right: "Formula"


@dataclass(frozen=True)
class Or:
    left: "Formula"
    right: "Formula"


@dataclass(frozen=True)
class Not:
    inner: "Formula"


@dataclass(frozen=True)
class Implies:
    left: "Formula"
    right: "Formula"


@dataclass(frozen=True)
class Iff:
    left: "Formula"
    right: "Formula"


@dataclass(frozen=True)
class Binder:
    kind: str                          # "∃" or "∀"
    var: Term
    guard_op: Optional[str]            # "∈" | "⊂" | None
    guard_term: Optional[Term]


@dataclass(frozen=True)
class Quant:
    binders: Tuple[Binder, ...]
    body: "Formula"


@dataclass(frozen=True)
class Rel:
    op: str                            # one of REL_OPS
    left: Term
    right: Term


Formula = object  # Union[And, Or, Not, Implies, Iff, Quant, Rel, Atom]

REL_OPS = ("=", "≠", "<", ">", "≤", "≥", "∼", "≫", "≪", "∈", "⊂", "→")


# ----------------------------------------------------------------------------
# Tokenizer — scanner based, deterministic
# ----------------------------------------------------------------------------

_CONNECTIVES = set("∧∨¬→↔∃∀")
_RELCHARS = set("=≠<>≤≥∼≫≪∈⊂")
_DELIMS = set(" \t\n") | _CONNECTIVES | _RELCHARS | set("()")

_OPEN, _CLOSE = "(", ")"

# characters that may never appear inside a glued argument group;
# their presence marks a quantifier-body paren rather than argument glue.
# "→" is allowed inside args — it only occurs inside the operator name ⟨→⟩.
_GLUE_FORBIDDEN = set("∧∨¬↔∃∀=≠<>≤≥∼≫≪∈⊂")


def tokenize(src: str) -> List[Tuple[str, str]]:
    """Tokens: ('term', text) with attached balanced argument groups, plus
    single-char structural tokens for connectives/relations/parens."""
    toks: List[Tuple[str, str]] = []
    i, n = 0, len(src)
    while i < n:
        ch = src[i]
        if ch in " \t\n":
            i += 1
            continue
        if ch in _CONNECTIVES or ch in _RELCHARS:
            toks.append((ch, ch))
            i += 1
            continue
        if ch in "()":
            toks.append((ch, ch))
            i += 1
            continue
        # modal operator ⟨→⟩ : the inner arrow is part of the operator word,
        # never an implication; consume it whole with its argument group
        if src.startswith("⟨→⟩", i):
            text = "⟨→⟩"
            i += 3
            if i < n and src[i] == _OPEN:
                depth, k = 0, i
                while k < n:
                    if src[k] == _OPEN:
                        depth += 1
                    elif src[k] == _CLOSE:
                        depth -= 1
                        if depth == 0:
                            break
                    k += 1
                if depth != 0:
                    raise SyntaxError(f"unbalanced parens in {src!r}")
                text += src[i:k + 1]
                i = k + 1
            toks.append(("term", text))
            continue
        # term: run of non-delimiter characters
        j = i
        while j < n and src[j] not in _DELIMS and src[j] not in "()":
            j += 1
        text = src[i:j]
        i = j
        # glue a directly-attached balanced "(...)" group when its interior
        # is free of formula connectives (argument list, not quant body)
        if i < n and src[i] == _OPEN:
            depth, k = 0, i
            while k < n:
                if src[k] == _OPEN:
                    depth += 1
                elif src[k] == _CLOSE:
                    depth -= 1
                    if depth == 0:
                        break
                k += 1
            if depth != 0:
                raise SyntaxError(f"unbalanced parens in {src!r}")
            interior = src[i + 1:k]
            if not any(c in _GLUE_FORBIDDEN for c in interior):
                text += src[i:k + 1]
                i = k + 1
        toks.append(("term", text))
    return toks


# ----------------------------------------------------------------------------
# Parser
# ----------------------------------------------------------------------------

class Parser:
    def __init__(self, src: str, toks: Optional[List[Tuple[str, str]]] = None):
        self.orig = src
        self.toks = toks if toks is not None else tokenize(src)
        self.i = 0

    def peek(self, ahead: int = 0) -> Tuple[str, str]:
        j = self.i + ahead
        if j < len(self.toks):
            return self.toks[j]
        return ("eof", "")

    def next(self) -> Tuple[str, str]:
        tok = self.peek()
        self.i += 1
        return tok

    def expect(self, kind: str) -> str:
        k, t = self.next()
        if k != kind:
            raise SyntaxError(f"expected {kind!r}, got {k!r} {t!r} in {self.orig!r}")
        return t

    def done(self) -> bool:
        return self.i >= len(self.toks)

    # ---- grammar ----

    def parse_formula(self):
        left = self.parse_impl()
        while self.peek()[0] == "↔":
            self.next()
            left = Iff(left, self.parse_impl())
        return left

    def parse_impl(self):
        left = self.parse_or()
        while self.peek()[0] == "→":
            self.next()
            left = Implies(left, self.parse_or())
        return left

    def parse_or(self):
        left = self.parse_and()
        while self.peek()[0] == "∨":
            self.next()
            left = Or(left, self.parse_and())
        return left

    def parse_and(self):
        left = self.parse_unary()
        while self.peek()[0] == "∧":
            self.next()
            left = And(left, self.parse_unary())
        return left

    def parse_unary(self):
        k, t = self.peek()
        if k == "¬":
            self.next()
            # negated parenthesized group: ¬(y ↑ x)
            if self.peek()[0] == "(":
                self.next()
                inner = self.parse_formula()
                self.expect(")")
                return Not(inner)
            return Not(self.parse_unary())
        # parenthesized subformula introduced by conservative rendering
        if k == "(":
            self.next()
            inner = self.parse_formula()
            self.expect(")")
            return inner
        if k in ("∃", "∀"):
            return self.parse_quant()
        return self.parse_rel()

    def parse_quant(self):
        binders = []
        while self.peek()[0] in ("∃", "∀"):
            _, kind = self.next()
            kvar, vtext = self.next()
            if kvar != "term":
                raise SyntaxError(f"binder variable expected, got {vtext!r} in {self.orig!r}")
            var = Term(vtext)
            guard_op = guard_term = None
            nk, _ = self.peek()
            if nk in ("∈", "⊂"):
                # guard: bare lexical term; parens are separate tokens
                self.next()
                guard_op = nk
                gtok, gtext = self.next()
                if gtok != "term":
                    raise SyntaxError(f"guard term expected, got {gtext!r} in {self.orig!r}")
                guard_term = Term(gtext)
            binders.append(Binder(kind, var, guard_op, guard_term))
        # bare prefix form: ¬∃sym(x) — the glued term is itself the atomic body
        if self.peek()[0] != "(":
            if len(binders) == 1 and binders[0].guard_op is None and "(" in binders[0].var.text:
                var = binders[0].var
                return Quant((binders[0],), Atom(var))
            raise SyntaxError(f"quantifier body expected, at {self.peek()!r} in {self.orig!r}")
        self.expect("(")
        body = self.parse_formula()
        self.expect(")")
        return Quant(tuple(binders), body)

    def parse_rel(self):
        left = self._term_run()
        if left is None:
            raise SyntaxError(f"expected term, at token {self.peek()!r} in {self.orig!r}")
        k, _ = self.peek()
        if k in REL_OPS:
            # limit-atom case: "ξ → ∞" / "Im(ξ) → ∞" — arrow to a limit target
            if k == "→":
                nk, ntext = self.peek(1)
                ak, _ = self.peek(2)
                if nk == "term" and ntext in ("∞", "0") and ak in ("∧", "∨", "↔", "eof", ")", "→"):
                    self.next()
                    self.next()
                    return Rel("→", Term(left), Term(ntext))
                # else: genuine implication between atoms — handled at impl level;
                # here it means the left side ends an atom
                return Atom(Term(left))
            self.next()
            right = self._term_run()
            return Rel(k, Term(left), Term(right if right is not None else ""))
        # chained terms with no rel op: opaque atom
        return Atom(Term(left))

    def _term_run(self) -> Optional[str]:
        parts = []
        while True:
            k, t = self.peek()
            if k == "term":
                parts.append(t)
                self.next()
            else:
                break
        if not parts:
            return None
        return " ".join(parts)


def parse(src: str) -> Formula:
    return Parser(src).parse_formula()


# ----------------------------------------------------------------------------
# Renderer — round-trip: render(parse(src)) keeps parenthesization minimal;
# exact-source round-trip uses render with conservative parens for atoms and
# quant bodies (which the source always parenthesizes).
# ----------------------------------------------------------------------------

def render(f: Formula) -> str:
    if isinstance(f, Atom):
        return f.term.text
    if isinstance(f, Rel):
        # source style: no spaces for glued membership in binders, but as a
        # relation uses spaces ("x ∈ V"); keep spaces here.
        inner = f"{f.left.text}"

        right = f.right.text
        if f.op == "→":
            return f"{inner} → {right}"
        return f"{_maybe_paren_rel(f.op, inner)} {f.op} {right}"
    if isinstance(f, Not):
        inner = render(f.inner)
        if isinstance(f.inner, (And, Or, Implies, Iff)):
            inner = f"({inner})"
        return f"¬{inner}"
    if isinstance(f, And):
        return f"{_side(f.left)} ∧ {_side(f.right)}"
    if isinstance(f, Or):
        return f"{_side(f.left)} ∨ {_side(f.right)}"
    if isinstance(f, Implies):
        return f"{_side(f.left)} → {_side(f.right)}"
    if isinstance(f, Iff):
        return f"{_side(f.left)} ↔ {_side(f.right)}"
    if isinstance(f, Quant):
        binders = ""
        for b in f.binders:
            s = b.kind + b.var.text
            if b.guard_op:
                s += f"{b.guard_op}{b.guard_term.text}"
            binders += s
        return f"{binders}({render(f.body)})"
    raise TypeError(f"unknown formula {f!r}")


def _side(f: Formula) -> str:
    s = render(f)
    if isinstance(f, (And, Or, Implies, Iff)):
        s = f"({s})"
    return s


def _maybe_paren_rel(op: str, inner: str) -> str:
    return inner
