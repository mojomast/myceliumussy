"""Mycelium: fungal-network-inspired ingredient pairing.

The package exposes a curated ingredient graph and algorithms for cuisine-
weighted network growth, hyphal substitution chains, symbiotic flavor triplets,
spore-dispersed dish ideas, resilience scoring, and leftover decomposition.
"""
from .api import (
    decomposition_suggestions,
    default_network,
    grow_network,
    resilience_score,
    spore_dispersal,
    substitution_chain,
    substitution_chains,
    symbiotic_clusters,
)
from .data import INGREDIENTS, Ingredient
from .network import DishSuggestion, FlavorNetwork, NetworkNode, ResilienceReport, SubstitutionStep, SymbioticCluster

__all__ = [
    "DishSuggestion",
    "FlavorNetwork",
    "INGREDIENTS",
    "Ingredient",
    "NetworkNode",
    "ResilienceReport",
    "SubstitutionStep",
    "SymbioticCluster",
    "decomposition_suggestions",
    "default_network",
    "grow_network",
    "resilience_score",
    "spore_dispersal",
    "substitution_chain",
    "substitution_chains",
    "symbiotic_clusters",
]

__version__ = "0.1.0"
