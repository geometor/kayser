r"""Pure straightedge-only *Teilungskanon* (Villard de Honnecourt's harmonic square).

Implements an exact, **100% straightedge-only** :class:`geometor.model.Model`
construction (``auto_intersect=False``, explicit ``model.intersect(...)``, **zero circles**)
realizing Villard de Honnecourt's crossed-diagonal harmonic square studied in Hans Kayser's
*Ein harmonikaler Teilungs-Kanon* (1946).

Starting solely from the vertices of the octave double-square
:math:`A(0, 0), B(1, 0), C(1, 1), D(0, 1)` with octave extension :math:`E(2, 0), F(2, 1)`:

1. **Octave bisection (pure line-line incidence)**: Crossing :math:`[DE]` and :math:`[AF]`
   against diagonals :math:`[AC]` and :math:`[BD]` produces :math:`x = 2/3` cleanly by
   incidence, whose diagonals then intersect :math:`[DE]` and :math:`[AF]` at
   :math:`S_2 = (1/2, 3/4)` and :math:`T_2 = (1/2, 1/4)`, defining the exact vertical
   midline :math:`x = 1/2` and foot :math:`L_2 = (1/2, 0)` without compasses or parallel
   axioms.
2. **Harmonic cascade (:math:`1/k \to 1/(k+1)`)**: Given base foot :math:`L_k = (1/k, 0)`
   and top point :math:`U_k = (1/k, 1)`, cross-intersections
   :math:`P_{k+1} = [AC] \cap [D L_k] = (\tfrac{1}{k+1}, \tfrac{1}{k+1})` and
   :math:`Q_{k+1} = [BD] \cap [A U_k] = (\tfrac{1}{k+1}, \tfrac{k}{k+1})` define the exact
   vertical line :math:`[P_{k+1} Q_{k+1}]` meeting base :math:`[AB]` at
   :math:`L_{k+1} = (\tfrac{1}{k+1}, 0)` and top :math:`[DC]` at
   :math:`U_{k+1} = (\tfrac{1}{k+1}, 1)`.
3. **Harmonic range proof**: Every consecutive triple :math:`(L_{k-1}, L_{k+1}; L_k, A)`
   satisfies the exact projective cross-ratio :math:`-1`.
"""

from __future__ import annotations

from dataclasses import dataclass

import sympy as sp
import sympy.geometry as spg
from geometor.model import Model
from geometor.model.invariants import cross_ratio, is_harmonic

from .catalog import assert_no_floats

__all__ = [
    "TeilungskanonResult",
    "build_teilungskanon_model",
    "verify_teilungskanon_invariants",
]


@dataclass(frozen=True, slots=True)
class TeilungskanonResult:
    """Verified exact straightedge-only *Teilungskanon* construction bundle."""

    model: Model
    max_n: int
    base_points: dict[int, spg.Point]
    diagonal_points: dict[int, spg.Point]
    top_points: dict[int, spg.Point]
    harmonic_cross_ratios: dict[int, sp.Expr]
    circle_count: int
    proved: bool


