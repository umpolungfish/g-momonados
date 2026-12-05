"""
Input Processor: imports and runs the CL8NK/CL9NK navigators

The navigators are vendored in ``clink_decomposition.navigators`` so the
distribution is self-contained; the live imscribing_grammar tree is used as
a fallback import location.
"""

import sys
from importlib import import_module
from typing import Optional, List, Dict, Any


# The 12 CLINK primitives
PRIMITIVE_SYMBOLS = ['⊢', '⊣', '≻', '≺', '⋈', '⊤', '∈', '∋', '⊙', '⊥', '⊞', '⊡']


class NavigatorOutput:
    """Output from CL8NK/CL9NK navigator"""
    def __init__(
        self,
        entry_name: str,
        navigator: str,
        clink_tuple: str = "",
        primitives: List[int] = None,
        primitive_symbols: List[str] = None,
        promoted_atoms: List[str] = None,
        tier: Optional[str] = None,
        distance: Optional[float] = None,
        full_output: str = "",
        raw: Optional[Dict[str, Any]] = None,
        reference_tuple: Optional[str] = None,
        match_count: Optional[int] = None,
        close_count: Optional[int] = None,
        distant_count: Optional[int] = None,
    ):
        self.entry_name = entry_name
        self.navigator = navigator
        self.clink_tuple = clink_tuple
        self.primitives = primitives or []
        self.primitive_symbols = primitive_symbols or []
        self.promoted_atoms = promoted_atoms or []
        self.tier = tier
        self.distance = distance
        self.full_output = full_output
        # Raw navigator result dict: carries per-primitive fragments,
        # proximities, conflicts, and promotions for composition
        self.raw = raw or {}
        self.match_count = match_count
        self.close_count = close_count
        self.distant_count = distant_count


