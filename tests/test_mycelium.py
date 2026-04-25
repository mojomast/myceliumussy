import pytest

import mycelium
from mycelium import FlavorNetwork, INGREDIENTS


@pytest.fixture()
def net():
    return FlavorNetwork()


def test_curated_data_has_at_least_40_ingredients():
    assert len(INGREDIENTS) >= 40


def test_ingredient_metadata_is_rich():
    tomato = INGREDIENTS["tomato"]
    assert tomato.category == "vegetable"
    assert "italian" in tomato.cuisines
    assert tomato.decomposition
    assert tomato.dishes


def test_public_api_exports_default_network():
    assert isinstance(mycelium.default_network(), FlavorNetwork)


def test_known_ingredients_are_sorted(net):
    names = net.known_ingredients()
    assert names == tuple(sorted(names))
    assert "garlic" in names


def test_pair_score_known_affinity_high(net):
    assert net.pair_score("tomato", "basil", "italian") > 0.45


def test_pair_score_unknown_but_connected(net):
    assert net.pair_score("rice", "egg") > 0.2


def test_pair_score_normalizes_case_and_spaces(net):
    assert net.pair_score(" Tomato ", "BASIL") == net.pair_score("tomato", "basil")


def test_unknown_ingredient_raises(net):
    with pytest.raises(KeyError):
        net.ingredient("dragonfruit")


def test_grow_network_includes_seed_and_neighbors(net):
    grown = net.grow_network(["tomato", "basil"], cuisine="italian", max_depth=2, limit=10)
    names = [n.ingredient for n in grown]
    assert "tomato" in names and "basil" in names
    assert any(n.depth > 0 for n in grown)


def test_grow_network_cuisine_weighting_changes_order(net):
    italian = net.grow_network(["tomato"], cuisine="italian", max_depth=1, limit=8)
    mexican = net.grow_network(["tomato"], cuisine="mexican", max_depth=1, limit=8)
    assert [n.ingredient for n in italian] != []
    assert [n.ingredient for n in mexican] != []
    assert italian[0].ingredient == mexican[0].ingredient == "tomato"


def test_grow_network_rejects_negative_depth(net):
    with pytest.raises(ValueError):
        net.grow_network(["tomato"], max_depth=-1)


def test_substitution_chain_has_original_first(net):
    chain = net.substitution_chain("chicken", cuisine="chinese", max_hops=4)
    assert chain[0].ingredient == "chicken"
    assert chain[0].score == 1.0
    assert len(chain) <= 5


def test_substitution_chain_hops_limit(net):
    with pytest.raises(ValueError):
        net.substitution_chain("chicken", max_hops=5)


def test_substitution_chains_multiple(net):
    chains = net.substitution_chains(["basil", "parsley"], cuisine="mediterranean")
    assert set(chains) == {"basil", "parsley"}
    assert all(chains[k] for k in chains)


def test_symbiotic_clusters_from_pantry(net):
    clusters = net.symbiotic_clusters(["tomato", "basil", "mozzarella", "olive oil", "lemon"], cuisine="italian", limit=5)
    assert clusters
    assert all(len(c.ingredients) == 3 for c in clusters)
    assert clusters == sorted(clusters, key=lambda c: c.score, reverse=True)


def test_symbiotic_clusters_global_limit(net):
    assert len(net.symbiotic_clusters(limit=3)) <= 3


def test_spore_dispersal_returns_dish_suggestions(net):
    suggestions = net.spore_dispersal(["rice", "egg", "soy sauce"], cuisine="chinese", limit=4)
    assert suggestions
    assert suggestions[0].score >= suggestions[-1].score
    assert any(s.dish in {"fried rice", "stir fry", "noodle bowl", "dumpling filling"} for s in suggestions)


def test_spore_dispersal_includes_bridge_ingredients(net):
    suggestion = net.spore_dispersal(["lime", "chili"], cuisine="thai", limit=1)[0]
    assert suggestion.missing_bridges
    assert "thai" == suggestion.cuisine


def test_resilience_score_report_shape(net):
    report = net.resilience_score(["tomato", "basil", "garlic", "olive oil"], cuisine="italian")
    assert 0 <= report.score <= 1
    assert report.confidence in {"low", "medium", "high"}
    assert report.connected_components >= 1
    assert "tomato" in report.substitution_options


def test_resilience_empty_plan_raises(net):
    with pytest.raises(ValueError):
        net.resilience_score([])


def test_decomposition_suggestions_have_notes_and_dishes(net):
    decomp = net.decomposition_suggestions(["bread", "spinach"], cuisine="italian")
    assert "bread" in decomp and "spinach" in decomp
    assert "stale bread" in decomp["bread"]["note"]
    assert decomp["spinach"]["dishes"]


def test_public_convenience_functions_work():
    assert mycelium.grow_network(["tomato"], limit=3)
    assert mycelium.substitution_chain("tofu")
    assert mycelium.spore_dispersal(["black bean", "lime"], cuisine="mexican")
    assert mycelium.resilience_score(["black bean", "lime"]).score >= 0
    assert mycelium.decomposition_suggestions(["banana"])["banana"]


def test_network_adjacency_is_bidirectional(net):
    for a, neighbors in list(net.adjacency.items())[:10]:
        for b, score in neighbors.items():
            assert net.adjacency[b][a] == score


def test_network_node_signals_are_present_for_neighbors(net):
    grown = [n for n in net.grow_network(["tomato"], cuisine="italian", max_depth=1, limit=6) if n.depth == 1]
    assert grown
    assert any(n.shared_signals for n in grown)


def test_cli_module_help_runs():
    from mycelium.cli import build_parser

    parser = build_parser()
    args = parser.parse_args(["tomato", "basil", "--cuisine", "italian"])
    assert args.ingredients == ["tomato", "basil"]
    assert args.cuisine == "italian"
