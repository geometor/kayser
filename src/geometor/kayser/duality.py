r"""Projective *Dur*/*Moll* reciprocal duality and harmonic conjugate cross-ratios.

Formalizes the exact projective involution :math:`\iota(p / q) = q / p` on
:math:`\mathbb{P}^1(\mathbb{Q}^+)` that exchanges the overtone **Major (*Dur*)**
triad :math:`4 : 5 : 6` (:math:`1, 5/4, 3/2`) with the undertone **Minor (*Moll*)**
reciprocal triad :math:`1/4 : 1/5 : 1/6 = 15 : 12 : 10` (:math:`1, 6/5, 3/2` under
ascending root normalization), together with exact monochord transversal intersections
and projective harmonic conjugate quadruples :math:`(A, B; C, D) = -1` bridging
Nicomachus of Gerasa, Karl Georg Christian von Staudt, and Felix Klein.
"""

from __future__ import annotations

from dataclasses import dataclass

import sympy as sp
import sympy.geometry as spg
from geometor.model.invariants import cross_ratio, is_harmonic

from .catalog import assert_no_floats
from .lambdoma import octave_reduce

__all__ = [
    "DurMollDualityProof",
    "HarmonicMeansResult",
    "MonochordTransversalResult",
    "clear_reciprocal_ratios",
    "compute_harmonic_means",
    "diamond_mirror_involution",
    "monochord_harmonic_conjugate",
    "prove_dur_moll_duality",
    "reciprocal_involution",
    "verify_transversal_invariance",
]


@dataclass(frozen=True, slots=True)
class DurMollDualityProof:
    """Exact algebraic verification of overtone *Dur* vs undertone *Moll* polarity."""

    major_integers: tuple[sp.Integer, sp.Integer, sp.Integer]
    major_ratios: tuple[sp.Rational, sp.Rational, sp.Rational]
    major_steps: tuple[sp.Rational, sp.Rational]
    reciprocal_raw: tuple[sp.Rational, sp.Rational, sp.Rational]
    minor_integers_descending: tuple[sp.Integer, sp.Integer, sp.Integer]
    minor_integers_ascending: tuple[sp.Integer, sp.Integer, sp.Integer]
    minor_ratios: tuple[sp.Rational, sp.Rational, sp.Rational]
    minor_steps: tuple[sp.Rational, sp.Rational]
    involution_of_major: tuple[sp.Rational, sp.Rational, sp.Rational]
    involution_octave_normalized: tuple[sp.Rational, sp.Rational, sp.Rational]
    involution_is_self_inverse: bool
    proved: bool


@dataclass(frozen=True, slots=True)
class HarmonicMeansResult:
    """Pythagorean arithmetic, geometric-squared, and harmonic means between exact endpoints."""

    a: sp.Rational
    b: sp.Rational
    arithmetic_mean: sp.Rational
    harmonic_mean: sp.Rational
    geometric_mean_squared: sp.Rational
    product_identity_holds: bool
    cross_ratio_value: sp.Expr
    is_harmonic_range: bool


@dataclass(frozen=True, slots=True)
class MonochordTransversalResult:
    """Exact projective invariance of cross-ratio across a Lambdoma ray pencil transversal."""

    ray_ratios: tuple[sp.Rational, sp.Rational, sp.Rational, sp.Rational]
    transversal_sum: sp.Rational
    intersection_points: tuple[spg.Point, spg.Point, spg.Point, spg.Point]
    cross_ratio_value: sp.Expr
    is_harmonic: bool