class InputProcessor:
    """
    Processes catalog entries through CL8NK or CL9NK navigators.
    
    Uses direct module imports instead of subprocess calls for better
    performance and reliability.
    """
    
    def __init__(
        self,
        cl8nk_module: Optional[str] = None,
        cl9nk_module: Optional[str] = None
    ):
        # Vendored navigators are canonical; live tree is the fallback
        imscribing_path = "/home/mrnob0dy666/imsgct/imscribing_grammar"
        if imscribing_path not in sys.path:
            sys.path.append(imscribing_path)

        self.cl8nk_module_path = cl8nk_module or "navigators.cl8nk_navigator"
        self.cl9nk_module_path = cl9nk_module or "navigators.cl9nk_navigator"

        # Lazy-loaded modules
        self._cl8nk_module = None
        self._cl9nk_module = None

    def _import_module(self, fallback_name: str):
        """Import a navigator module: vendored first, then the live tree."""
        try:
            return import_module(f"clink_decomposition.navigators.{fallback_name}")
        except ImportError:
            return import_module(f"navigators.{fallback_name}")

    def _get_cl8nk_module(self):
        """Lazy load the CL8NK navigator module"""
        if self._cl8nk_module is None:
            try:
                mod = self._import_module("cl8nk_navigator")
                self._cl8nk_module = mod
                # Initialize the catalog
                mod.load_catalog()
            except ImportError as e:
                raise RuntimeError(f"Cannot import CL8NK navigator: {e}")
        return self._cl8nk_module

    def _get_cl9nk_module(self):
        """Lazy load the CL9NK navigator module"""
        if self._cl9nk_module is None:
            try:
                mod = self._import_module("cl9nk_navigator")
                self._cl9nk_module = mod
                # Initialize the catalog
                mod.load_catalog()
            except ImportError as e:
                raise RuntimeError(f"Cannot import CL9NK navigator: {e}")
        return self._cl9nk_module
    
    def process_entry(self, entry_name: str, navigator: str = "cl8nk") -> 'NavigatorOutput':
        """
        Process a catalog entry through a navigator.
        
        Args:
            entry_name: Name of the catalog entry
            navigator: "cl8nk" or "cl9nk"
            
        Returns:
            NavigatorOutput with structured results
        """
        if navigator not in ["cl8nk", "cl9nk", "both"]:
            raise ValueError(
                f"Navigator must be 'cl8nk', 'cl9nk', or 'both', got '{navigator}'"
            )

        try:
            # Resolve the catalog entry once. Both operators receive this same
            # catalog tuple object; neither face performs a second name lookup.
            # Resolution is exact (name or declared alias). The navigator's
            # substring fallback is a query convenience, not an entry binding:
            # accepting it would silently decompose a different catalog tuple.
            catalog_module = self._get_cl8nk_module()
            catalog_module.load_catalog()
            key = entry_name.lower()
            alias = getattr(catalog_module, "ALIASES", {}).get(key)
            index = getattr(catalog_module, "CATALOG_INDEX", {})
            exact = alias if alias in index else (
                entry_name if entry_name in index else next(
                    (name for name in index if name.lower() == key), None
                )
            )
            if exact is None:
                near = sorted(name for name in index if key in name.lower())[:8]
                hint = f" Did you mean: {', '.join(near)}?" if near else ""
                raise ValueError(
                    f"System '{entry_name}' is not an exact catalog entry or alias.{hint}"
                )
            sys_info = catalog_module.resolve_system(exact)
            if sys_info is None:
                raise ValueError(f"System '{entry_name}' was not found in the catalog")
            tuple_data = sys_info.get("tuple")
            if not isinstance(tuple_data, dict) or not tuple_data:
                raise ValueError(f"Catalog entry '{entry_name}' has no readable tuple")
            canonical_name = sys_info.get("name", entry_name)
            description = sys_info.get("description", "")

            faces_to_run = ("cl8nk", "cl9nk") if navigator == "both" else (navigator,)
            face_outputs = {}
            for face in faces_to_run:
                module = (
                    self._get_cl8nk_module()
                    if face == "cl8nk"
                    else self._get_cl9nk_module()
                )
                # Pass the exact resolved tuple to the face formula generator.
                result = module.generate_formula(tuple_data, canonical_name)
                if result.get("status") == "error":
                    raise RuntimeError(result.get("message", "formula generation failed"))
                # Preserve the selected input verbatim for downstream comparison.
                result["tuple"] = tuple_data
                result["status"] = "ok"
                result["description"] = description
                face_outputs[face] = self._parse_result(
                    canonical_name, face, result
                )
        except Exception as e:
            raise RuntimeError(
                f"Navigator {navigator} failed for entry '{entry_name}': {e}"
            ) from e

        if navigator == "both":
            faces = face_outputs
            promoted = [
                f"{face.upper()}:{atom}"
                for face, output in faces.items()
                for atom in output.promoted_atoms
            ]
            raw_faces = {face: output.raw for face, output in faces.items()}
            face_metrics = {
                face: {"tier": output.tier, "distance": output.distance}
                for face, output in faces.items()
            }
            description = next(
                (raw.get("description") for raw in raw_faces.values()
                 if raw.get("description")), entry_name
            )
            return NavigatorOutput(
                entry_name=canonical_name,
                navigator="both",
                clink_tuple="\n".join(
                    f"{face.upper()}: {output.clink_tuple}"
                    for face, output in faces.items()
                ),
                primitives=list(range(len(PRIMITIVE_SYMBOLS))),
                primitive_symbols=list(PRIMITIVE_SYMBOLS),
                promoted_atoms=promoted,
                tier=" / ".join(
                    f"{face.upper()} {output.tier or 'unknown'}"
                    for face, output in faces.items()
                ),
                raw={
                    "faces": raw_faces,
                    "face_metrics": face_metrics,
                    "description": description,
                    "catalog_tuple": tuple_data,
                },
                full_output=str(raw_faces),
            )
        return face_outputs[navigator]
    
    def _parse_result(
        self, 
        entry_name: str, 
        navigator: str,
        result: Dict[str, Any]
    ) -> NavigatorOutput:
        """Parse navigator result dict into NavigatorOutput"""
        
        # Get the tuple dict from result
        tuple_dict = result.get("tuple", {})
        
        # Build the CLINK tuple string
        tuple_parts = []
        for key in PRIMITIVE_SYMBOLS:
            val = tuple_dict.get(key, "")
            tuple_parts.append(val)
        clink_tuple = "⟨" + "⋅".join(tuple_parts) + "⟩"
        
        # Extract primitives as indices
        primitives = []
        primitive_symbols = []
        for idx, key in enumerate(PRIMITIVE_SYMBOLS):
            val = tuple_dict.get(key, "")
            if val and val in key:  # Check if it's a valid value for this primitive
                primitives.append(idx)
                primitive_symbols.append(key)
            elif val:  # Some value, try to map it
                primitives.append(idx)
                primitive_symbols.append(val)
        
        # Get promoted atoms from formula_decomposition or structural_algebra
        promoted_atoms = result.get("promoted_atoms", [])
        if not promoted_atoms:
            # Try to extract from formula_decomposition
            formula_decomp = result.get("formula_decomposition", {})
            atom_details = formula_decomp.get("promoted_atom_details", [])
            promoted_atoms = [detail.get("atom", "") for detail in atom_details if detail.get("atom")]
        
        # Get tier
        tier = result.get("tier") or result.get("ouroborocity_tier")
        if not tier:
            structural_algebra = result.get("structural_algebra", {})
            tier = structural_algebra.get("ouroboricity_tier")
        
        # Get distance
        distance = result.get("distance_from_cl8nk") or result.get("distance_from_cl9nk")
        if not distance:
            structural_algebra = result.get("structural_algebra", {})
            distance = structural_algebra.get("distance_from_cl8nk") or structural_algebra.get("distance_from_cl9nk")
        
        # Get counts
        structural_algebra = result.get("structural_algebra", {})
        match_count = structural_algebra.get("match_count")
        close_count = structural_algebra.get("close_count")
        distant_count = structural_algebra.get("distant_count")
        
        # Reference tuple
        reference_tuple = None
        if "reference" in result:
            reference_tuple = str(result["reference"])
        
        return NavigatorOutput(
            entry_name=entry_name,
            navigator=navigator,
            clink_tuple=clink_tuple,
            primitives=primitives,
            primitive_symbols=primitive_symbols,
            promoted_atoms=promoted_atoms,
            tier=tier,
            distance=float(distance) if distance else None,
            full_output=str(result),
            raw=result,
            reference_tuple=reference_tuple,
            match_count=int(match_count) if match_count else None,
            close_count=int(close_count) if close_count else None,
            distant_count=int(distant_count) if distant_count else None
        )
    
    def test_navigator(self, navigator: str = "cl8nk") -> bool:
        """Test if a navigator is available and working"""
        try:
            if navigator == "cl8nk":
                mod = self._get_cl8nk_module()
                # Try to get catalog stats
                return mod.catalog_stats().get("total_entries", 0) > 0
            else:
                mod = self._get_cl9nk_module()
                return mod.catalog_stats().get("total_entries", 0) > 0
        except:
            return False
    
    def list_entries(self, navigator: str = "cl8nk") -> List[str]:
        """List all catalog entries for a navigator"""
        try:
            if navigator == "both":
                return sorted(
                    set(self.list_entries("cl8nk"))
                    & set(self.list_entries("cl9nk"))
                )
            if navigator == "cl8nk":
                mod = self._get_cl8nk_module()
            else:
                mod = self._get_cl9nk_module()
            return mod.list_catalog_systems() or []
        except:
            return []
