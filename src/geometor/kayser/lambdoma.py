r"""Exact symbolic Lambdoma rational lattice and projective *Tonwertstrahlen* rays.

Models the Pythagorean *Lambdoma* table recovered by Albert von Thimus (1868)
and systematized by Hans Kayser (1891-1964, DNB GND ``118721372``) in 100% exact
rational arithmetic over :math:`\mathbb{Q}^+`:

- Lattice entries :math:`L(p, q) = p / q \in \mathbb{Q}^+` anchored at origin
  :math:`(0, 0)` for positive integers :math:`p, q \ge 1`.
- Projective pencil of constant-ratio *Tonwertstrahlen* (:math:`\mathbb{P}^1(\mathbb{Q}^+)`),
  grouping all scaled multiples :math:`(k a, k b)` onto a single ray from :math:`(0, 0)`.
- Exact diamond embedding :math:`(p - q, p + q)` matching GEOMETOR Portrait Study 44,
  placing the central unison spine :math:`p = q` along :math:`x = 0`, overtones (*Dur*,
  :math:`p > q`) on :math:`x > 0`, and undertones (*Moll*, :math:`p < q`) on :math:`x < 0`.
- Exact prime-limit factorization (3-limit Pythagorean, 5-limit Ptolemaic/just,
  7-limit septimal) and exact octave reduction into :math:`[1, 2)`.
"""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass

import sympy as sp

from .catalog import assert_no_floats

__all__ = [
    "LambdomaNode",
    "classify_prime_limit",
    "lambdoma_diamond_coords",
    "lambdoma_lattice",
    "lambdoma_node",
    "lambdoma_ratio_count",
    "octave_reduce",
    "prime_factorization_exponents",
    "prime_limit",
    "tonwertstrahlen",
    "verify_ray_collinearity",
]


@dataclass(frozen=True, slots=True)
class LambdomaNode:
    """Exact symbolic node :math:`(p, q)` in the Pythagorean Lambdoma lattice."""

    p: int
    q: int
    ratio: sp.Rational
    reduced_pair: tuple[int, int]
    ray_scale: int
    diamond_coords: tuple[sp.Integer, sp.Integer]
    octave_reduced: sp.Rational
    octave_shift: int
    prime_limit: int
    prime_exponents: tuple[tuple[int, int], ...]
    limit_class: str


def _as_positive_rational(ratio: sp.Rational | sp.Integer | int) -> sp.Rational:
    """Validate and coerce an exact positive integer or SymPy Rational."""
    assert_no_floats(ratio)
    if isinstance(ratio, bool) or not isinstance(ratio, (int, sp.Integer, sp.Rational)):
        msg = f"Expected exact int or sp.Rational, got {type(ratio).__name__}"
        raise TypeError(msg)
    exact = sp.Rational(ratio)
    if exact <= 0:
        msg = f"Harmonic ratio must be strictly positive, got {exact}"
        raise ValueError(msg)
    return exact


def octave_reduce(ratio: sp.Rational | sp.Integer | int) -> tuple[sp.Rational, int]:
    """Reduce a positive rational ratio into the fundamental octave :math:`[1, 2)`.

    Args:
        ratio: Exact positive integer or :class:`sympy.Rational`.

    Returns:
        Tuple ``(reduced, octave_shift)`` such that ``reduced`` lies in :math:`[1, 2)`
        and ``ratio == sp.Rational(2) ** octave_shift * reduced``.

    Raises:
        TypeError: If ``ratio`` is a float or non-rational object.
        ValueError: If ``ratio <= 0``.
    """
    exact = _as_positive_rational(ratio)
    shift = 0
    current = exact
    two = sp.Rational(2, 1)
    one = sp.Rational(1, 1)
    while current >= two:
        current = current / two
        shift += 1
    while current < one:
        current = current * two
        shift -= 1
    return sp.Rational(current), shift


