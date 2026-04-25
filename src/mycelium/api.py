"""Public convenience API for Mycelium."""
from __future__ import annotations

from typing import Optional, Sequence

from .network import FlavorNetwork

_DEFAULT = FlavorNetwork()


def default_network() -> FlavorNetwork:
    """Return the shared curated flavor network instance."""
    return _DEFAULT


def grow_network(seeds: Sequence[str], cuisine: Optional[str] = None, max_depth: int = 2, limit: int = 20):
    return _DEFAULT.grow_network(seeds, cuisine, max_depth, limit)


def substitution_chain(ingredient: str, cuisine: Optional[str] = None, max_hops: int = 4):
    return _DEFAULT.substitution_chain(ingredient, cuisine, max_hops)


def substitution_chains(ingredients: Sequence[str], cuisine: Optional[str] = None, max_hops: int = 4):
    return _DEFAULT.substitution_chains(ingredients, cuisine, max_hops)


def symbiotic_clusters(pantry: Optional[Sequence[str]] = None, cuisine: Optional[str] = None, limit: int = 10):
    return _DEFAULT.symbiotic_clusters(pantry, cuisine, limit)


def spore_dispersal(available: Sequence[str], cuisine: Optional[str] = None, limit: int = 6):
    return _DEFAULT.spore_dispersal(available, cuisine, limit)


def resilience_score(plan: Sequence[str], cuisine: Optional[str] = None):
    return _DEFAULT.resilience_score(plan, cuisine)


def decomposition_suggestions(leftovers: Sequence[str], cuisine: Optional[str] = None):
    return _DEFAULT.decomposition_suggestions(leftovers, cuisine)
