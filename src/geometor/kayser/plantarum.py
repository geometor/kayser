r"""Botanical harmonics, Fibonacci Lambdoma convergents, and floral symmetries.

Formalizes the exact mathematical structures underlying Hans Kayser's
*Harmonia Plantarum* (1943) in 100% exact symbolic algebra over
:math:`\mathbb{Q}` and :math:`\mathbb{Q}(\phi)`:

- Fibonacci Lambdoma lattice coordinates :math:`(F_n, F_{n+2})` whose ratios
  :math:`F_n / F_{n+2}` converge alternatingly to the golden divergence fraction
  :math:`\phi^{-2} = \frac{3 - \sqrt{5}}{2}` (and duals :math:`(F_{n+2}, F_n) \to \phi^2`).
- Exact diamond identity :math:`(F_n - F_{n+2},\; F_n + F_{n+2}) = (-F_{n+1},\; L_{n+1})`,
  uniting Fibonacci numbers with Lucas numbers along the phyllotaxis spiral ray.
- Exact Cassini identity :math:`F_{n+1}^2 - F_n F_{n+2} = (-1)^n`.
- Exact 3-fold, 5-fold, and 6-fold floral harmonic ratios and Rational Trigonometry
  spreads, including the pentagonal sum law
  :math:`\operatorname{spread}(\pi/5) + \operatorname{spread}(2\pi/5) = 5/4`
  (the exact Ptolemaic major third!).
"""

from __future__ import annotations

from dataclasses import dataclass

import sympy as sp

from .lambdoma import lambdoma_diamond_coords, octave_reduce

__all__ = [
    "PHI",
    "PHI_INV_SQ",
    "PHI_SQ",
    "FibonacciLambdomaPoint",
    "FloralSymmetryRecord",
    "fibonacci_lambdoma_chain",
    "fibonacci_lambdoma_point",
    "floral_symmetry_catalog",
    "verify_cassini_identity",
    "verify_pentagonal_third_identity",
]

PHI: sp.Expr = (sp.Integer(1) + sp.sqrt(5)) / sp.Integer(2)
PHI_SQ: sp.Expr = sp.simplify(PHI**2)
PHI_INV_SQ: sp.Expr = sp.simplify(sp.Integer(1) / PHI**2)


@dataclass(frozen=True, slots=True)
class FibonacciLambdomaPoint:
    """Exact Fibonacci phyllotaxis lattice node :math:`(F_n, F_{n+2})` in the Lambdoma."""

    n: int
    p: sp.Integer
    q: sp.Integer
    ratio: sp.Rational
    dual_ratio: sp.Rational
    diamond_coords: tuple[sp.Integer, sp.Integer]
    lucas_depth: sp.Integer
    cassini_value: sp.Integer
    divergence_error: sp.Expr
    octave_reduced: sp.Rational


@dataclass(frozen=True, slots=True)
class FloralSymmetryRecord:
    """Exact harmonic and Rational Trigonometry record for a botanical floral symmetry class."""

    fold: int
    botanical_group: str
    harmonic_ratios: tuple[sp.Rational, ...]
    central_spread: sp.Expr
    half_angle_spread: sp.Expr
    algebraic_field: str


def verify_cassini_identity(n: int) -> tuple[sp.Integer, bool]:
    r"""Verify Cassini's exact identity :math:`F_{n+1}^2 - F_n F_{n+2} = (-1)^n`.

    Args:
        n: Positive integer index :math:`n \ge 1`.

    Returns:
        Tuple ``(lhs_value, holds)`` where ``lhs_value == sp.Integer((-1) ** n)``.

    Raises:
        ValueError: If ``n < 1``.
    """
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        msg = f"Fibonacci index n must be an integer >= 1, got {n!r}"
        raise ValueError(msg)
    fn = sp.Integer(sp.fibonacci(n))
    fn1 = sp.Integer(sp.fibonacci(n + 1))
    fn2 = sp.Integer(sp.fibonacci(n + 2))
    lhs = sp.Integer(fn1**2 - fn * fn2)
    expected = sp.Integer((-1) ** n)
    return lhs, bool(lhs == expected)


def fibonacci_lambdoma_point(n: int) -> FibonacciLambdomaPoint:
    r"""Construct the exact Fibonacci Lambdoma node :math:`(F_n, F_{n+2})` at index ``n``.

    Verifies both Cassini's identity :math:`F_{n+1}^2 - F_n F_{n+2} = (-1)^n` and the
    diamond Lucas-depth identity :math:`(F_n - F_{n+2}, F_n + F_{n+2}) = (-F_{n+1}, L_{n+1})`.

    Args:
        n: Positive Fibonacci index :math:`n \ge 1`.

    Returns:
        Verified :class:`FibonacciLambdomaPoint`.
    """
    cassini_val, cassini_ok = verify_cassini_identity(n)
    if not cassini_ok:
        msg = f"Cassini identity failed at n={n}"
        raise AssertionError(msg)
    fn = sp.Integer(sp.fibonacci(n))
    fn1 = sp.Integer(sp.fibonacci(n + 1))
    fn2 = sp.Integer(sp.fibonacci(n + 2))
    ln1 = sp.Integer(sp.lucas(n + 1))

    diamond = lambdoma_diamond_coords(int(fn), int(fn2))
    if diamond != (-fn1, ln1):
        msg = f"Diamond Fibonacci-Lucas identity failed at n={n}: {diamond} != {(-fn1, ln1)}"
        raise AssertionError(msg)

    ratio = sp.Rational(fn, fn2)
    dual_ratio = sp.Rational(fn2, fn)
    err = sp.simplify(ratio - PHI_INV_SQ)
    oct_red, _ = octave_reduce(ratio)

    return FibonacciLambdomaPoint(
        n=n,
        p=fn,
        q=fn2,
        ratio=ratio,
        dual_ratio=dual_ratio,
        diamond_coords=diamond,
        lucas_depth=ln1,
        cassini_value=cassini_val,
        divergence_error=err,
        octave_reduced=oct_red,
    )


