# Mycelium

Mycelium is a practical Python library for fungal-network-inspired ingredient pairing. It treats ingredients as nodes in a flavor mycelium: shared compounds, cuisine affinities, categories, and known culinary pairings form weighted edges. From a few pantry items, the library can grow a network, find substitutions, detect flavor triplets, suggest dishes, score resilience, and reduce food waste with leftover/decomposition ideas.

The project is a Python library first. It also includes a tiny optional console script for smoke testing.

## Features

- Curated graph of 50 common ingredients with:
  - categories
  - cuisine affinities
  - flavor and compound tags
  - dish associations
  - leftover/decomposition notes
- Breadth-first mycelial network growth from seed ingredients, weighted by cuisine substrate.
- Hyphal substitution chains up to 4 hops.
- Symbiotic cluster detection for flavor triplets.
- Spore dispersal dish suggestions from available ingredients.
- Resilience/confidence scoring for pantry or dish plans.
- Decomposition suggestions for wilted, ugly, or leftover ingredients.
- Public importable API from `mycelium`.

## Installation

From the project root:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e .
```

For tests:

```bash
pip install pytest
pytest
```

## Quick usage

```python
from mycelium import FlavorNetwork

net = FlavorNetwork()

# Grow a flavor network from pantry seeds.
grown = net.grow_network(["tomato", "basil"], cuisine="italian", max_depth=2)
for node in grown[:5]:
    print(node.ingredient, node.depth, node.score, node.via, node.shared_signals)

# Find a hyphal substitution chain.
for step in net.substitution_chain("chicken", cuisine="chinese"):
    print(step.ingredient, step.score, step.reason)

# Detect symbiotic triplets.
clusters = net.symbiotic_clusters(["tomato", "basil", "mozzarella", "olive oil", "lemon"], cuisine="italian")
print(clusters[0])

# Suggest dishes from available spores.
ideas = net.spore_dispersal(["rice", "egg", "soy sauce"], cuisine="chinese")
print(ideas[0].dish, ideas[0].missing_bridges)

# Score plan resilience.
report = net.resilience_score(["tomato", "basil", "garlic", "olive oil"], cuisine="italian")
print(report.confidence, report.score, report.rationale)

# Use leftovers.
print(net.decomposition_suggestions(["bread", "spinach"], cuisine="italian"))
```

Convenience functions use a shared default network:

```python
import mycelium

print(mycelium.spore_dispersal(["black bean", "lime", "chili"], cuisine="mexican")[0])
print(mycelium.decomposition_suggestions(["banana"])["banana"]["note"])
```

## Optional CLI smoke test

```bash
PYTHONPATH=src python3 -m mycelium --help
PYTHONPATH=src python3 -m mycelium tomato basil garlic --cuisine italian
```

If installed with `pip install -e .`, the console script is also available:

```bash
mycelium rice egg soy\ sauce --cuisine chinese
```

## API overview

### `FlavorNetwork()`

Creates a graph using the curated ingredient data. Key methods:

- `known_ingredients() -> tuple[str, ...]`
- `ingredient(name) -> Ingredient`
- `pair_score(a, b, cuisine=None) -> float`
- `grow_network(seeds, cuisine=None, max_depth=2, limit=20) -> list[NetworkNode]`
- `substitution_chain(ingredient, cuisine=None, max_hops=4) -> list[SubstitutionStep]`
- `substitution_chains(ingredients, cuisine=None, max_hops=4) -> dict[str, list[SubstitutionStep]]`
- `symbiotic_clusters(pantry=None, cuisine=None, limit=10) -> list[SymbioticCluster]`
- `spore_dispersal(available, cuisine=None, limit=6) -> list[DishSuggestion]`
- `resilience_score(plan, cuisine=None) -> ResilienceReport`
- `decomposition_suggestions(leftovers, cuisine=None) -> dict`

### Data classes

- `Ingredient`: graph node metadata.
- `NetworkNode`: BFS colonization result.
- `SubstitutionStep`: substitution chain hop.
- `SymbioticCluster`: three-ingredient cluster report.
- `DishSuggestion`: suggested dish/fruition body.
- `ResilienceReport`: confidence and weak-point analysis.

### Module-level convenience functions

The package root exports convenience wrappers around a shared default network:

- `default_network()`
- `grow_network(...)`
- `substitution_chain(...)`
- `substitution_chains(...)`
- `symbiotic_clusters(...)`
- `spore_dispersal(...)`
- `resilience_score(...)`
- `decomposition_suggestions(...)`

## Design notes

The graph is deterministic and stdlib-only. Edge weights combine:

1. shared aromatic or taste compounds, such as glutamate, linalool, pyrazine, sulfur, and limonene;
2. shared flavor tags, such as acidic, umami, sweet, nutty, herbal, spicy, and creamy;
3. shared cuisine substrates;
4. same-category substitution affinity;
5. a compact hand-curated list of classic pairings.

This is not a recipe database and does not call external APIs. It is designed as a transparent improvisation aid for home cooks.

## Running tests

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e . pytest
pytest
PYTHONPATH=src python3 -m mycelium --help
```