def reciprocal_involution(ratio: sp.Rational | sp.Integer | int) -> sp.Rational:
    r"""Apply the exact projective reciprocal involution :math:`\iota(p / q) = q / p`.

    Args:
        ratio: Positive exact integer or :class:`sympy.Rational`.

    Returns:
        Exact reciprocal :class:`sympy.Rational`.

    Raises:
        TypeError: If ``ratio`` contains any floating-point value.
        ValueError: If ``ratio <= 0``.
    """
    assert_no_floats(ratio)
    if isinstance(ratio, bool) or not isinstance(ratio, (int, sp.Integer, sp.Rational)):
        msg = f"Expected exact int or sp.Rational, got {type(ratio).__name__}"
        raise TypeError(msg)
    exact = sp.Rational(ratio)
    if exact <= 0:
        msg = f"Involution requires strictly positive ratio, got {exact}"
        raise ValueError(msg)
    return sp.Rational(exact.q, exact.p)


def diamond_mirror_involution(
    x: sp.Integer | int,
    y: sp.Integer | int,
) -> tuple[sp.Integer, sp.Integer]:
    r"""Reflect diamond Lambdoma coordinates :math:`(x, y) \mapsto (-x, y)` across :math:`p = q`.

    Since :math:`x = p - q` and :math:`y = p + q`, swapping :math:`(p, q) \leftrightarrow (q, p)`
    acts on the diamond embedding as exact horizontal reflection :math:`(-x, y)`.

    Args:
        x: Exact integer horizontal coordinate :math:`p - q`.
        y: Exact integer vertical depth :math:`p + q`.

    Returns:
        Reflected exact coordinate pair ``(-sp.Integer(x), sp.Integer(y))``.
    """
    assert_no_floats(x)
    assert_no_floats(y)
    return (-sp.Integer(x), sp.Integer(y))


