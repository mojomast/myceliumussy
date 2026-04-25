"""Console smoke-test entry point for Mycelium."""
from __future__ import annotations

import argparse

from .api import resilience_score, spore_dispersal


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Mycelium ingredient-pairing recommendation smoke test")
    parser.add_argument("ingredients", nargs="*", default=["tomato", "basil", "garlic"], help="available ingredients")
    parser.add_argument("--cuisine", "-c", default=None, help="optional cuisine substrate, e.g. italian or thai")
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    suggestions = spore_dispersal(args.ingredients, args.cuisine, limit=1)
    report = resilience_score(args.ingredients, args.cuisine)
    if suggestions:
        suggestion = suggestions[0]
        print(f"Mycelium recommends: {suggestion.cuisine} {suggestion.dish}")
        print(f"Use: {', '.join(suggestion.ingredients)}")
        if suggestion.missing_bridges:
            print(f"Bridge spores: {', '.join(suggestion.missing_bridges)}")
        print(f"Confidence: {report.confidence} ({report.score:.2f})")
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
