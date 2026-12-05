"""
Vendored CL8NK/CL9NK navigators.

These are the catalog-native navigator modules from imscribing_grammar,
vendored into the clink-decomposition distribution so the whole pipeline is
installable as one package. To refresh against the live source tree:

    python3 -m clink_decomposition.navigators.sync_navigators

The catalog is resolved at runtime from $MOMONADOS_CATALOG or
$IG_CATALOG, defaulting to ~/.imscrbgrmr/catalog.json (the referenced
catalog).
"""

from .cl8nk_navigator import *  # noqa: F401,F403
from . import cl8nk_navigator, cl9nk_navigator  # noqa: F401

__all__ = ["cl8nk_navigator", "cl9nk_navigator"]