def clear_reciprocal_ratios(
    values: tuple[int | sp.Integer | sp.Rational, ...],
) -> tuple[sp.Integer, ...]:
    r"""Clear denominators of :math:`1/v_1 : 1/v_2 : \dots : 1/v_k` to primitive integers.

    Args:
        values: Tuple of positive exact integers or rationals.

    Returns:
        Primitive positive :class:`sympy.Integer` tuple proportional to ``(1/v_i)``.
    """
    reciprocals = [reciprocal_involution(v) for v in values]
    lcm_den = sp.ilcm(*(int(r.q) for r in reciprocals))
    scaled = [sp.Integer(r * lcm_den) for r in reciprocals]
    gcd_num = sp.igcd(*(int(s) for s in scaled))
    return tuple(sp.Integer(int(s) // int(gcd_num)) for s in scaled)


def prove_dur_moll_duality() -> DurMollDualityProof:
    r"""Prove symbolically the projective duality of the *Dur* (Major) and *Moll* (Minor) triads.

    Verifies that:

    1. The overtone major triad :math:`4 : 5 : 6` normalizes to :math:`(1, 5/4, 3/2)` with
       interval steps :math:`(5/4, 6/5)`.
    2. Applying :math:`\iota(r) = 1/r` yields :math:`1/4 : 1/5 : 1/6 = 15 : 12 : 10`, whose
       ascending ordering :math:`10 : 12 : 15` normalizes to :math:`(1, 6/5, 3/2)` with
       reversed interval steps :math:`(6/5, 5/4)`.
    3. Transposing the octave-normalized mirror :math:`(1, 8/5, 4/3)` by the fourth factor
       :math:`3/4` reproduces :math:`(1, 6/5, 3/2)` identically.

    Returns:
        Verified :class:`DurMollDualityProof` dataclass.
    """
    major_ints = (sp.Integer(4), sp.Integer(5), sp.Integer(6))
    major_ratios = (sp.Rational(1, 1), sp.Rational(5, 4), sp.Rational(3, 2))
    major_steps = (major_ratios[1] / major_ratios[0], major_ratios[2] / major_ratios[1])

    rec_raw = tuple(reciprocal_involution(v) for v in major_ints)
    minor_desc = clear_reciprocal_ratios(major_ints)
    minor_asc = tuple(reversed(minor_desc))
    minor_ratios = (
        sp.Rational(minor_asc[0], minor_asc[0]),
        sp.Rational(minor_asc[1], minor_asc[0]),
        sp.Rational(minor_asc[2], minor_asc[0]),
    )
    minor_steps = (minor_ratios[1] / minor_ratios[0], minor_ratios[2] / minor_ratios[1])

    inv_major = tuple(reciprocal_involution(r) for r in major_ratios)
    inv_oct = tuple(octave_reduce(r)[0] for r in inv_major)
    self_inv = all(reciprocal_involution(reciprocal_involution(r)) == r for r in major_ratios)

    # Mirror triad {4/3, 8/5, 2} transposed down by 3/4 equals {1, 6/5, 3/2}
    mirror_ascending = (inv_oct[2], inv_oct[1], sp.Rational(2, 1))
    transposed_minor = tuple(sp.Rational(r * sp.Rational(3, 4)) for r in mirror_ascending)

    proved = (
        minor_desc == (sp.Integer(15), sp.Integer(12), sp.Integer(10))
        and minor_ratios == (sp.Rational(1, 1), sp.Rational(6, 5), sp.Rational(3, 2))
        and major_steps == (sp.Rational(5, 4), sp.Rational(6, 5))
        and minor_steps == (sp.Rational(6, 5), sp.Rational(5, 4))
        and transposed_minor == minor_ratios
        and self_inv
    )
    return DurMollDualityProof(
        major_integers=major_ints,
        major_ratios=major_ratios,
        major_steps=major_steps,
        reciprocal_raw=(rec_raw[0], rec_raw[1], rec_raw[2]),
        minor_integers_descending=(minor_desc[0], minor_desc[1], minor_desc[2]),
        minor_integers_ascending=(minor_asc[0], minor_asc[1], minor_asc[2]),
        minor_ratios=minor_ratios,
        minor_steps=minor_steps,
        involution_of_major=(inv_major[0], inv_major[1], inv_major[2]),
        involution_octave_normalized=(inv_oct[0], inv_oct[1], inv_oct[2]),
        involution_is_self_inverse=self_inv,
        proved=proved,
    )


def compute_harmonic_means(
    a: sp.Rational | int = 1,
    b: sp.Rational | int = 2,
) -> HarmonicMeansResult:
    r"""Compute exact arithmetic, geometric-squared, and harmonic means of ``a`` and ``b``.

    For the canonical octave :math:`a = 1, b = 2` (or Nicomachus's *perfect proportion*
    :math:`6 : 8 :: 9 : 12`), verifies :math:`M_A \cdot M_H = a b` and proves that the
    monochord quadruple :math:`(a, b; M_H, 0)` has exact projective cross-ratio :math:`-1`.

    Args:
        a: First positive exact endpoint (default ``1``).
        b: Second positive exact endpoint (default ``2``).

    Returns:
        Exact :class:`HarmonicMeansResult`.
    """
    assert_no_floats(a)
    assert_no_floats(b)
    ra = sp.Rational(a)
    rb = sp.Rational(b)
    if ra <= 0 or rb <= 0 or ra == rb:
        msg = f"Endpoints must be distinct positive rationals, got ({ra}, {rb})"
        raise ValueError(msg)
    m_a = sp.Rational(ra + rb, 2)
    m_h = sp.Rational(2 * ra * rb, ra + rb)
    m_g_sq = sp.Rational(ra * rb)

    pt_a = spg.Point(ra, sp.Integer(0))
    pt_b = spg.Point(rb, sp.Integer(0))
    pt_h = spg.Point(m_h, sp.Integer(0))
    pt_0 = spg.Point(sp.Integer(0), sp.Integer(0))
    cr = cross_ratio(pt_a, pt_b, pt_h, pt_0)
    harm = is_harmonic(pt_a, pt_b, pt_h, pt_0)
    prod_ok = sp.simplify(m_a * m_h - m_g_sq) == 0

    return HarmonicMeansResult(
        a=ra,
        b=rb,
        arithmetic_mean=m_a,
        harmonic_mean=m_h,
        geometric_mean_squared=m_g_sq,
        product_identity_holds=prod_ok,
        cross_ratio_value=cr,
        is_harmonic_range=harm,
    )


def monochord_harmonic_conjugate(
    a: sp.Rational | int,
    b: sp.Rational | int,
    c: sp.Rational | int,
) -> sp.Rational:
    r"""Compute the unique fourth harmonic conjugate :math:`d` with :math:`(a, b; c, d) = -1`.

    Solves the exact Möbius equation :math:`\frac{(c - a)(d - b)}{(c - b)(d - a)} = -1`,
    giving :math:`d = \frac{2ab - c(a + b)}{a + b - 2c}`.

    Args:
        a: First base coordinate on the monochord line.
        b: Second base coordinate on the monochord line.
        c: Third collinear point (must not equal the midpoint :math:`(a + b) / 2`).

    Returns:
        Exact fourth harmonic conjugate :class:`sympy.Rational`.

    Raises:
        ValueError: If ``c == (a + b) / 2`` (whose harmonic conjugate lies at infinity).
    """
    assert_no_floats(a)
    assert_no_floats(b)
    assert_no_floats(c)
    ra, rb, rc = sp.Rational(a), sp.Rational(b), sp.Rational(c)
    denom = ra + rb - 2 * rc
    if denom == 0:
        msg = "Harmonic conjugate of the arithmetic midpoint (a + b) / 2 lies at infinity."
        raise ValueError(msg)
    return sp.Rational(2 * ra * rb - rc * (ra + rb), denom)


def verify_transversal_invariance(
    ray_ratios: tuple[
        sp.Rational | int,
        sp.Rational | int,
        sp.Rational | int,
        sp.Rational | int,
    ] = (
        sp.Rational(1, 1),
        sp.Rational(2, 1),
        sp.Rational(4, 3),
        sp.Rational(0, 1),
    ),
    transversal_sum: sp.Rational | int = 12,
) -> MonochordTransversalResult:
    r"""Intersect four Lambdoma rays from :math:`(0, 0)` with diamond transversal :math:`p + q = S`.

    Demonstrates Staudt's projective invariance: a ray of ratio :math:`r = p / q` has diamond
    coordinates :math:`(x, y) = (p - q, p + q)`, so intersecting it with the horizontal
    monochord transversal :math:`y = S` yields the exact point
    :math:`P(r) = \left(S \frac{r - 1}{r + 1},\; S\right)`. Because
    :math:`r \mapsto \frac{r - 1}{r + 1}` is a Möbius transformation, it preserves the
    exact cross-ratio :math:`(r_1, r_2; r_3, r_4)` for every :math:`S > 0`.

    Args:
        ray_ratios: Four distinct non-negative rational ray values :math:`(r_1, r_2, r_3, r_4)`.
        transversal_sum: Positive diamond depth :math:`S = p + q` (default ``12``).

    Returns:
        Exact :class:`MonochordTransversalResult`.
    """
    assert_no_floats(transversal_sum)
    s_val = sp.Rational(transversal_sum)
    if s_val <= 0:
        msg = f"Transversal depth must be positive, got {s_val}"
        raise ValueError(msg)
    exact_ratios = tuple(sp.Rational(r) for r in ray_ratios)
    for r in exact_ratios:
        assert_no_floats(r)
        if r < 0:
            msg = f"Ray ratios must be non-negative, got {r}"
            raise ValueError(msg)

    pts = tuple(
        spg.Point(sp.Rational(s_val * (r - 1), r + 1), s_val)
        for r in exact_ratios
    )
    cr = cross_ratio(pts[0], pts[1], pts[2], pts[3])
    harm = is_harmonic(pts[0], pts[1], pts[2], pts[3])
    return MonochordTransversalResult(
        ray_ratios=(exact_ratios[0], exact_ratios[1], exact_ratios[2], exact_ratios[3]),
        transversal_sum=s_val,
        intersection_points=(pts[0], pts[1], pts[2], pts[3]),
        cross_ratio_value=cr,
        is_harmonic=harm,
    )