def prime_factorization_exponents(
    ratio: sp.Rational | sp.Integer | int,
) -> dict[int, int]:
    """Compute exact prime factorization exponents for a positive rational ratio.

    Args:
        ratio: Exact positive integer or :class:`sympy.Rational`.

    Returns:
        Sorted dictionary mapping each prime factor ``p`` to its signed integer exponent
        (positive for numerator factors, negative for denominator factors).
    """
    exact = _as_positive_rational(ratio)
    num_factors = sp.factorint(int(exact.p))
    den_factors = sp.factorint(int(exact.q))
    exponents: dict[int, int] = {}
    for prime, exp in num_factors.items():
        exponents[int(prime)] = exponents.get(int(prime), 0) + int(exp)
    for prime, exp in den_factors.items():
        exponents[int(prime)] = exponents.get(int(prime), 0) - int(exp)
    return {p: e for p, e in sorted(exponents.items()) if e != 0}


def prime_limit(ratio: sp.Rational | sp.Integer | int) -> int:
    """Return the exact prime limit (largest prime factor) of a positive rational ratio.

    Args:
        ratio: Exact positive integer or :class:`sympy.Rational`.

    Returns:
        Largest prime dividing the reduced numerator or denominator, or ``1`` for ``1/1``.
    """
    factors = prime_factorization_exponents(ratio)
    return max(factors.keys()) if factors else 1


def classify_prime_limit(limit: int) -> str:
    """Classify an integer prime limit into its canonical harmonic tuning family.

    Args:
        limit: Prime limit integer (``1``, ``2``, ``3``, ``5``, ``7``, ...).

    Returns:
        Human-readable harmonic limit label.
    """
    if limit <= 2:
        return "unison/octave"
    if limit == 3:
        return "3-limit Pythagorean"
    if limit == 5:
        return "5-limit Ptolemaic/just"
    if limit == 7:
        return "7-limit septimal"
    return f"{limit}-limit"


def lambdoma_diamond_coords(p: int, q: int) -> tuple[sp.Integer, sp.Integer]:
    r"""Compute the exact diamond embedding :math:`(p - q, p + q)` of lattice node ``(p, q)``.

    Matches GEOMETOR Portrait Study 44: the anchor origin sits at :math:`(0, 0)`,
    the unison spine :math:`p = q` runs down :math:`x = 0`, overtones (:math:`p > q`)
    occupy the positive right wing, and undertones (:math:`p < q`) occupy the left wing.

    Args:
        p: Positive overtone numerator (:math:`p \ge 1`).
        q: Positive undertone denominator (:math:`q \ge 1`).

    Returns:
        Exact tuple ``(sp.Integer(p - q), sp.Integer(p + q))``.

    Raises:
        ValueError: If ``p < 1`` or ``q < 1``.
    """
    if p < 1 or q < 1:
        msg = f"Lambdoma coordinates require positive integers p, q >= 1; got ({p}, {q})"
        raise ValueError(msg)
    return (sp.Integer(p - q), sp.Integer(p + q))


def lambdoma_node(p: int, q: int) -> LambdomaNode:
    r"""Construct a verified exact :class:`LambdomaNode` at integer indices ``(p, q)``.

    Args:
        p: Positive overtone numerator index (:math:`p \ge 1`).
        q: Positive undertone denominator index (:math:`q \ge 1`).

    Returns:
        Fully populated :class:`LambdomaNode` with exact symbolic invariants.
    """
    if (
        isinstance(p, bool)
        or isinstance(q, bool)
        or not isinstance(p, int)
        or not isinstance(q, int)
    ):
        msg = f"Lambdoma indices must be exact ints, got ({type(p).__name__}, {type(q).__name__})"
        raise TypeError(msg)
    if p < 1 or q < 1:
        msg = f"Lambdoma indices must be >= 1, got ({p}, {q})"
        raise ValueError(msg)
    ratio = sp.Rational(p, q)
    scale = math.gcd(p, q)
    reduced_pair = (int(ratio.p), int(ratio.q))
    oct_red, oct_shift = octave_reduce(ratio)
    factors = prime_factorization_exponents(ratio)
    p_lim = max(factors.keys()) if factors else 1
    return LambdomaNode(
        p=p,
        q=q,
        ratio=ratio,
        reduced_pair=reduced_pair,
        ray_scale=scale,
        diamond_coords=lambdoma_diamond_coords(p, q),
        octave_reduced=oct_red,
        octave_shift=oct_shift,
        prime_limit=p_lim,
        prime_exponents=tuple(factors.items()),
        limit_class=classify_prime_limit(p_lim),
    )


