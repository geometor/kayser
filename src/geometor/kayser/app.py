"""Command-line interface for ``geometor.kayser``."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from .audio import export_scala_scl, lambdoma_scale_ratios
from .duality import prove_dur_moll_duality
from .ektypik import verify_complication_series
from .figures import generate_all_figures
from .paestum import verify_paestum_ratios
from .plantarum import verify_pentagonal_third_identity
from .teilungskanon import verify_teilungskanon_invariants

__all__ = [
    "build_parser",
    "main",
    "run",
]


def build_parser() -> argparse.ArgumentParser:
    """Construct the command-line argument parser.

    Returns:
        Configured :class:`argparse.ArgumentParser` instance.
    """
    parser = argparse.ArgumentParser(
        prog="kayser",
        description=(
            "Exact symbolic Pythagorean harmonics, projective Lambdoma lattice, "
            "straightedge Teilungskanon, Goldschmidt Ektypik, Harmonia Plantarum, "
            "and Web Audio tuning studio honoring Hans Kayser (1891-1964)"
        ),
    )
    parser.add_argument(
        "--figures",
        action="store_true",
        help="Regenerate all four calibrated .euclid-graphic catalog SVG figures.",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="Run exact symbolic verification across all harmonic modules.",
    )
    parser.add_argument(
        "--scala",
        type=int,
        metavar="ORDER",
        help="Print a Scala .scl file for the N x N Lambdoma (e.g. --scala 8).",
    )
    return parser


def run(argv: Sequence[str] | None = None) -> int:
    """Execute the command-line workflow.

    Args:
        argv: Optional sequence of CLI arguments (defaults to empty list when ``None``).

    Returns:
        Exit code (``0`` on success, non-zero if verification fails).
    """
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else [])

    if args.figures:
        written = generate_all_figures()
        for path in written:
            print(f"Wrote {path}")

    if args.scala is not None:
        ratios = lambdoma_scale_ratios(order=args.scala)
        print(
            export_scala_scl(
                ratios,
                name=f"kayser_lambdoma_{args.scala}",
                description=f"Exact {args.scala}x{args.scala} Lambdoma scale",
            ),
            end="",
        )

    if args.verify:
        duality_ok = prove_dur_moll_duality().proved
        canon_ok = verify_teilungskanon_invariants(max_n=6)
        ektypik_ok = verify_complication_series(3).unimodular_neighbors
        _, pent_ok = verify_pentagonal_third_identity()
        paestum_ok = verify_paestum_ratios()
        if not all((duality_ok, canon_ok, ektypik_ok, pent_ok, paestum_ok)):
            return 1
        print("All geometor.kayser exact symbolic invariants verified.")

    return 0


def main() -> None:
    """Console-script entry point."""
    raise SystemExit(run())
