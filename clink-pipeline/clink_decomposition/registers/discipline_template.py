"""
Template for creating new discipline registers
"""

from typing import List, Optional, Dict
from clink_decomposition.registers.base import DisciplineRegister
from clink_decomposition.core.models import PrimitiveMapping


PRIMITIVE_SYMBOLS = ['⊢', '⊣', '≻', '≺', '⋈', '⊤', '∈', '∋', '⊙', '⊥', '⊞', '⊡']


class TemplateDisciplineRegister(DisciplineRegister):
    """
    Template for creating new discipline registers.
    
    Subclasses should override:
    - get_name()
    - get_description()
    - to_lean_imports()
    - to_lean_definitions()
    - get_primitive_mappings()
    
    Example usage:
    
    class MyDisciplineRegister(TemplateDisciplineRegister):
        @classmethod
        def get_name(cls):
            return "my_discipline"
        
        @classmethod
        def get_description(cls):
            return "My discipline description"
        
        def to_lean_imports(self):
            return ["Mathlib.MyDiscipline.Basic"]
        
        def get_primitive_mappings(self):
            return {
                0: {"conventional_math": "...", "lean_expression": "...", ...},
                1: {"conventional_math": "...", "lean_expression": "...", ...},
                # ... all 12 primitives
            }
    """
    
    @classmethod
    def get_name(cls) -> str:
        """Override to return discipline name"""
        raise NotImplementedError("Subclasses must implement get_name")
    
    @classmethod
    def get_description(cls) -> str:
        """Override to return discipline description"""
        raise NotImplementedError("Subclasses must implement get_description")
    
    def get_primitive_mappings(self) -> Dict[int, Dict[str, str]]:
        """
        Override to return mappings for all 12 primitives.
        
        Returns:
            Dictionary mapping primitive index to a dict with:
            - conventional_math: str (LaTeX or text)
            - lean_expression: str (Lean code)
            - description: str (optional, for metadata)
            - promoted_atom: str or None (optional, for metadata)
        """
        raise NotImplementedError("Subclasses must implement get_primitive_mappings")
    
    def to_lean_imports(self) -> List[str]:
        """Override to return Lean imports for this discipline"""
        return []
    
    def to_lean_definitions(self) -> str:
        """Override to return Lean definitions for this discipline"""
        return ""
    
    def map_primitive(self, primitive_idx: int, context: Optional[Dict] = None):
        """Map a primitive to its expression in this discipline.

        When ``context`` carries the navigator result (``context["navigator_result"]``),
        the mapping is realized for the specific entry: the entry's glyph value for
        the primitive, its measured proximity to the canonical organism, its fragment
        promoted atom, and any conflict/promotion against the navigator's reference
        are attached to the mapping and annotated in the expressions.
        """
        if primitive_idx < 0 or primitive_idx >= 12:
            raise ValueError(f"Primitive index must be 0-11, got {primitive_idx}")

        symbol = PRIMITIVE_SYMBOLS[primitive_idx]
        mappings = self.get_primitive_mappings()

        info = mappings.get(primitive_idx, {})
        conventional = info.get("conventional_math", "")
        lean = info.get("lean_expression", "")
        description = info.get("description", "")
        promoted_atom = info.get("promoted_atom", None)

        # --- Entry-specific realization from the navigator result ---
        nav = (context or {}).get("navigator_result") or {}
        entry_glyph = None
        proximity = None
        fragment = None
        conflict_delta = None
        promotion = None

        entry_tuple = nav.get("tuple", {})
        if entry_tuple and symbol in entry_tuple:
            entry_glyph = entry_tuple.get(symbol) or None

        decomposition = nav.get("formula_decomposition", {}) or {}
        for frag in decomposition.get("per_primitive_fragments", []) or []:
            if frag.get("primitive") == symbol:
                fragment = frag.get("clink_fragment")
                proximity = frag.get("proximity")
                if frag.get("promoted_atom"):
                    promoted_atom = frag.get("promoted_atom")
                break

        structural = nav.get("structural_algebra", {}) or {}
        for conflict in structural.get("conflicts", []) or []:
            if conflict.get("primitive") == symbol:
                conflict_delta = conflict.get("delta")
                break
        for promo in nav.get("promotions_needed", []) or []:
            if promo.get("primitive") == symbol:
                promotion = promo
                break

        entry_name = nav.get("system") or (context or {}).get("entry")

        # Annotate the expressions with the entry's actual realization of this
        # primitive, so the decomposition is derived from the entry, not generic.
        if entry_glyph is not None:
            realization = f"⟨{symbol} ↦ {entry_glyph}⟩"
            annotation = ""
            if proximity:
                annotation += f"[{proximity}]"
            if conflict_delta is not None:
                annotation += f"[Δ={conflict_delta}]"

            conventional = (
                f"{conventional} "
                f"\\quad \\text{{realized as }} {realization}{annotation} "
                f"\\text{{ in }} \\text{{'{entry_name}'}}"
                if conventional else f"{realization}{annotation}"
            )
            lean_comment = f"-- {realization}{annotation} (entry: {entry_name})"
            lean = f"{lean}\n{lean_comment}" if lean else lean_comment

        metadata = {
            "description": description,
            "promoted_atom": promoted_atom,
            "entry_glyph": entry_glyph,
            "proximity": proximity,
            "clink_fragment": fragment,
            "conflict_delta": conflict_delta,
            "promotion": promotion,
            "entry_name": entry_name,
        }

        return PrimitiveMapping(
            primitive_idx=primitive_idx,
            primitive_symbol=symbol,
            conventional_math=conventional,
            lean_expression=lean,
            discipline=self.get_name(),
            metadata=metadata
        )
    
    def compose_expression(self, mappings):
        """Compose mappings into a single expression using conjunction.

        Realization notes (entry glyph, proximity, promotion need) are attached
        per measurement in the composition steps; distant realizations are
        marked as promotion-pending in the steps.
        """
        conventional_parts = [m.conventional_math for m in mappings]
        lean_parts = [m.lean_expression for m in mappings]

        composed_conventional = " \\land ".join(conventional_parts)
        composed_lean = " ∧ ".join(lean_parts)

        composition_steps = []
        for m in mappings:
            meta = getattr(m, "metadata", {}) or {}
            glyph = meta.get("entry_glyph")
            proximity = meta.get("proximity")
            meta_promo = meta.get("promotion")
            note = f"Mapped {m.primitive_symbol}"
            if glyph is not None:
                note += f" (entry glyph {glyph}"
                if proximity:
                    note += f", {proximity}"
                if meta_promo:
                    note += f", promotion {meta_promo.get('from')}→{meta_promo.get('to')}"
                note += ")"
            note += f" to {m.conventional_math}"
            composition_steps.append(note)

        from clink_decomposition.core.models import MathematicalExpression
        return MathematicalExpression(
            conventional=composed_conventional,
            lean=composed_lean,
            primitives_used=[m.primitive_symbol for m in mappings],
            discipline=self.get_name(),
            composition_steps=composition_steps,
            metadata={"mappings": mappings},
        )