def fibonacci_lambdoma_chain(count: int = 8) -> list[FibonacciLambdomaPoint]:
    r"""Generate the first ``count`` Fibonacci Lambdoma phyllotaxis nodes :math:`(F_n, F_{n+2})`.

    Produces the canonical botanical divergence sequence
    :math:`1/2, 1/3, 2/5, 3/8, 5/13, 8/21, 13/34, 21/55, \dots \to \phi^{-2}`.

    Args:
        count: Number of consecutive phyllotaxis convergents (default ``8``).

    Returns:
        Ordered list of :class:`FibonacciLambdomaPoint` records for ``n = 1..count``.
    """
    if isinstance(count, bool) or not isinstance(count, int) or count < 1:
        msg = f"count must be a positive integer, got {count!r}"
        raise ValueError(msg)
    return [fibonacci_lambdoma_point(n) for n in range(1, count + 1)]


def floral_symmetry_catalog() -> list[FloralSymmetryRecord]:
    r"""Return the exact 3-, 5-, and 6-fold floral harmonic symmetry catalog.

    Links monocotyledon (3- and 6-fold) and pentamerous dicotyledon (5-fold) blossoms
    to exact 3-limit/5-limit musical ratios and Rational Trigonometry spreads over
    :math:`\mathbb{Q}` and :math:`\mathbb{Q}(\phi)`.

    Returns:
        Ordered list of three :class:`FloralSymmetryRecord` entries.
    """
    spread_pi_3 = sp.Rational(3, 4)
    spread_pi_6 = sp.Rational(1, 4)
    spread_2pi_5 = sp.simplify((sp.Integer(2) + PHI) / sp.Integer(4))  # (5 + sqrt(5))/8
    spread_pi_5 = sp.simplify((sp.Integer(3) - PHI) / sp.Integer(4))  # (5 - sqrt(5))/8

    return [
        FloralSymmetryRecord(
            fold=3,
            botanical_group="Monocotyledons — Trimerous whorls (Liliaceae, Iridaceae, Trillium)",
            harmonic_ratios=(
                sp.Rational(3, 2),
                sp.Rational(4, 3),
                sp.Rational(3, 1),
            ),
            central_spread=spread_pi_3,
            half_angle_spread=spread_pi_3,
            algebraic_field="Q",
        ),
        FloralSymmetryRecord(
            fold=5,
            botanical_group=(
                "Dicotyledons — Pentamerous blossoms (Rosaceae, Malvaceae, Campanulaceae)"
            ),
            harmonic_ratios=(
                sp.Rational(5, 4),
                sp.Rational(6, 5),
                sp.Rational(5, 3),
                sp.Rational(8, 5),
            ),
            central_spread=spread_2pi_5,
            half_angle_spread=spread_pi_5,
            algebraic_field="Q(phi)",
        ),
        FloralSymmetryRecord(
            fold=6,
            botanical_group=(
                "Hexamerous perianths — Dual trimerous whorls (Amaryllidaceae, Liliaceae)"
            ),
            harmonic_ratios=(
                sp.Rational(2, 1),
                sp.Rational(3, 2),
                sp.Rational(6, 5),
                sp.Rational(5, 3),
            ),
            central_spread=spread_pi_3,
            half_angle_spread=spread_pi_6,
            algebraic_field="Q",
        ),
    ]


def verify_pentagonal_third_identity() -> tuple[sp.Rational, bool]:
    r"""Prove :math:`\operatorname{spread}(\pi/5) + \operatorname{spread}(2\pi/5) = 5/4`.

    Demonstrates that the sum of the exact pentagonal half-angle spread
    :math:`(3 - \phi)/4` and central spread :math:`(2 + \phi)/4` cancels :math:`\sqrt{5}`
    identically to yield the exact 5-limit Ptolemaic major third :math:`5/4`.

    Returns:
        Tuple ``(exact_sum, holds)`` where ``exact_sum == sp.Rational(5, 4)``.
    """
    s_half = sp.simplify(sp.sin(sp.pi / 5) ** 2)
    s_full = sp.simplify(sp.sin(2 * sp.pi / 5) ** 2)
    total = sp.simplify(s_half + s_full)
    expected = sp.Rational(5, 4)
    return sp.Rational(total), bool(sp.simplify(total - expected) == 0)
