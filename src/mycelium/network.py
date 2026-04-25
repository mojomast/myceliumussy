"""Core graph algorithms for fungal-network-inspired ingredient pairing."""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from itertools import combinations
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Set, Tuple

from .data import DISH_TEMPLATES, INGREDIENTS, KNOWN_AFFINITIES, SYMBIOTIC_ARCHETYPES, Ingredient


@dataclass(frozen=True)
class NetworkNode:
    """A colonized ingredient reached during network growth."""

    ingredient: str
    depth: int
    score: float
    via: Optional[str]
    shared_signals: Tuple[str, ...]


@dataclass(frozen=True)
class SubstitutionStep:
    """One hop in a hyphal substitution chain."""

    ingredient: str
    score: float
    reason: str


@dataclass(frozen=True)
class SymbioticCluster:
    """A flavor triplet whose combined signals form a stable culinary cluster."""

    ingredients: Tuple[str, str, str]
    score: float
    cuisines: Tuple[str, ...]
    shared_flavors: Tuple[str, ...]
    archetype: str


@dataclass(frozen=True)
class DishSuggestion:
    """A dish idea dispersed from available pantry spores."""

    dish: str
    cuisine: str
    ingredients: Tuple[str, ...]
    missing_bridges: Tuple[str, ...]
    score: float
    rationale: str


@dataclass(frozen=True)
class ResilienceReport:
    """Confidence and failure-mode report for a pantry or dish plan."""

    score: float
    confidence: str
    connected_components: int
    substitution_options: Mapping[str, Tuple[str, ...]]
    weak_points: Tuple[str, ...]
    rationale: str


