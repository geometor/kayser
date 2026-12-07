r"""Goldschmidt's Law of Complication (*Ektypik*), Farey mediants, and crystal spreads.

Formalizes the 1901 crystallographic Law of Complication discovered by Victor Goldschmidt
(*Über Harmonie und Complication*, public domain) and incorporated by Hans Kayser under
the rubric of *Ektypik* (morphological realization of harmonic numbers in crystals):

- Exact Stern–Brocot / Farey mediant generation of the normal series :math:`N_g`:
  :math:`N_0 = \{0, \infty\} \to N_1 = \{0, 1, \infty\} \to
  N_2 = \{0, 1/2, 1, 2, \infty\} \to
  N_3 = \{0, 1/3, 1/2, 2/3, 1, 3/2, 2, 3, \infty\}`.
- Exact unimodular determinant theorem :math:`p_2 q_1 - p_1 q_2 = +1` for every
  adjacent crystal-face pair in :math:`N_g`, and exact cardinality :math:`|N_g| = 2^g + 1`.
- Exact Rational Trigonometry interfacial spreads
  :math:`s\bigl((h_1, k_1), (h_2, k_2)\bigr) =
  \frac{(h_1 k_2 - h_2 k_1)^2}{(h_1^2 + k_1^2)(h_2^2 + k_2^2)} \in \mathbb{Q}`,
  bridging ``geometor/trees``, ``geometor/kepler``, and ``geometor/wildberger``.
"""

from __future__ import annotations

from dataclasses import dataclass

import sympy as sp

from .catalog import assert_no_floats
from .lambdoma import octave_reduce

__all__ = [
    "ComplicationTerm",
    "EktypikVerification",
    "complication_series",
    "crystal_face_spread",
    "mediant_pair",
    "verify_complication_series",
]


@dataclass(frozen=True, slots=True)
class ComplicationTerm:
    """Single projective crystal-zone node in Goldschmidt's complication series :math:`N_g`."""

    p: int
    q: int
    value: sp.Expr
    generation: int
    spread_from_basal: sp.Rational
    spread_from_prism: sp.Rational
    musical_ratio: sp.Rational | None


@dataclass(frozen=True, slots=True)
class EktypikVerification:
    """Exact verification summary for Goldschmidt's complication series :math:`N_g`."""

    generation: int
    terms: tuple[ComplicationTerm, ...]
    cardinality: int
    unimodular_neighbors: bool
    reciprocal_symmetric: bool
    adjacent_spreads: tuple[sp.Rational, ...]


def mediant_pair(pair_a: tuple[int, int], pair_b: tuple[int, int]) -> tuple[int, int]:
    """Compute the exact Farey / Stern–Brocot mediant :math:`(p_1 + p_2, q_1 + q_2)`.

    Args:
        pair_a: Homogeneous pair ``(p1, q1)`` with ``p1, q1 >= 0``.
        pair_b: Homogeneous pair ``(p2, q2)`` with ``p2, q2 >= 0``.

    Returns:
        Exact mediant pair ``(p1 + p2, q1 + q2)``.
    """
    return (pair_a[0] + pair_b[0], pair_a[1] + pair_b[1])


def crystal_face_spread(
    face_1: tuple[int | sp.Integer, int | sp.Integer],
    face_2: tuple[int | sp.Integer, int | sp.Integer],
) -> sp.Rational:
    r"""Compute the exact Rational Trigonometry spread between two 2D crystal-zone face normals.

    Evaluates
    :math:`s\bigl((h_1, k_1), (h_2, k_2)\bigr) =
    \frac{(h_1 k_2 - h_2 k_1)^2}{(h_1^2 + k_1^2)(h_2^2 + k_2^2)}`
    entirely in exact rational arithmetic with zero transcendental functions.

    Args:
        face_1: First non-zero integer Miller/zone index pair ``(h1, k1)``.
        face_2: Second non-zero integer Miller/zone index pair ``(h2, k2)``.

    Returns:
        Exact :class:`sympy.Rational` spread in :math:`[0, 1]`.

    Raises:
        ValueError: If either face vector is the zero vector ``(0, 0)``.
    """
    for coord in (*face_1, *face_2):
        assert_no_floats(coord)
    h1, k1 = sp.Integer(face_1[0]), sp.Integer(face_1[1])
    h2, k2 = sp.Integer(face_2[0]), sp.Integer(face_2[1])
    n1 = h1**2 + k1**2
    n2 = h2**2 + k2**2
    if n1 == 0 or n2 == 0:
        msg = "Crystal face normal vector must be non-zero."
        raise ValueError(msg)
    det = h1 * k2 - h2 * k1
    return sp.Rational(det**2, n1 * n2)