def lambdoma_lattice(order: int = 8) -> list[list[LambdomaNode]]:
    r"""Construct the exact :math:`N \times N` Lambdoma lattice for :math:`1 \le p, q \le N`.

    Rows are indexed by undertone denominator ``q`` (``1..order``) and columns by
    overtone numerator ``p`` (``1..order``), so ``grid[q - 1][p - 1].ratio == p / q``.

    Args:
        order: Lattice order :math:`N \ge 1` (default ``8``).

    Returns:
        Nested list ``grid[q - 1][p - 1]`` of :class:`LambdomaNode` instances.
    """
    if isinstance(order, bool) or not isinstance(order, int) or order < 1:
        msg = f"Lattice order must be a positive int, got {order!r}"
        raise ValueError(msg)
    return [[lambdoma_node(p, q) for p in range(1, order + 1)] for q in range(1, order + 1)]


def tonwertstrahlen(order: int = 8) -> dict[sp.Rational, list[LambdomaNode]]:
    r"""Partition the :math:`N \times N` Lambdoma into projective *Tonwertstrahlen* rays.

    Each key is a distinct ratio :math:`a / b \in \mathbb{P}^1(\mathbb{Q}^+)` (ordered
    strictly ascending), mapping to all lattice nodes :math:`(k a, k b)` with
    :math:`1 \le k a, k b \le N`, sorted by ray depth :math:`k`.

    Args:
        order: Lattice order :math:`N \ge 1` (default ``8``).

    Returns:
        Ordered dictionary mapping each reduced :class:`sympy.Rational` ray value to
        its collinear :class:`LambdomaNode` sequence from the anchor :math:`(0, 0)`.
    """
    grouped: dict[sp.Rational, list[LambdomaNode]] = {}
    for row in lambdoma_lattice(order):
        for node in row:
            grouped.setdefault(node.ratio, []).append(node)
    return {
        ratio: sorted(nodes, key=lambda n: n.ray_scale)
        for ratio, nodes in sorted(grouped.items())
    }


def verify_ray_collinearity(nodes: Sequence[LambdomaNode]) -> bool:
    """Verify symbolically that all ``nodes`` lie on one projective ray from :math:`(0, 0)`.

    Checks both Cartesian :math:`(p, q)` collinearity and diamond :math:`(p - q, p + q)`
    collinearity with the origin :math:`(0, 0)` via exact zero cross-products.

    Args:
        nodes: Non-empty sequence of :class:`LambdomaNode` instances.

    Returns:
        ``True`` if and only if every node lies on the exact same ray through ``(0, 0)``.
    """
    if not nodes:
        return False
    ref = nodes[0]
    rx, ry = ref.diamond_coords
    for node in nodes[1:]:
        if node.ratio != ref.ratio:
            return False
        nx, ny = node.diamond_coords
        if sp.simplify(rx * ny - ry * nx) != 0:
            return False
        if sp.simplify(sp.Integer(ref.p) * node.q - sp.Integer(ref.q) * node.p) != 0:
            return False
    return True


def lambdoma_ratio_count(order: int) -> int:
    r"""Compute the exact number of distinct projective rays in an :math:`N \times N` Lambdoma.

    Proves the exact Euler-totient identity
    :math:`|\mathbb{P}^1_N| = 1 + 2 \sum_{k=2}^{N} \varphi(k)`.

    Args:
        order: Positive lattice order :math:`N \ge 1`.

    Returns:
        Exact integer count of distinct *Tonwertstrahlen* rays.
    """
    if isinstance(order, bool) or not isinstance(order, int) or order < 1:
        msg = f"Lattice order must be a positive int, got {order!r}"
        raise ValueError(msg)
    return 1 + 2 * sum(int(sp.totient(k)) for k in range(2, order + 1))