class FlavorNetwork:
    """Ingredient graph grown from shared compounds, cuisines, and affinities.

    Parameters
    ----------
    ingredients:
        Optional custom ingredient mapping. By default the curated library data
        with 50 common ingredients is used.
    """

    def __init__(self, ingredients: Optional[Mapping[str, Ingredient]] = None) -> None:
        self.ingredients: Dict[str, Ingredient] = dict(ingredients or INGREDIENTS)
        self._adjacency: Dict[str, Dict[str, float]] = self._build_adjacency()

    @property
    def adjacency(self) -> Mapping[str, Mapping[str, float]]:
        """Weighted graph adjacency map."""
        return self._adjacency

    def normalize(self, name: str) -> str:
        key = name.strip().lower()
        if key not in self.ingredients:
            raise KeyError(f"Unknown ingredient: {name!r}")
        return key

    def known_ingredients(self) -> Tuple[str, ...]:
        return tuple(sorted(self.ingredients))

    def ingredient(self, name: str) -> Ingredient:
        return self.ingredients[self.normalize(name)]

    def pair_score(self, a: str, b: str, cuisine: Optional[str] = None) -> float:
        """Return weighted compatibility from 0.0 to 1.0."""
        a_key, b_key = self.normalize(a), self.normalize(b)
        if a_key == b_key:
            return 1.0
        base = self._adjacency.get(a_key, {}).get(b_key, 0.0)
        if cuisine:
            cuisine_key = cuisine.lower()
            if cuisine_key in self.ingredients[a_key].cuisines and cuisine_key in self.ingredients[b_key].cuisines:
                base += 0.12
            elif cuisine_key in self.ingredients[a_key].cuisines or cuisine_key in self.ingredients[b_key].cuisines:
                base += 0.04
        return round(min(base, 1.0), 3)

    def grow_network(self, seeds: Sequence[str], cuisine: Optional[str] = None, max_depth: int = 2, limit: int = 20) -> List[NetworkNode]:
        """Grow a mycelial network from seed ingredients using BFS.

        Cuisine acts as substrate: ingredients in that cuisine receive extra
        edge weight and are visited earlier.
        """
        if max_depth < 0:
            raise ValueError("max_depth must be non-negative")
        seed_keys = [self.normalize(s) for s in seeds]
        visited: Set[str] = set(seed_keys)
        queue = deque((s, 0, None, 1.0, ()) for s in seed_keys)
        results: List[NetworkNode] = []
        while queue and len(results) < max(limit, len(seed_keys)):
            current, depth, via, score, signals = queue.popleft()
            results.append(NetworkNode(current, depth, round(score, 3), via, tuple(signals)))
            if depth >= max_depth:
                continue
            neighbors = sorted(
                self._adjacency[current],
                key=lambda n: self.pair_score(current, n, cuisine),
                reverse=True,
            )
            for nb in neighbors:
                if nb in visited:
                    continue
                edge_score = self.pair_score(current, nb, cuisine)
                if edge_score < 0.18:
                    continue
                visited.add(nb)
                shared = self._signals_between(current, nb)
                queue.append((nb, depth + 1, current, score * edge_score, shared))
        return sorted(results, key=lambda n: (n.depth, -n.score, n.ingredient))[:limit]

    def substitution_chain(self, ingredient: str, cuisine: Optional[str] = None, max_hops: int = 4) -> List[SubstitutionStep]:
        """Return a hyphal substitution chain up to four hops deep.

        The chain favors same-category replacements, but can bridge across
        neighboring categories when flavors/cuisines strongly overlap.
        """
        if max_hops < 1 or max_hops > 4:
            raise ValueError("max_hops must be between 1 and 4")
        start = self.normalize(ingredient)
        used = {start}
        chain: List[SubstitutionStep] = [SubstitutionStep(start, 1.0, "original ingredient")]
        current = start
        for _ in range(max_hops):
            candidates = [n for n in self._adjacency[current] if n not in used]
            if not candidates:
                break
            candidates.sort(key=lambda n: self._substitution_score(start, current, n, cuisine), reverse=True)
            best = candidates[0]
            score = self._substitution_score(start, current, best, cuisine)
            if score < 0.2:
                break
            used.add(best)
            reason = self._substitution_reason(start, best, cuisine)
            chain.append(SubstitutionStep(best, round(score, 3), reason))
            current = best
        return chain

    def substitution_chains(self, ingredients: Sequence[str], cuisine: Optional[str] = None, max_hops: int = 4) -> Dict[str, List[SubstitutionStep]]:
        return {self.normalize(i): self.substitution_chain(i, cuisine, max_hops) for i in ingredients}

    def symbiotic_clusters(self, pantry: Optional[Sequence[str]] = None, cuisine: Optional[str] = None, limit: int = 10) -> List[SymbioticCluster]:
        """Detect stable flavor triplets (triangle/clique-like clusters)."""
        nodes = [self.normalize(i) for i in pantry] if pantry else list(self.ingredients)
        clusters: List[SymbioticCluster] = []
        for a, b, c in combinations(sorted(set(nodes)), 3):
            pair_scores = [self.pair_score(a, b, cuisine), self.pair_score(a, c, cuisine), self.pair_score(b, c, cuisine)]
            if min(pair_scores) < 0.16:
                continue
            flavors = self.ingredients[a].flavors | self.ingredients[b].flavors | self.ingredients[c].flavors
            shared = self.ingredients[a].flavors & self.ingredients[b].flavors & self.ingredients[c].flavors
            archetype = self._matching_archetype(flavors)
            cuisines = sorted(self.ingredients[a].cuisines & self.ingredients[b].cuisines & self.ingredients[c].cuisines)
            if cuisine and cuisine.lower() in cuisines:
                cuisine_bonus = 0.15
            else:
                cuisine_bonus = 0.0
            diversity = len({self.ingredients[x].category for x in (a, b, c)}) / 10
            score = min(sum(pair_scores) / 3 + diversity + cuisine_bonus + (0.12 if archetype != "balanced trio" else 0), 1.0)
            if score >= 0.32:
                clusters.append(SymbioticCluster((a, b, c), round(score, 3), tuple(cuisines), tuple(sorted(shared)), archetype))
        return sorted(clusters, key=lambda cl: cl.score, reverse=True)[:limit]

    def spore_dispersal(self, available: Sequence[str], cuisine: Optional[str] = None, limit: int = 6) -> List[DishSuggestion]:
        """Suggest dish fruiting bodies from available ingredient spores."""
        avail = [self.normalize(i) for i in available]
        cuisine_scores: Dict[str, float] = {}
        for name in avail:
            for c in self.ingredients[name].cuisines:
                cuisine_scores[c] = cuisine_scores.get(c, 0.0) + (1.2 if c == (cuisine or "").lower() else 1.0)
        if cuisine:
            cuisine_scores[cuisine.lower()] = cuisine_scores.get(cuisine.lower(), 0.0) + 1.5
        ranked_cuisines = sorted(cuisine_scores, key=cuisine_scores.get, reverse=True) or ["american"]
        suggestions: List[DishSuggestion] = []
        for c in ranked_cuisines[:5]:
            for template in DISH_TEMPLATES.get(c, ["improvised bowl"]):
                grown = self.grow_network(avail, c, max_depth=1, limit=12)
                bridges = [n.ingredient for n in grown if n.ingredient not in avail][:3]
                score = self._dish_score(avail, c, bridges)
                if cuisine and c == cuisine.lower():
                    score = min(1.0, score + 0.05)
                used = tuple(sorted(avail + bridges[:2]))
                rationale = f"{c.title()} substrate connects {', '.join(avail[:4])}; add {', '.join(bridges[:2]) or 'no bridge'} for stronger colonization."
                suggestions.append(DishSuggestion(template, c, used, tuple(bridges), round(score, 3), rationale))
        dedup: Dict[Tuple[str, str], DishSuggestion] = {}
        for s in suggestions:
            key = (s.cuisine, s.dish)
            if key not in dedup or s.score > dedup[key].score:
                dedup[key] = s
        return sorted(dedup.values(), key=lambda s: s.score, reverse=True)[:limit]

    def resilience_score(self, plan: Sequence[str], cuisine: Optional[str] = None) -> ResilienceReport:
        """Rate how confidently a pantry/dish plan survives substitutions."""
        nodes = [self.normalize(i) for i in plan]
        if not nodes:
            raise ValueError("plan must contain at least one ingredient")
        components = self._components(nodes, cuisine)
        pair_count = 0
        pair_total = 0.0
        for a, b in combinations(nodes, 2):
            pair_count += 1
            pair_total += self.pair_score(a, b, cuisine)
        connectivity = 1.0 / components
        avg_pair = pair_total / pair_count if pair_count else 1.0
        subs = {n: tuple(step.ingredient for step in self.substitution_chain(n, cuisine, 3)[1:]) for n in nodes}
        sub_factor = sum(1 for v in subs.values() if v) / len(nodes)
        score = round(min(1.0, 0.45 * connectivity + 0.35 * avg_pair + 0.20 * sub_factor), 3)
        weak = tuple(n for n in nodes if not subs[n] or all(self.pair_score(n, other, cuisine) < 0.2 for other in nodes if other != n))
        confidence = "high" if score >= 0.7 else "medium" if score >= 0.45 else "low"
        rationale = f"{components} component(s), average pair strength {avg_pair:.2f}, substitution coverage {sub_factor:.0%}."
        return ResilienceReport(score, confidence, components, subs, weak, rationale)

    def decomposition_suggestions(self, leftovers: Sequence[str], cuisine: Optional[str] = None) -> Dict[str, Dict[str, object]]:
        """Suggest uses for wilted, ugly, or leftover ingredients."""
        result: Dict[str, Dict[str, object]] = {}
        for item in leftovers:
            name = self.normalize(item)
            grown = [n.ingredient for n in self.grow_network([name], cuisine, 1, 6) if n.ingredient != name]
            dishes = self.spore_dispersal([name], cuisine, 3)
            result[name] = {
                "note": self.ingredients[name].decomposition,
                "bridges": tuple(grown[:4]),
                "dishes": tuple(d.dish for d in dishes),
            }
        return result

    def _build_adjacency(self) -> Dict[str, Dict[str, float]]:
        adj: Dict[str, Dict[str, float]] = {k: {} for k in self.ingredients}
        for a, b in combinations(self.ingredients, 2):
            score = self._raw_pair_score(a, b)
            if score >= 0.14:
                adj[a][b] = round(score, 3)
                adj[b][a] = round(score, 3)
        return adj

    def _raw_pair_score(self, a: str, b: str) -> float:
        ia, ib = self.ingredients[a], self.ingredients[b]
        compounds = len(ia.compounds & ib.compounds) * 0.16
        flavors = len(ia.flavors & ib.flavors) * 0.11
        cuisines = len(ia.cuisines & ib.cuisines) * 0.07
        category = 0.08 if ia.category == ib.category else 0.0
        known = 0.28 if frozenset((a, b)) in KNOWN_AFFINITIES else 0.0
        complement = 0.0
        union_flavors = ia.flavors | ib.flavors
        if "acidic" in union_flavors and ("fatty" in union_flavors or "rich" in union_flavors or "creamy" in union_flavors):
            complement += 0.05
        if "spicy" in union_flavors and ("sweet" in union_flavors or "creamy" in union_flavors):
            complement += 0.05
        if "umami" in union_flavors and ("herbal" in union_flavors or "acidic" in union_flavors):
            complement += 0.04
        return min(1.0, compounds + flavors + cuisines + category + known + complement)

    def _signals_between(self, a: str, b: str) -> Tuple[str, ...]:
        ia, ib = self.ingredients[a], self.ingredients[b]
        signals = set((ia.compounds & ib.compounds) | (ia.flavors & ib.flavors) | (ia.cuisines & ib.cuisines))
        if frozenset((a, b)) in KNOWN_AFFINITIES:
            signals.add("known affinity")
        return tuple(sorted(signals))

    def _substitution_score(self, original: str, current: str, candidate: str, cuisine: Optional[str]) -> float:
        io, ic = self.ingredients[original], self.ingredients[candidate]
        score = self.pair_score(current, candidate, cuisine) * 0.55 + self.pair_score(original, candidate, cuisine) * 0.25
        if io.category == ic.category:
            score += 0.22
        elif io.category in {"protein", "legume"} and ic.category in {"protein", "legume"}:
            score += 0.13
        elif io.category in {"herb", "spice"} and ic.category in {"herb", "spice"}:
            score += 0.10
        return min(1.0, score)

    def _substitution_reason(self, original: str, candidate: str, cuisine: Optional[str]) -> str:
        io, ic = self.ingredients[original], self.ingredients[candidate]
        bits = []
        if io.category == ic.category:
            bits.append(f"same {io.category} category")
        shared_flavors = sorted(io.flavors & ic.flavors)
        if shared_flavors:
            bits.append("shared flavors: " + ", ".join(shared_flavors[:3]))
        if cuisine and cuisine.lower() in ic.cuisines:
            bits.append(f"fits {cuisine.lower()} substrate")
        return "; ".join(bits) or "connected by neighboring flavor compounds"

    def _matching_archetype(self, flavors: Set[str]) -> str:
        for archetype in SYMBIOTIC_ARCHETYPES:
            if archetype <= flavors:
                return " + ".join(sorted(archetype))
        if {"salty", "acidic"} <= flavors and ({"rich"} & flavors or {"fatty"} & flavors):
            return "acid + salt + fat"
        return "balanced trio"

    def _dish_score(self, avail: Sequence[str], cuisine: str, bridges: Sequence[str]) -> float:
        cuisine_fit = sum(1 for a in avail if cuisine in self.ingredients[a].cuisines) / max(1, len(avail))
        bridge_strength = sum(self.pair_score(a, b, cuisine) for a in avail for b in bridges) / max(1, len(avail) * max(1, len(bridges)))
        diversity = len({self.ingredients[a].category for a in avail}) / 8
        return min(1.0, 0.45 * cuisine_fit + 0.35 * bridge_strength + 0.20 * diversity)

    def _components(self, nodes: Sequence[str], cuisine: Optional[str]) -> int:
        remaining = set(nodes)
        count = 0
        while remaining:
            count += 1
            start = remaining.pop()
            q = deque([start])
            while q:
                cur = q.popleft()
                for nb in list(remaining):
                    if self.pair_score(cur, nb, cuisine) >= 0.18:
                        remaining.remove(nb)
                        q.append(nb)
        return count