def build_teilungskanon_model(max_n: int = 6) -> TeilungskanonResult:
    r"""Construct Villard's harmonic square up to :math:`1 / n` using straightedge only.

    Uses ``Model(name="teilungskanon", auto_intersect=False)`` and explicit
    :meth:`~geometor.model.Model.intersect` calls exclusively on lines. Never calls
    ``construct_circle`` and never introduces floating-point coordinates.

    Args:
        max_n: Maximum harmonic denominator :math:`n \ge 2` (default ``6``).

    Returns:
        Verified :class:`TeilungskanonResult` containing the exact ``Model`` and proofs.

    Raises:
        ValueError: If ``max_n < 2``.
    """
    if isinstance(max_n, bool) or not isinstance(max_n, int) or max_n < 2:
        msg = f"max_n must be an integer >= 2, got {max_n!r}"
        raise ValueError(msg)

    model = Model(name="kayser-teilungskanon", auto_intersect=False, enable_logging=False)

    # --- GIVEN: Unit square ABCD + octave extension E(2, 0), F(2, 1) ---
    pt_a = model.set_point(sp.Integer(0), sp.Integer(0), ID="A", classes=["given"])
    pt_b = model.set_point(sp.Integer(1), sp.Integer(0), ID="B", classes=["given"])
    pt_c = model.set_point(sp.Integer(1), sp.Integer(1), ID="C", classes=["given"])
    pt_d = model.set_point(sp.Integer(0), sp.Integer(1), ID="D", classes=["given"])
    pt_e = model.set_point(sp.Integer(2), sp.Integer(0), ID="E", classes=["guide"], guide=True)
    pt_f = model.set_point(sp.Integer(2), sp.Integer(1), ID="F", classes=["guide"], guide=True)

    l_base = model.construct_line(pt_a, pt_b, ID="lAB", classes=["given"])
    l_top = model.construct_line(pt_d, pt_c, ID="lDC", classes=["given"])
    l_left = model.construct_line(pt_a, pt_d, ID="lAD", classes=["given"])
    l_right = model.construct_line(pt_b, pt_c, ID="lBC", classes=["given"])
    l_diag1 = model.construct_line(pt_a, pt_c, ID="lAC", classes=["diagonal"])
    l_diag2 = model.construct_line(pt_b, pt_d, ID="lBD", classes=["diagonal"])

    # Square outline segments for clean visual emphasis
    model.set_segment(pt_a, pt_b, classes=["given"])
    model.set_segment(pt_b, pt_c, classes=["given"])
    model.set_segment(pt_c, pt_d, classes=["given"])
    model.set_segment(pt_d, pt_a, classes=["given"])
    model.set_segment(pt_a, pt_c, classes=["diagonal"])
    model.set_segment(pt_b, pt_d, classes=["diagonal"])

    # --- CONSTRUCT STEP n=2: Pure straightedge octave bisection for x = 1/2 ---
    with model.subconstruction("octave_bisection", hide_guides=True) as scope:
        l_de = model.construct_line(pt_d, pt_e, ID="lDE", guide=True)
        l_af = model.construct_line(pt_a, pt_f, ID="lAF", guide=True)
        p23 = model.intersect(l_diag1, l_de, ID="P23", guide=True)
        q23 = model.intersect(l_diag2, l_af, ID="Q23", guide=True)
        v23 = model.construct_line(p23, q23, ID="v23", guide=True)
        l23 = model.intersect(v23, l_base, ID="L23", guide=True)
        u23 = model.intersect(v23, l_top, ID="U23", guide=True)

        r_au23 = model.construct_line(pt_a, u23, ID="rAU23", guide=True)
        r_dl23 = model.construct_line(pt_d, l23, ID="rDL23", guide=True)
        s2 = model.intersect(r_au23, l_de, ID="S2", guide=True)
        t2 = model.intersect(r_dl23, l_af, ID="T2", guide=True)

        v2 = model.construct_line(s2, t2, ID="v2", classes=["harmonic"])
        l2 = model.intersect(v2, l_base, ID="L2", classes=["target"])
        u2 = model.intersect(v2, l_top, ID="U2", classes=["harmonic"])
        p2 = model.intersect(l_diag1, l_diag2, ID="P2", classes=["harmonic"])
        scope.keep(v2, l2, u2, p2)

    model.set_segment(l2, u2, classes=["harmonic"])
    model.assert_incident(p2, v2, by="Octave bisection concurrence")
    model.assert_parallel(v2, l_left, by="Pure straightedge vertical x = 1/2")

    base_pts: dict[int, spg.Point] = {1: pt_b, 2: l2}
    top_pts: dict[int, spg.Point] = {1: pt_c, 2: u2}
    diag_pts: dict[int, spg.Point] = {2: p2}

    # --- CONSTRUCT INDUCTIVE CASCADE: 1/k -> 1/(k+1) for k = 2..max_n - 1 ---
    for k in range(2, max_n):
        nxt = k + 1
        l_k = base_pts[k]
        u_k = top_pts[k]

        r_down = model.construct_line(pt_d, l_k, ID=f"rDL{k}", classes=["ray"])
        p_nxt = model.intersect(l_diag1, r_down, ID=f"P{nxt}", classes=["harmonic"])
        model.set_segment(pt_d, l_k, classes=["ray"])

        r_up = model.construct_line(pt_a, u_k, ID=f"rAU{k}", guide=True)
        q_nxt = model.intersect(l_diag2, r_up, ID=f"Q{nxt}", guide=True)

        v_nxt = model.construct_line(p_nxt, q_nxt, ID=f"v{nxt}", classes=["harmonic"])
        l_nxt = model.intersect(v_nxt, l_base, ID=f"L{nxt}", classes=["target"])
        u_nxt = model.intersect(v_nxt, l_top, ID=f"U{nxt}", classes=["harmonic"])
        model.set_segment(l_nxt, u_nxt, classes=["harmonic"])

        model.assert_parallel(v_nxt, l_left, by=f"Harmonic vertical x = 1/{nxt}")
        model.assert_collinear(pt_a, p_nxt, pt_c, by=f"Main diagonal incidence P{nxt}")
        model.assert_collinear(pt_b, q_nxt, pt_d, by=f"Counter-diagonal incidence Q{nxt}")

        base_pts[nxt] = l_nxt
        top_pts[nxt] = u_nxt
        diag_pts[nxt] = p_nxt

    # --- DEMONSTRATE: Exact coordinates, zero circles, harmonic cross-ratios ---
    coords_ok = True
    for k in range(1, max_n + 1):
        pt = base_pts[k]
        assert_no_floats(pt.x)
        assert_no_floats(pt.y)
        expected_x = sp.Rational(1, k)
        if sp.simplify(pt.x - expected_x) != 0 or sp.simplify(pt.y) != 0:
            coords_ok = False
        if k >= 2:
            dp = diag_pts[k]
            assert_no_floats(dp.x)
            assert_no_floats(dp.y)
            if sp.simplify(dp.x - expected_x) != 0 or sp.simplify(dp.y - expected_x) != 0:
                coords_ok = False

    harmonic_crs: dict[int, sp.Expr] = {}
    ranges_ok = True
    for k in range(2, max_n):
        cr = cross_ratio(base_pts[k - 1], base_pts[k + 1], base_pts[k], pt_a)
        harmonic_crs[k] = cr
        if not is_harmonic(base_pts[k - 1], base_pts[k + 1], base_pts[k], pt_a):
            ranges_ok = False

    circle_count = len(model.circles)
    # Mark final target points as concluded results
    model.conclude(
        *(base_pts[k] for k in range(2, max_n + 1)),
        kind="qef",
        by="Villard de Honnecourt / Kayser Teilungskanon (1946)",
    )

    # Confirm right-edge boundary line remains registered in model
    _ = l_right
    proved = coords_ok and ranges_ok and (circle_count == 0)
    return TeilungskanonResult(
        model=model,
        max_n=max_n,
        base_points=base_pts,
        diagonal_points=diag_pts,
        top_points=top_pts,
        harmonic_cross_ratios=harmonic_crs,
        circle_count=circle_count,
        proved=proved,
    )


def verify_teilungskanon_invariants(max_n: int = 6) -> bool:
    r"""Verify straightedge purity, exact reciprocal coordinates, and harmonic cross-ratios.

    Args:
        max_n: Maximum reciprocal denominator :math:`n \ge 2` to construct and verify.

    Returns:
        ``True`` iff ``circle_count == 0`` and every exact algebraic check succeeds.
    """
    result = build_teilungskanon_model(max_n=max_n)
    if result.circle_count != 0 or not result.proved:
        return False
    for pt in result.model.points:
        assert_no_floats(pt.x)
        assert_no_floats(pt.y)
    return True