def _make_term(p: int, q: int, generation: int) -> ComplicationTerm:
    """Construct a verified :class:`ComplicationTerm` from homogeneous pair ``(p, q)``."""
    val: sp.Expr = sp.oo if q == 0 else sp.Rational(p, q)
    s_basal = sp.Rational(p * p, p * p + q * q)
    s_prism = sp.Rational(q * q, p * p + q * q)
    mus: sp.Rational | None = octave_reduce(sp.Rational(p, q))[0] if (p > 0 and q > 0) else None
    return ComplicationTerm(
        p=p,
        q=q,
        value=val,
        generation=generation,
        spread_from_basal=s_basal,
        spread_from_prism=s_prism,
        musical_ratio=mus,
    )


def complication_series(generation: int = 3) -> list[ComplicationTerm]:
    r"""Generate Goldschmidt's exact normal complication series :math:`N_g`.

    Starts from :math:`N_0 = [(0, 1), (1, 0)] = [0, \infty]` and repeatedly inserts
    exact Stern–Brocot mediants between every adjacent pair ``generation`` times:

    - :math:`N_0 = [0, \infty]`
    - :math:`N_1 = [0, 1, \infty]`
    - :math:`N_2 = [0, 1/2, 1, 2, \infty]`
    - :math:`N_3 = [0, 1/3, 1/2, 2/3, 1, 3/2, 2, 3, \infty]`

    Args:
        generation: Non-negative complication order :math:`g \ge 0` (default ``3``).

    Returns:
        Ordered list of :class:`ComplicationTerm` entries from ``0`` to ``oo``.

    Raises:
        ValueError: If ``generation < 0``.
    """
    if isinstance(generation, bool) or not isinstance(generation, int) or generation < 0:
        msg = f"Complication generation must be an integer >= 0, got {generation!r}"
        raise ValueError(msg)

    current: list[tuple[int, int, int]] = [(0, 1, 0), (1, 0, 0)]
    for gen in range(1, generation + 1):
        nxt: list[tuple[int, int, int]] = [current[0]]
        for idx in range(len(current) - 1):
            p1, q1, _ = current[idx]
            p2, q2, g2 = current[idx + 1]
            mp, mq = mediant_pair((p1, q1), (p2, q2))
            nxt.append((mp, mq, gen))
            nxt.append((p2, q2, g2))
        current = nxt
    return [_make_term(p, q, gen) for p, q, gen in current]


def verify_complication_series(generation: int = 3) -> EktypikVerification:
    r"""Verify exact unimodularity, reciprocal symmetry, and interfacial spreads for :math:`N_g`.

    Args:
        generation: Complication generation :math:`g \ge 0` (default ``3``).

    Returns:
        Exact :class:`EktypikVerification` report.
    """
    terms = tuple(complication_series(generation))
    n = len(terms)
    unimodular = True
    adj_spreads: list[sp.Rational] = []
    for idx in range(n - 1):
        t1, t2 = terms[idx], terms[idx + 1]
        if t2.p * t1.q - t1.p * t2.q != 1:
            unimodular = False
        sp_val = crystal_face_spread((t1.p, t1.q), (t2.p, t2.q))
        expected_sp = sp.Rational(1, (t1.p**2 + t1.q**2) * (t2.p**2 + t2.q**2))
        if sp_val != expected_sp:
            unimodular = False
        adj_spreads.append(sp_val)

    sym = all(
        terms[i].p == terms[n - 1 - i].q and terms[i].q == terms[n - 1 - i].p
        for i in range(n)
    )
    return EktypikVerification(
        generation=generation,
        terms=terms,
        cardinality=n,
        unimodular_neighbors=unimodular and (n == 2**generation + 1),
        reciprocal_symmetric=sym,
        adjacent_spreads=tuple(adj_spreads),
    )
